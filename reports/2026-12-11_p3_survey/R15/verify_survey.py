"""Independently validate the exported work counts, matrices and audit ledgers."""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import load_workbook


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def tokens(text):
    return {x.strip() for x in (text or '').split(';')} - {'', 'nr', 'na'}


def axis_values(row, key):
    return {'other:<text>' if x.startswith('other:') else x for x in tokens(row[key])}


def norm(kind, value):
    value = value.casefold()
    if kind == 'doi':
        return re.sub(r'^(https?://(dx\.)?doi\.org/|doi:)', '', value).rstrip('.')
    if kind == 'arxiv':
        return re.sub(r'v[0-9]+$', '', value.rsplit('/', 1)[-1])
    return ''.join(x for x in unicodedata.normalize('NFKD', value) if x.isalnum())


out = Path(sys.argv[1])
data = read_csv(out / 'merged.csv')
lookup = {r['id']: r for r in data}
assert len(lookup) == len(data)
metrics = json.loads((out / 'metrics.json').read_text())
for lane, digest in metrics['sha256_inputs'].items():
    actual = hashlib.sha256((out.parent / lane / 'table.csv').read_bytes()).hexdigest()
    assert actual == digest, lane
    assert len(read_csv(out.parent / lane / 'table.csv')) == metrics['lane_input_counts'][lane]
print('PASS SHA-256 và số hàng nguồn S1/S2/S3')

added = read_csv(out / 'table.csv')
handoff = read_csv(out / 'handoff_core.csv')
assert len(handoff) == metrics['handoff_count'] == 7
assert len({r['handoff'] for r in handoff}) == 7
assert len(added) == metrics['input_additions']
assert len(data) == metrics['merged_count']
assert (sum(metrics['lane_input_counts'].values()) + len(added)
        - len(metrics['excluded_wrong']) - metrics['dedup_collapsed_rows'] == len(data))
owners = {}
identifiers = {}
for row in data:
    for original in tokens(row['source_rows']):
        assert original not in owners
        owners[original] = row['id']
    fields = [(k, row[k]) for k in ('title', 'doi', 'arxiv') if tokens(row[k])]
    fields += [tuple(alias.split(' ', 1)) for alias in tokens(row['identifier_aliases'])]
    for kind, value in fields:
        key = (kind, norm(kind, value))
        assert key not in identifiers or identifiers[key] == row['id'], key
        identifiers[key] = row['id']
assert not set(metrics['excluded_wrong']) & owners.keys()
assert len(owners) == sum(metrics['lane_input_counts'].values()) + len(added) - len(metrics['excluded_wrong'])
assert all(r['id'] in owners for r in handoff)
assert all(r['C1'] not in ('', 'na') and r['evidence'] for r in handoff)
assert dict(Counter(r['year'] for r in data)) == metrics['year_counts']
for row in added:
    for field in ('title', 'first_author', 'url', 'year', 'reading_level', 'evidence'):
        assert row[field] not in ('', 'nr', 'na'), (row['id'], field)
    if row['reading_level'].startswith('AI-T'):
        assert Path(row['pdf_path']).is_file(), row['id']
print(f'PASS định danh và handoff, {len(owners)} nguồn hợp lệ, {len(data)} công trình, {len(handoff)} handoff')

wb = load_workbook(out / 'SURVEY.xlsx')
assert wb.sheetnames == ['So_sanh', 'Thong_ke', 'Bang_cheo', 'O_trong', 'Kiem_tra']
rows = iter(wb['So_sanh'].values)
fields = next(rows)
observed = [{key: str(value) if value is not None else '' for key, value in zip(fields, values)} for values in rows]
assert observed == data
print('PASS sheet So_sanh khớp CSV từng ô')

stats = iter(wb['Thong_ke'].values)
next(stats)
years = next(stats)[3:]
counts = defaultdict(Counter)
for row in data:
    for k, value in row.items():
        multi = re.fullmatch('[CI][0-9]+', k) or k in ('lane', 'source_rows', 'source_strands')
        values = {x.strip() for x in value.split(';') if x.strip()} if multi else {value or 'nr'}
        for entry in values:
            counts[(k, entry)][row['year']] += 1
recorded = set()
for column, value, n, *year_n in stats:
    key = (column, value)
    assert key not in recorded
    recorded.add(key)
    observed = counts[key]
    assert n == sum(observed.values())
    assert year_n == [observed[y] for y in years]
