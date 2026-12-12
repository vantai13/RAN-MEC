"""Rebuild R15 from the three lane CSVs and the R15 audit ledger."""
import argparse
import csv
import hashlib
import itertools
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

CORE = [f'C{i}' for i in range(1, 18)]
INTEGRATION = [f'I{i}' for i in range(1, 7)]
DESCRIPTIONS = ('application inference_location decisions resources_joint users_streams user_coupling radio_model '
                'compute_model latency_objective quality_metric dynamics decision_timescale method_class evaluation '
                'simple_baselines oracle public_artifacts digital_twin_role ran_6g_integration llm_vlm_role rl_role '
                'world_model_role integration_maturity').split()
IDENTITY = ('id title first_author year venue venue_type peer_reviewed doi arxiv url version_read reading_level '
            'pdf_path strand').split()
DETAIL = 'baselines_named gain_regime no_gain_regime limitations_stated assumptions_observed replaces_adds'.split()
FIELDS = IDENTITY + CORE + DETAIL + INTEGRATION + ['evidence', 'reused_from']
EXTRA = ('lane source_rows source_strands source_urls block_sources audit_fixes identity_version_note '
         'identifier_aliases merge_conflicts').split()
RENAME = dict(zip(DESCRIPTIONS, CORE + INTEGRATION))
PAIRS = [
    ('C3', 'C4'), ('C6', 'C7'), ('C1', 'C6'), ('C11', 'C14'), ('C1', 'C4'),
    ('C3', 'C13'), ('C6', 'C15'), ('C1', 'I2'), ('C1', 'I3'),
] + [(column, 'I6') for column in INTEGRATION[:-1]]
CATEGORIES = {
    'C1': 'det-seg-track AR-XR VLM-LLM-video remote-render-gaming teleop-vehicle generic-DNN other:<text>',
    'C3': ('config model-select frame-filter split-point offload-target UL-radio-sched bandwidth-share GPU-sched '
           'batching GPU-partition placement-replica admission-drop migration-handover energy-power other:<text>'),
    'C4': 'UL-radio DL-radio edge-GPU edge-CPU backhaul device-compute device-energy memory-KV',
    'C6': 'none compute-only radio-only radio-and-compute',
    'C7': 'none avg-rate trace slot-sim real-RAN',
    'C11': 'static load-change channel-fast content-drift mobility-handover bursty-arrivals none-reported',
    'C13': 'rule optimization DRL bandit-online supervised-predictor control-theory game-market LLM-based DT-based search-profiling',
    'C14': 'analysis-sim trace-emulation testbed deployment',
    'C15': 'static-config fifo-or-fair-share EDF-or-deadline-drop greedy-heuristic none',
    'I1': 'none what-if-predictor config-validation training-env state-mirror vision-only',
    'I2': 'none AI-RAN-GPU-share O-RAN-xApp-rApp 3GPP-feature ISAC semantic-or-goal-comm NTN-or-other',
    'I3': 'none workload controller-agent config-or-code-generator predictor vision-only',
    'I4': 'none DRL-online offline-RL multi-agent meta-transfer safe-constrained',
    'I5': 'none learned-env-model-planning model-based-RL predictive-video-or-state vision-only',
    'I6': 'none measured-system simulation vision-position',
}
MISSING = {'', 'nr', 'na'}
CELL_LOCATOR = {
    'C3': 'design_locator', 'C4': 'design_locator', 'C6': 'design_locator', 'C7': 'eval_locator',
    'C14': 'eval_locator', 'C15': 'baseline_locator', 'gain_regime': 'gain_locator', 'I6': 'integration_locator',
}


def read_csv(path, delimiter=','):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter=delimiter))


def write_csv(path, fields, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def clean(value):
    return ' '.join((value or '').split())


def codes(value):
    return {part.strip() for part in value.split(';') if part.strip()}


def edits(value):
    return dict(item.split('=', 1) for item in value.strip().split('~') if item)


def normalize(row):
    data = {RENAME.get(key, key): clean(value) for key, value in row.items()}
    return {key: data.get(key) or 'nr' for key in FIELDS} | {k: v for k, v in data.items() if k in EXTRA}


def identity_key(kind, value):
    if kind == 'title':
        normalized = unicodedata.normalize('NFKD', value.casefold())
        return ''.join(c for c in normalized if c.isalnum())
    if kind == 'doi':
        return re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:)', '', value.casefold()).rstrip('.')
    return re.sub(r'v\d+$', '', value.casefold().split('/')[-1])


def uniq(values):
    return list(dict.fromkeys(v for v in values if v not in MISSING))


