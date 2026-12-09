from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import unicodedata

lane = Path(__file__).resolve().parents[1]
pdf_dir = Path('/home/vantai/papers/r2/p3loop/S2')
provenance = '**Người thực hiện** Codex (job S2, theo brief do Claude soạn). Tác giả chưa đọc.'
report_stems = ['LOCAL', 'TABLE', 'SEARCH_LOG', 'PAYWALLED', 'TREND', 'REPORT']
for stem in report_stems:
    report = lane / (stem + '.md')
    assert report.read_text().splitlines()[0] == provenance, report
    for target in re.findall(r'\]\((<[^>]+>|[^()]+)\)', report.read_text()):
        target = target.strip('<>')
        if not target.startswith(('https://', '#')):
            assert (lane / target.split('#')[0]).exists(), (report, target)
print('PASS provenance and local Markdown targets in', len(report_stems), 'reports')

with (lane / 'SCREENED.csv').open() as f:
    screened = list(csv.DictReader(f))
with (lane / 'TABLE.csv').open() as f:
    rows = list(csv.DictReader(f))
ids = {r['id'] for r in rows}
hits = [re.search(r'S2-\d{2}', line['screen']).group() for line in screened if line['screen'].startswith('KEEP')]
assert set(hits) <= ids
titles = {re.sub('[^a-z0-9]', '', unicodedata.normalize('NFKD', row['title'].lower()).encode('ascii', 'ignore').decode())
          for row in screened}
assert len(titles) >= 60 and len(ids) == len(rows)
years = Counter(r['year'] for r in rows)
venues = Counter(r['venue_type'] for r in rows)
levels = Counter(r['read_level'] for r in rows)
print('PASS', len(screened), 'screening records,', len(titles), 'distinct normalized titles')
print('PASS', len(rows), 'retained studies;', dict(sorted(years.items())), dict(venues), dict(levels))
topic_sets = [set('02 03 04 05 06 08'.split()), set('12 13 17 19 21'.split()),
              set('01 07 10 11 22 23'.split()), set('09 15 16'.split()),
              set('14 18 20'.split())]
assert sum(map(len, topic_sets)) == len(rows)
assert {'S2-' + item for topic in topic_sets for item in topic} == ids
trend = (lane / 'TREND.md').read_text()
for topic in topic_sets:
    subset = Counter(r['year'] for r in rows if r['id'][3:] in topic)
    expected = '| ' + ' | '.join(str(subset[str(y)]) for y in range(2023, 2027)) + f' | {len(topic)} |'
    assert expected in trend, (topic, expected)
print('PASS five annual topic counts match TREND.md')

pdf_paths = sorted(pdf_dir.glob('*.pdf'))
retained_local = {Path(row['local_path']) for row in rows if row['local_path']}
with (lane / 'evidence/sources.tsv').open() as f:
    sources = dict(csv.reader(f, delimiter='\t'))
manifest = []
for pdf in sorted(set(pdf_paths) | retained_local):
    info = subprocess.check_output(['pdfinfo', str(pdf)], text=True)
    pages = int(re.search(r'^Pages:\s+(\d+)$', info, re.MULTILINE).group(1))
    first = subprocess.check_output(['pdftotext', '-f', '1', '-l', '1', str(pdf), '-'], text=True)
    assert 2 <= pages and sum(c.isalnum() for c in first) > 100, pdf
    if pdf in pdf_paths:
        kind = 'standard' if 'ETSI_TS_' in pdf.name else 'paper'
        manifest.append((pdf.name, kind, pages, pdf.stat().st_size, sha256(pdf.read_bytes()).hexdigest(), sources[pdf.name]))
with (lane / 'PDF_MANIFEST.csv').open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['filename', 'kind', 'pages', 'bytes', 'sha256', 'source_url'])
    writer.writerows(manifest)
print('PASS PDF format / first-page text', len(set(pdf_paths) | retained_local), 'unique files')
print('S2 PDF folder', len(manifest), 'files', dict(Counter(row[1] for row in manifest)))