assert recorded == counts.keys()
print(f'PASS {len(recorded)} dòng thống kê tổng và theo năm')

pairs = iter(wb['Bang_cheo'].iter_rows())
next(pairs)
want_sparse = {}
cells_checked = 0
matrices = 0
for row in pairs:
    if row[0].value is None:
        continue
    name = row[0].value
    a, b = name.split(' × ')
    matrices += 1
    headers = [cell.value for cell in next(pairs) if cell.value is not None][1:-1]
    group = [(r['id'], axis_values(r, a), axis_values(r, b)) for r in data]
    group = [(i, aa, bb) for i, aa, bb in group if aa and bb]
    assert row[1].value == f'n ở cả hai trục = {len(group)}'
    for values in pairs:
        title = values[0].value
        if title == 'Margin cột':
            assert [cell.value for cell in values[1:1+len(headers)]] == [
                sum(y in b_set for _, _, b_set in group) for y in headers]
            break
        total_a = sum(title in a_set for _, a_set, _ in group)
        assert values[len(headers)+1].value == total_a
        for y, cell in zip(headers, values[1:]):
            ids = [i for i, aa, bb in group if title in aa and y in bb]
            assert cell.value == len(ids), (name, title, y)
            cells_checked += 1
            if len(ids) <= 1:
                assert cell.fill.patternType == 'solid'
                assert cell.fill.fgColor.rgb.endswith('FFDAD8' if not ids else 'FFF0BC')
            total_b = sum(y in bb for _, _, bb in group)
            if len(ids) <= 1 and total_a >= 3 and total_b >= 3:
                want_sparse[name, title, y] = (tuple(ids), total_a, total_b)
assert matrices == 14
sparse_tab = list(wb['O_trong'].values)[1:]
assert len(sparse_tab) == len(want_sparse) == metrics['sparse_cells']
for name, a, b, n, total_a, total_b, ids, neighbors_a, neighbors_b in sparse_tab:
    observed, expected_a, expected_b = want_sparse.pop((name, a, b))
    assert tuple(ids.split(', ') if ids else ()) == observed
    assert (n, total_a, total_b) == (len(observed), expected_a, expected_b)
    ka, kb = name.split(' × ')
    expected_neighbors_a, expected_neighbors_b = defaultdict(set), defaultdict(set)
    for row in data:
        x = axis_values(row, ka)
        y = axis_values(row, kb)
        for xx in x:
            for yy in y:
                if xx == a and yy != b:
                    expected_neighbors_a[yy].add(row['id'])
                if yy == b and xx != a:
                    expected_neighbors_b[xx].add(row['id'])
    def parse_neighbors(value):
        return {key: set(s.split(', ')) for key, s in re.findall(r'(?:^|; )([^;]+) \(([^)]+)\)', value or '')}
    assert parse_neighbors(neighbors_a) == expected_neighbors_a, (name, a, b, 'same row')
    assert parse_neighbors(neighbors_b) == expected_neighbors_b, (name, a, b, 'same col')
assert not want_sparse
print(f'PASS {matrices} ma trận, {cells_checked} ô đếm, {len(sparse_tab)} ô thưa và ID lân cận')

identity, coding = Counter(), defaultdict(Counter)
pdfs = set()
section = ''
for row in wb['Kiem_tra'].values:
    if row[0] in ('Định danh (seed 20261211)', 'Mã hóa (seed 20261212)', 'Độ phủ và bàn giao'):
        section = row[0].split(' (')[0]
    if re.fullmatch(r'S[123]-[0-9]+', row[0] or ''):
        if section == 'Định danh':
            identity[row[8]] += 1
            assert row[9].startswith('https://')
        if section == 'Mã hóa':
            assert row[6] and row[8] and Path(row[8]).is_file()
            pdfs.add(row[8])
            assert row[5] == ('AGREE' if row[3] == row[4] else 'DISAGREE')
            coding[row[2]][row[5]] += 1
assert dict(identity) == metrics['identity'] and sum(identity.values()) == 33
assert {k: dict(x) for k, x in coding.items()} == metrics['coding']
assert len(pdfs) == 28 and sum(sum(x.values()) for x in coding.values()) == 204
print(f'PASS đối chiếu {sum(identity.values())} hàng định danh và {sum(sum(x.values()) for x in coding.values())} ô trên {len(pdfs)} PDF')