def group_rows(rows):
    parent = list(range(len(rows)))
    seen = {}

    def find(index):
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    for index, row in enumerate(rows):
        fields = [(k, row[k]) for k in ('title', 'doi', 'arxiv') if row[k] not in MISSING]
        fields += [tuple(alias.split(' ', 1)) for alias in codes(row.get('identifier_aliases', ''))]
        for kind, value in fields:
            key = kind, identity_key(kind, value)
            if key in seen:
                parent[find(index)] = find(seen[key])
            else:
                seen[key] = index
    groups = defaultdict(list)
    for index, row in enumerate(rows):
        groups[find(index)].append(row)
    return list(groups.values())


def merge_group(group):
    def depth(row):
        return {'AI-F': 3, 'AI-T': 2, 'AI-A': 1}.get(row['reading_level'].split(' ')[0], 0)

    def present(row, fields, ignore=MISSING):
        return sum(row[k] not in ignore for k in fields)

    def combined(key, sep=' || ', default=''):
        return sep.join(uniq(r.get(key, '') for r in group)) or default

    identity = max(group, key=lambda r: (r['peer_reviewed'] == 'yes', r['venue_type'] not in ('tool', 'dataset'),
                                         r['doi'] not in MISSING, depth(r), r['lane'] != 'R15'))
    core = max(group, key=lambda r: (present(r, CORE), depth(r), ['S3', 'S2', 'R15', 'S1'].index(r['lane'])))
    integration = max(group, key=lambda r: (present(r, INTEGRATION),
                                            present(r, INTEGRATION, MISSING | {'none'}), depth(r),
                                            ['S1', 'S3', 'R15', 'S2'].index(r['lane'])))
    edition = core if present(core, CORE) else integration
    row = {k: identity[k] for k in IDENTITY} | {k: core[k] for k in CORE + DETAIL}
    row |= {k: integration[k] for k in INTEGRATION}
    row.update({k: edition[k] for k in ('version_read', 'reading_level', 'pdf_path', 'strand')})
    row['id'] = core['id'] if core['lane'] == 'S1' else identity['id']
    for k in ('doi', 'arxiv'):
        row[k] = next(iter(uniq([identity[k]] + [r[k] for r in group])), 'nr')
    row['evidence'] = ' || '.join(f"{r['id']} {r['evidence']}" for r in group if r['id'] in {core['id'], integration['id']})
    row['reused_from'] = combined('reused_from', default='nr')
    conflicts = []
    for k in ['doi', 'arxiv', 'title', 'year', 'first_author'] + CORE + INTEGRATION:
        values = [(r['id'], r[k]) for r in group if r[k] not in MISSING]
        if len({v.casefold() for _, v in values}) > 1:
            conflicts.append(k + ' ' + ' / '.join(f'{i}={v}' for i, v in values))
    row.update(
        lane=';'.join(sorted(set(r['lane'] for r in group))),
        source_rows=';'.join(r['id'] for r in group),
        source_strands=';'.join(dict.fromkeys(f"{r['lane']}:{r['strand']}" for r in group)),
        source_urls=combined('url', ' ; '),
        block_sources=f"identity={identity['id']}; C={core['id']}; I={integration['id']}; PDF={edition['id']}",
        audit_fixes=combined('audit_fixes'),
        identity_version_note=combined('identity_version_note'),
        identifier_aliases=combined('identifier_aliases', ';'),
        merge_conflicts=' || '.join(conflicts),
    )
    return row


def make_additions(ledger, scratch):
    result = []
    coding = {item['tag']: item for item in ledger['addition_coding']}
    for row in ledger['additions']:
        item = coding[row['tag']]
        values = edits(item['codes'])
        core_na = values.pop('core_na', None)
        artifact = values.pop('artifact', '')
        record = row | dict.fromkeys(CORE + DETAIL, 'na' if core_na else 'nr')
        record |= dict.fromkeys(INTEGRATION, 'none' if row['reading_level'].startswith('AI-T') else 'nr')
        record |= values
        pdf = scratch / 'pdfs' / f"{row['tag']}.pdf"
        record['pdf_path'] = str(pdf) if pdf.is_file() else 'none'
        locators = dict.fromkeys(['C7', 'C8', 'C9', 'C10', 'C14', 'C15', 'C16', 'baselines_named'], item['eval_loc'])
        locators.update(dict.fromkeys(['gain_regime', 'no_gain_regime', 'limitations_stated'], item['gain_loc']))
        record['evidence'] = ' | '.join(f"{k}: {locators.get(k, item['design_loc'])}" for k in values)
        record['evidence'] = record['evidence'] or f"identity: {item['design_loc']}"
        if artifact:
            record['evidence'] += f' | artifact: {artifact}'
        if row['tag'] == 'JellyfishJournal':
            record['identifier_aliases'] = 'doi 10.1109/RTSS55097.2022.00032'
        result.append(normalize(record) | {'lane': 'R15'})
    return result


