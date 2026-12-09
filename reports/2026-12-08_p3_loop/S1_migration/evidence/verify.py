import csv
import re
import subprocess
from collections import Counter
from itertools import groupby
from pathlib import Path

out = Path(__file__).resolve().parents[1]
pdf_folder = Path('/home/vantai/papers/r2/p3loop/S1')
with (out / 'TABLE.csv').open() as source:
    reader = csv.DictReader(source)
    columns = reader.fieldnames
    rows = list(reader)

expected = ('id title year venue doi_or_arxiv venue_type local_path problem trigger actor '
            'info_used method traffic evaluation datasets metric gain code_public paper3_component '
            'evidence read_level').split()
assert columns == expected
enums = {
    'venue_type': 'top_conf journal workshop arxiv',
    'trigger': 'migration handover maintenance_upgrade scaling_load failure path_change none',
    'actor': 'ran_mac ran_rrc_handover transport_core edge_orchestrator application_codec cross_layer',
    'info_used': 'channel queue app_frame_pduset deadline forecast twin_model state_sync_progress none',
    'method': 'rule optimization learning_rl control queueing_netcalc twin_whatif system_design',
    'traffic': 'xr_gaming video ar_inference urllc_control generic',
    'evaluation': 'testbed_real emulation ns3_omnet numerical trace_driven',
    'code_public': 'yes no unknown',
    'paper3_component': 'cutover_controller receiver_feedback certificate lending migration_break frame_drain none',
    'read_level': 'metadata abstract targeted full',
}
ids = {row['id'] for row in rows}
assert len(ids) == len(rows) == 23
assert ids == {f'S1-{i:02}' for i in range(1, 24)}
publication_ids = [r['doi_or_arxiv'].lower() for r in rows if r['doi_or_arxiv']]
assert len(set(publication_ids)) == len(publication_ids)
for row in rows:
    assert all(row[key] for key in expected if key not in {'doi_or_arxiv', 'local_path'})
    for key, values in enums.items():
        codes = row[key].split('+')
        assert len(codes) == len(set(codes))
        assert len(codes) == 1 or key in {'method', 'info_used', 'evaluation'}
        assert set(codes) <= set(values.split()), (key, row['id'])
    path = row['local_path']
    assert not path or Path(path).is_file()

header = '**Người thực hiện** Codex (job S1, theo brief do Claude soạn). Tác giả chưa đọc.'
with (out / 'TABLE.md').open('w') as stream:
    stream.write(header + '\n\n# S1 evidence table\n\n')
    stream.write('One row per work, grouped by the ID used in TREND and SCREEN. '
                 'The CSV is the machine-readable table. Issue/proceedings year takes precedence '
                 'over Early Access year. The codebook has no general conference label; '
                 '`top_conf` is used for formal conference proceedings including ISIE. '
                 'For codebook values, `none` under datasets means no named reusable dataset '
                 'was identified in the evidence read. USENIX items without a DOI/arXiv ID use '
                 'the proceedings link in the evidence column. Varying measurement clocks are '
                 'described explicitly. Papers with abstract-only evidence carry it in read_level.\n\n')
    stream.write('| ' + ' | '.join(columns) + ' |\n')
    stream.write('| ' + ' | '.join(['---'] * len(columns)) + ' |\n')
    for row in rows:
        values = []
        for col in columns:
            val = row[col].replace('|', r'\|')
            if col == 'local_path' and val:
                val = f'[{Path(val).name}](<{val}>)'
            elif col == 'doi_or_arxiv' and val.startswith('10.'):
                val = f'[{val}](https://doi.org/{val})'
            elif col == 'doi_or_arxiv' and val.startswith('arXiv:'):
                val = f'[{val}](https://arxiv.org/abs/{val.split(":", 1)[1]})'
            values.append(val)
        stream.write('| ' + ' | '.join(values) + ' |\n')

with (out / 'evidence/SCREEN.csv').open() as stream:
    screened = list(csv.DictReader(stream))
assert len(screened) == 111
assert sum(x['status'] != 'duplicate' for x in screened) == 100
assert sum(x['status'] == 'K' for x in screened) == 13
assert all(x['reason'] and (not x['evidence_id'] or x['evidence_id'] in ids) for x in screened)
assert Counter(r['year'] for r in rows) == {'2022':1, '2023':2, '2024':6, '2025':5, '2026':9}

pdfs = sorted(pdf_folder.glob('*.pdf'))
assert len(pdfs) == 15 and not list(pdf_folder.glob('*.part'))
for pdf in pdfs:
    assert re.match(r'\d{4}_[A-Za-z]+_[A-Za-z].+\.pdf$', pdf.name), pdf.name
    result = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, check=True, text=True)
    assert int(re.search(r'^Pages:\s+(\d+)', result.stdout, re.M).group(1)) >= 1

replay = out / 'evidence/G3_INGRESS.csv'
with replay.open() as stream:
    points = list(csv.DictReader(stream))
assert len(points) == 144
points.sort(key=lambda p: (p['regime'], p['configured_break_ms'], p['seed'], p['window_ms']))
def pair_key(point):
    return (point['regime'], point['configured_break_ms'], point['seed'], point['window_ms'])
for key, group in groupby(points, pair_key):
    actual = list(group)
    assert len(actual) == 2 and len({p['offered_frames'] for p in actual}) == 1, key
    assert {float(p['applied_break_ms']) for p in actual} == {0, float(key[1])}, key

markdown = ['LOCAL.md', 'TABLE.md', 'SEARCH_LOG.md', 'PAYWALLED.md', 'TREND.md', 'REPORT.md']
for basename in markdown:
    path = out / basename
    contents = path.read_text()
    assert contents.splitlines()[0] == header, path
    for href in re.findall(r'\]\(([^)]+)\)', contents):
        if href.startswith('http'):
            continue
        assert (out / href.strip('<>')).exists(), (path, href)
assert sum(line.startswith('| S1-') for line in (out/'TABLE.md').read_text().splitlines()) == len(rows)
print('PASS 23 codebook rows, 21 columns, unique IDs/DOIs and readable local paths')
print('PASS 111 search rows, 100 unique indexed records and 13 retained indexed records')
print('PASS 15 PDF headers/page counts and file naming')
print('PASS 144 ingress rows, 72 matched baseline/sensitivity pairs')
print('PASS six Markdown deliverables, provenance headers and local links')
print('Read levels:', dict(Counter(r['read_level'] for r in rows)))
print('Venue types:', dict(Counter(r['venue_type'] for r in rows)))
