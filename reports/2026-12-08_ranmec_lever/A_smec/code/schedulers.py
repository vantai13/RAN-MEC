"""Digitize SLO bars from the published vector PDF, retaining coordinates."""
import pymupdf

from collections import defaultdict

from measurements import SETTINGS, SLO, write_csv

PAPER_URL = "https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf"
COLOR = {
    (0.122, 0.467, 0.706): "ar",
    (0.173, 0.627, 0.173): "ss",
    (1.000, 0.498, 0.055): "vc",
}


def calibrate(drawings, x, low, high):
    marks = []
    for drawing in drawings:
        if drawing["type"] != "fs":
            continue
        rect = drawing["rect"]
        if abs(rect.x0 - x) < 0.01 and low <= rect.y0 <= high and rect.height == 0 and 0 < rect.width < 2:
            marks.append(rect.y0)
    hundred, fifty, zero = sorted(set(marks))
    assert abs((zero - fifty) - (fifty - hundred)) < 0.001
    return zero, hundred


def main_bars(drawings, zero):
    # Hatch-filled bars use clipping rectangles. SMEC's plain bars use fill rectangles.
    bars = []
    for draw in drawings:
        if draw["type"] == "clip":
            rect = draw["scissor"]
        elif draw["type"] == "fs" and tuple(round(c, 3) for c in draw["fill"]) == (1.0, 0.498, 0.055):
            rect = draw["rect"]
        else:
            continue
        if abs(rect.y1 - zero) < .01 and abs(rect.width - 7.179) < .01 and 93 < rect.x0 < 280:
            bars.append(rect)
    assert len(bars) == 16
    for app, offset in zip(("ss", "ar", "vc", "geomean"), range(0, 16, 4)):
        for rect, scheduler in zip(sorted(bars, key=lambda rect: rect.x0)[offset:offset+4],
                                   ("Default", "Tutti", "ARMA", "SMEC")):
            yield app, scheduler, rect


def drop_bars(drawings, zero):
    bars = []
    for draw in drawings:
        if draw["type"] != "fs" or not draw["fill"]:
            continue
        rect = draw["rect"]
        color = tuple(round(c, 3) for c in draw["fill"])
        if abs(rect.y1 - zero) < .01 and abs(rect.width - 8.298) < .01 and color in COLOR:
            bars.append((rect, COLOR[color]))
    assert len(bars) == 12
    configs = (("static", "SMEC"), ("static", "SMEC w/o early drop"),
               ("dynamic", "SMEC"), ("dynamic", "SMEC w/o early drop"))
    for i, (rect, app) in enumerate(sorted(bars, key=lambda item: item[0].x0)):
        workload, scheduler = configs[i//3]
        yield app, scheduler, workload, rect


def row(figure, page, workload, app, scheduler, rect, zero, hundred):
    met = round(100 * (zero - rect.y0) / (zero - hundred), 2)
    return dict(figure=figure, printed_page=page+1757, pdf_page=page, workload=workload,
                app=app, scheduler=scheduler, slo_ms=SLO.get(app), met_n=None, total_n=None,
                met_pct=met, residual_miss_pct=round(100-met, 2) if app != "geomean" else None,
                readout="vector PDF bar, approximate; no public denominator",
                bar_x_pt=rect.x0, bar_top_y_pt=rect.y0, y_0pct_pt=zero, y_100pct_pt=hundred,
                source=f"{PAPER_URL}#page={page}")


def extract_schedulers():
    rows = []
    with pymupdf.open(SETTINGS["paper"]) as paper:
        for page, figure, workload in ((11, 9, "static"), (12, 13, "dynamic")):
            drawings = paper[page-1].get_drawings(extended=True)
            zero, hundred = calibrate(drawings, 82.856, 85, 135)
            for app, scheduler, rect in main_bars(drawings, zero):
                rows.append(row(figure, page, workload, app, scheduler, rect, zero, hundred))
        page, figure = 13, 21
        drawings = paper[page-1].get_drawings(extended=True)
        zero, hundred = calibrate(drawings, 349.081, 660, 710)
        for app, scheduler, workload, rect in drop_bars(drawings, zero):
            rows.append(row(figure, page, workload, app, scheduler, rect, zero, hundred))
    for result in rows:
        if result["figure"] in (9, 13):
            cell = [candidate for candidate in rows
                    if candidate["figure"] == result["figure"] and candidate["app"] == result["app"]]
            simple = max(candidate["met_pct"] for candidate in cell if candidate["scheduler"] != "SMEC")
            default = next(candidate["met_pct"] for candidate in cell if candidate["scheduler"] == "Default")
            result["gain_vs_best_non_smec_pp"] = round(result["met_pct"] - simple, 2)
            result["gain_vs_default_pp"] = round(result["met_pct"] - default, 2)

    # Check independent numerical statements in the §7.3 prose against vector extraction.
    expected = {("ss", "SMEC"): 95.3, ("ss", "Default"): 4.7, ("ss", "ARMA"): 4.6,
                ("ss", "Tutti"): 55, ("ar", "SMEC"): 91.2, ("ar", "Default"): 59.3,
                ("ar", "ARMA"): 16.4, ("ar", "Tutti"): 60.4, ("vc", "SMEC"): 90.4}
    for result in rows:
        key = result["app"], result["scheduler"]
        if result["figure"] == 13 and key in expected:
            assert abs(result["met_pct"] - expected[key]) <= .11, result
    write_csv("schedulers.csv", rows)
    print(f"PASS scheduler PDF extraction: {len(rows)} bars, {len(expected)} checks against §7.3")
    return rows


def score_scheduler_choices(rows):
    """Give the oracle the workload and even allow it to choose by app."""
    published = defaultdict(dict)
    early_drop = defaultdict(dict)
    choices = []
    for row in rows:
        if row["figure"] in (9, 13) and row["app"] in SLO:
            published[row["workload"], row["app"]][row["scheduler"]] = row["met_pct"]
        if row["figure"] == 21:
            early_drop[row["workload"], row["app"]][row["scheduler"]] = row["met_pct"]
    for (workload, app), scores in sorted(published.items()):
        oracle = max(scores, key=scores.get)
        choices.append(dict(decision="scheduler", workload=workload, app=app, **scores,
                            oracle=oracle, oracle_pct=scores[oracle],
                            fixed_scheduler="SMEC", fixed_pct=scores["SMEC"],
                            gap_pp=round(scores[oracle] - scores["SMEC"], 2)))
    assert len(choices) == 6
    for (workload, app), scores in sorted(early_drop.items()):
        on, off = scores["SMEC"], scores["SMEC w/o early drop"]
        choices.append(dict(decision="early_drop", workload=workload, app=app, **scores,
                            oracle=max(scores, key=scores.get), oracle_pct=max(on, off),
                            fixed_scheduler="SMEC", fixed_pct=on,
                            gap_pp=round(max(0, off - on), 2),
                            on_minus_off_pp=round(on - off, 2)))
    write_csv("scheduler_choices.csv", choices)
    return choices