def audit(ledger, source):
    identity, coding, wrong = [], [], set()
    for item in ledger['identity_review']:
        row = source[item['id']]
        check = item['status']
        if check == 'WRONG':
            wrong.add(row['id'])
        corrections = edits(item['edits'])
        url = item['source_override'] or ('https://doi.org/' + row['doi'] if row['doi'] not in MISSING else row['url'])
        identity.append([row[k] for k in ('id', 'title', 'first_author', 'year', 'venue', 'doi', 'arxiv')] +
                        [item['sample_stratum'], check, url, item['note'], item['edits']])
        if corrections:
            row.update(corrections)
            row['audit_fixes'] = f"Identity {row['id']} " + ', '.join(corrections)
    for item in ledger['coding_review']:
        sample = normalize(item['sample'])
        row = source[sample['id']]
        corrections = edits(item['changes'])
        fields = list(CELL_LOCATOR) if item['sample']['lane'] == 'S2' else list(CELL_LOCATOR)[:-1]
        for field in fields:
            old = sample[field]
            checked = corrections.get(field, old)
            locator = item[CELL_LOCATOR[field]]
            status = 'DISAGREE' if checked != old else 'AGREE'
            coding.append([row['id'], row['title'], field, old, checked, status, locator, item['reason'],
                           sample['pdf_path'], sample['evidence']])
            if status == 'DISAGREE':
                row[field] = checked
                row['evidence'] += f' | R15 {field}: {locator}'
        if corrections:
            row['audit_fixes'] = ' || '.join(uniq([row.get('audit_fixes', ''),
                                                  f"Coding {row['id']} " + ', '.join(corrections)]))
    return identity, coding, wrong


def axes(column, value):
    return {('other:<text>' if token.startswith('other:') else token) for token in codes(value)} - MISSING


def cross_tabs(rows):
    answer = {}
    for a, b in PAIRS:
        left = CATEGORIES[a].split()
        right = CATEGORIES[b].split()
        cells = defaultdict(list)
        lm, rm = Counter(), Counter()
        n = 0
        for row in rows:
            x, y = axes(a, row[a]), axes(b, row[b])
            left += sorted(x - set(left))
            right += sorted(y - set(right))
            if x and y:
                n += 1
                lm.update(x)
                rm.update(y)
                for pair in itertools.product(x, y):
                    cells[pair].append(row['id'])
        answer[a, b] = (left, right, cells, lm, rm, n)
    return answer


def heading(sheet, row):
    for cell in sheet[row]:
        cell.fill = PatternFill('solid', fgColor='19415D')
        cell.font = Font(color='FFFFFF', bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical='center')


def sizing(sheet, widths, freeze='B2'):
    for index, width in enumerate(widths, 1):
        sheet.column_dimensions[get_column_letter(index)].width = width
    sheet.freeze_panes = freeze


