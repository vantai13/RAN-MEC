import csv
import json
import re
from collections import Counter
from pathlib import Path
from unicodedata import normalize

folder = Path(__file__).resolve().parent
with (folder.parent / 'TABLE.csv').open() as stream:
    retained = {row['doi_or_arxiv'].lower(): row['id'] for row in csv.DictReader(stream) if row['doi_or_arxiv']}

# Reasons are in returned rank order. K is checked against the evidence table.
reasons = {
    'K': 'Retained in TABLE.csv with a source locator.',
    'S': 'Survey, taxonomy or conceptual background without primary migration evaluation.',
    'O': 'Off topic for stateful application cutover, based on title and available abstract.',
    'P': 'Placement/offload or aggregate scheduling without a comparable continuity experiment in the screened record.',
    'A': 'Candidate with unavailable full text, insufficient measurement detail, or unresolved artifact verification. See SEARCH_LOG.md.',
    'C': 'Adjacent platform, deployment protocol, or migration tool without an application continuity result in the screened record.',
    'E': 'Earlier or closely related version, with evidence represented through the extended work.',
}
decisions = {
    'openalex1': 'K A K K K A E S K E A S A E P S K A O K P A C S C',
    'openalex2': 'S K S A K K K E K P S S S P S P C C S O K P C P C',
    'openalex3': 'S P S O S S P S C S O S O S S S S S S S S S S S S',
    'forward_ums': 'S A A A O C C C K O S S P O S',
    'forward_rong': 'P S O K K P K C C O A P C A P A O O',
    'lookup_csm': 'K O O',
}

def title_key(title):
    return re.sub(r'[^a-z0-9]+', '', normalize('NFKC', title).lower())

seen_by_doi = {}
seen_by_title = {}
fields = ['query', 'rank', 'title', 'year_index', 'doi', 'url', 'paper_id',
          'status', 'evidence_id', 'reason']
query_status = {}
with (folder / 'SCREEN.csv').open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=fields)
    writer.writeheader()
    for query, codes in decisions.items():
        data = json.loads((folder / (query + '.json')).read_text())
        codes = codes.split()
        assert len(data) == len(codes), query
        query_status[query] = Counter()
        for rank, (paper, code) in enumerate(zip(data, codes), 1):
            title = paper['title']
            doi = (paper.get('doi') or '').lower()
            normalized_title = title_key(title)
            incoming_id = f'{query}:{rank}'
            previous = seen_by_doi.get(doi) or seen_by_title.get(normalized_title)
            ref = retained.get(doi, '')
            assert (code == 'K') == bool(ref), (query, rank, doi)
            status = 'duplicate' if previous else code
            reason = f'Same indexed work as {previous}.' if previous else reasons[code]
            if not previous:
                if doi:
                    seen_by_doi[doi] = incoming_id
                seen_by_title[normalized_title] = incoming_id
            query_status[query][status] += 1
            writer.writerow({
                'query': query, 'rank': rank, 'title': title,
                'year_index': (paper.get('published_date') or '')[:4],
                'doi': doi, 'url': paper.get('url') or '',
                'paper_id': paper.get('paper_id') or '',
                'status': status, 'evidence_id': ref, 'reason': reason,
            })
for query, count in query_status.items():
    print(query, 'returned', count.total(), 'unique', count.total()-count['duplicate'], dict(count))
totals = sum(query_status.values(), Counter())
print('TOTAL', totals.total(), 'unique', totals.total()-totals['duplicate'], dict(totals))
