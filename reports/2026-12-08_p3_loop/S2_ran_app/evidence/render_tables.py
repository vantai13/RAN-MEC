from pathlib import Path
import csv
from collections import Counter

lane = Path(__file__).resolve().parents[1]
refs = Path('/home/vantai/papers/r2/p3loop/S2')
provenance = '**Người thực hiện** Codex (job S2, theo brief do Claude soạn). Tác giả chưa đọc.'
with (lane / 'evidence/rows.txt').open() as src:
    table = csv.DictReader(src, delimiter='|')
    fields = table.fieldnames
    rows = list(table)

vocab = {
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
for index, row in enumerate(rows, 1):
    assert row['id'] == f'S2-{index:02d}' and None not in row and all(v is not None for v in row.values()), row
    for key, allowed in vocab.items():
        if row[key] or key != 'evaluation':
            assert set(row[key].split('+')) <= set(allowed.split()), (index, key, row[key])
    if row['local_path'].startswith('@'):
        row['local_path'] = str(refs / (row['local_path'][1:] + '.pdf'))
    if row['local_path']:
        assert Path(row['local_path']).is_file(), row['local_path']
    assert row['evidence']

with (lane / 'TABLE.csv').open('w', newline='') as out:
    writer = csv.DictWriter(out, fields)
    writer.writeheader()
    writer.writerows(rows)

label = 'The shared codebook has no generic proceedings label. Here `top_conf` codes archival conference papers, including IEEE ICC/VTC/FCN/GLOBECOM and IFIP Networking, without implying equal venue selectivity. Blank DOI marks an official proceedings URL in the evidence field. Blank evaluation/dataset marks unread or unverified detail. Gains are as reported unless marked calculation. Numerical includes system-level simulation when the source does not identify ns-3 or OMNeT++. Component tags are S2 mappings to Paper 3.'
content = [provenance, '', '# S2 codebook', '', label]
escape = lambda s: s.replace('|', '&#124;').replace('\n', ' ')
for labels, chosen in [
    ('Studies and evidence', ['id','title','year','venue','venue_type','doi_or_arxiv','read_level','local_path','evidence']),
    ('Problem, action and evaluation', ['id','problem','trigger','actor','info_used','method','traffic','evaluation','datasets','metric','gain','code_public','paper3_component']),
]:
    content += ['', '## ' + labels, '', '| ' + ' | '.join(chosen) + ' |',
                '| ' + ' | '.join(['---'] * len(chosen)) + ' |']
    content.extend('| ' + ' | '.join(escape(row[key]) for key in chosen) + ' |' for row in rows)
(lane / 'TABLE.md').write_text('\n'.join(content) + '\n')
print('PASS', len(rows), 'rows', len(fields), 'columns', Counter(row['year'] for row in rows), Counter(row['read_level'] for row in rows))