def workbook(path, merged, cross, identity, coding, coverage, handoff):
    wb = Workbook()
    wb.properties.creator = 'Doan Van Tai'
    comp = wb.active
    comp.title = 'So_sanh'
    comp.append(FIELDS + EXTRA)
    for r in merged:
        comp.append([int(r[k]) if k == 'year' and r[k].isdigit() else r.get(k) for k in FIELDS + EXTRA])
    heading(comp, 1)
    sizing(comp, [15, 75, 28, 10, 32, 17, 16, 36, 17, 55, 43, 28, 58] + [26] * 40)
    comp.auto_filter.ref = comp.dimensions

    stats = wb.create_sheet('Thong_ke')
    years = sorted({r['year'] for r in merged})
    stats.append(['Mỗi mã trong ô đa chọn được đếm một lần mỗi công trình. Văn bản giữ nguyên giá trị.'])
    stats.append(['Cột', 'Giá trị', 'Tổng', *years])
    for column in FIELDS + EXTRA:
        totals = defaultdict(Counter)
        for row in merged:
            value = row.get(column) or 'nr'
            multi = column in CORE + INTEGRATION + ['lane', 'source_rows', 'source_strands']
            for token in codes(value) if multi else [value]:
                totals[token][row['year']] += 1
        for value, counts in sorted(totals.items(), key=lambda pair: (-sum(pair[1].values()), pair[0])):
            stats.append([column, value, sum(counts.values()), *(counts[y] for y in years)])
    heading(stats, 2)
    sizing(stats, [28, 95] + [12] * 12, 'C3')
    stats.auto_filter.ref = f'A2:{get_column_letter(stats.max_column)}{stats.max_row}'

    matrix = wb.create_sheet('Bang_cheo')
    matrix.append(['Ô 0 tô đỏ nhạt, ô 1 tô vàng. Margin dùng công trình có mã ở cả hai trục.'])
    sizing(matrix, [34] + [24] * 18, 'B3')
    sparse_tab = wb.create_sheet('O_trong')
    sparse_tab.append(['Ma trận', 'Mã hàng', 'Mã cột', 'n', 'Margin hàng', 'Margin cột', 'ID trong ô',
                       'Ô khác cùng hàng và ID', 'Ô khác cùng cột và ID'])
    sparse = []
    for (a, b), (left, right, cells, lm, rm, n) in cross.items():
        name = f'{a} × {b}'
        matrix.append([name, f'n ở cả hai trục = {n}'])
        matrix.append([a + ' / ' + b, *right, 'Margin hàng'])
        heading(matrix, matrix.max_row)
        for x in left:
            matrix.append([x, *(len(cells[x, y]) for y in right), lm[x]])
            for j, y in enumerate(right, 2):
                hits = cells[x, y]
                if len(hits) <= 1:
                    matrix.cell(matrix.max_row, j).fill = PatternFill('solid', fgColor='FFF0BC' if hits else 'FFDAD8')
                if len(hits) <= 1 and lm[x] >= 3 and rm[y] >= 3:
                    same_row = '; '.join(f"{k} ({', '.join(cells[x, k])})" for k in right if k != y and cells[x, k])
                    same_col = '; '.join(f"{k} ({', '.join(cells[k, y])})" for k in left if k != x and cells[k, y])
                    row = [name, x, y, len(hits), lm[x], rm[y], ', '.join(hits), same_row, same_col]
                    sparse.append(row)
                    sparse_tab.append(row)
        matrix.append(['Margin cột', *(rm[y] for y in right)])
        matrix.append([])
    heading(sparse_tab, 1)
    sizing(sparse_tab, [16, 30, 29, 9, 14, 14, 20, 105, 105], 'D2')
    sparse_tab.auto_filter.ref = sparse_tab.dimensions

    check = wb.create_sheet('Kiem_tra')
    sections = [
        ('Định danh (seed 20261211)',
         ['ID', 'Title gốc', 'Tác giả nguồn', 'Năm nguồn', 'Venue nguồn', 'DOI nguồn', 'arXiv nguồn',
          'Tầng lấy mẫu', 'Kết quả', 'Nguồn kiểm', 'Nhận xét', 'Chỉnh sửa'], identity),
        ('Mã hóa (seed 20261212)',
         ['ID', 'Title', 'Cột', 'Giá trị lane', 'Giá trị đã kiểm', 'Kết quả', 'Locator đã kiểm',
          'Bằng chứng', 'PDF đọc', 'Evidence gốc'], coding),
        ('Độ phủ và bàn giao', ['Hạng mục', 'Tên', 'ID', 'Quyết định', 'Bằng chứng'],
         [[r[k] for k in ('origin', 'name', 'id', 'status', 'note')] for r in coverage]),
        ('Core coding các hàng handoff', ['Handoff', 'Source ID'] + CORE + DETAIL + ['evidence'],
         [[r['handoff'], r['id']] + [r[k] for k in CORE + DETAIL + ['evidence']] for r in handoff]),
    ]
    for title, header, rows in sections:
        check.append([title])
        check.append(header)
        heading(check, check.max_row)
        for row in rows:
            check.append(row)
        check.append([])
    sizing(check, [23, 75, 31, 43, 57, 18, 47, 75, 60, 65, 60, 65] + [29] * 15, 'B3')
    for tab in wb:
        for row in tab.iter_rows():
            for cell in row:
                if cell.data_type == 'f':
                    cell.data_type = 's'
    wb.save(path)
    return sparse


def md_table(headers, rows):
    def line(row):
        return '| ' + ' | '.join(str(v).replace('|', '\\|').replace('\n', ' ') for v in row) + ' |'
    return '\n'.join([line(headers), line(['---'] * len(headers)), *(line(r) for r in rows)]) + '\n'


def markdown(out, added, sparse):
    table = ['# R15 · Bảng mã hóa bổ sung', '', 'Doan Van Tai · Đọc kiểm theo brief R15.', '']
    for strand, rows in itertools.groupby(sorted(added, key=lambda r: (r['strand'], -int(r['year']), r['id'])),
                                           key=lambda r: r['strand']):
        table.extend([f'## {strand}', ''])
        for r in rows:
            table.extend([f"### {r['id']} · {r['title']}", '',
                          md_table(['Column', 'Value'], ((k, r[k]) for k in FIELDS if k != 'title'))])
    (out / 'TABLE.md').write_text('\n'.join(table), encoding='utf-8')
    desc = ('# R15 · Các ô có 0–1 công trình\n\n'
            'Margin đếm công trình duy nhất có mã ở cả hai trục. Bỏ nr và na khỏi trục. '
            'Mỗi mã đa chọn đếm một lần mỗi công trình. '
            'Ô lân cận gồm các ô có dữ liệu cùng hàng hoặc cùng cột.\n\n')
    for name, rows in itertools.groupby(sparse, key=lambda r: r[0]):
        desc += f'## {name}\n\n'
        desc += md_table(['Mã hàng', 'Mã cột', 'n', 'Margin hàng', 'Margin cột', 'ID trong ô',
                          'Ô khác cùng hàng', 'Ô khác cùng cột'],
                         ([r[1], r[2], f'**{r[3]}**', *r[4:]] for r in rows)) + '\n'
    (out / 'sparse_cells.md').write_text(desc, encoding='utf-8')


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--scratch', type=Path, required=True)
    parser.add_argument('--out', type=Path, default=here)
    parser.add_argument('--inputs', type=Path, default=here / 'audit_inputs.json')
    args = parser.parse_args()
    ledger = json.loads(args.inputs.read_text(encoding='utf-8'))
    source, hashes, lane_counts = {}, {}, {}
    for lane in ('S1', 'S2', 'S3'):
        path = args.repo / lane / 'table.csv'
        hashes[lane] = hashlib.sha256(path.read_bytes()).hexdigest()
        data = read_csv(path)
        lane_counts[lane] = len(data)
        for row in data:
            assert row['id'] not in source, row['id']
            source[row['id']] = normalize(row) | {'lane': lane}
    identity, coding, wrong = audit(ledger, source)
    added = make_additions(ledger, args.scratch)
    all_rows = source | {r['id']: r for r in added}
    handoff = [all_rows[item['id']] | {'handoff': item['name']}
               for item in ledger['coverage'] if item['origin'] == 'Handoff']
    assert len(handoff) == 7, len(handoff)
    eligible = [r for r in source.values() if r['id'] not in wrong] + added
    groups = group_rows(eligible)
    merged = sorted(map(merge_group, groups),
                    key=lambda r: (-int(r['year']), r['peer_reviewed'] != 'yes', r['title'].casefold()))
    assert sum(len(g) for g in groups) == len(eligible)
    assert len(group_rows(merged)) == len(merged)
    args.out.mkdir(parents=True, exist_ok=True)
    write_csv(args.out / 'merged.csv', FIELDS + EXTRA, merged)
    write_csv(args.out / 'table.csv', FIELDS, added)
    write_csv(args.out / 'handoff_core.csv', ['handoff'] + FIELDS, handoff)
    cross = cross_tabs(merged)
    sparse = workbook(args.out / 'SURVEY.xlsx', merged, cross, identity, coding, ledger['coverage'], handoff)
    markdown(args.out, added, sparse)
    agreement = {col: dict(Counter(r[5] for r in coding if r[2] == col)) for col in CELL_LOCATOR}
    result = {
        'lane_input_counts': lane_counts, 'sha256_inputs': hashes, 'excluded_wrong': sorted(wrong),
        'input_additions': len(added), 'merged_count': len(merged), 'dedup_collapsed_rows': len(eligible) - len(merged),
        'dedup_groups': [[r['id'] for r in g] for g in groups if len(g) > 1],
        'year_counts': dict(sorted(Counter(r['year'] for r in merged).items())),
        'identity': dict(Counter(r[8] for r in identity)),
        'identity_strata': dict(Counter(r[0].split('-')[0] + ' ' + r[7] for r in identity)),
        'coding': agreement, 'sparse_cells': len(sparse),
        'sparse_by_pair': dict(Counter(r[0] for r in sparse)),
        'handoff_count': len(handoff), 'pair_n': {f'{a} × {b}': v[-1] for (a, b), v in cross.items()},
    }
    (args.out / 'metrics.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f"{len(eligible)} dòng hợp lệ → {len(merged)} công trình, {len(sparse)} ô thưa")
    print(f"Định danh {result['identity']}; mã hóa {agreement}")


if __name__ == '__main__':
    main()
