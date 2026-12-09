"""Reobserve eNB feedback on exposed SYS2 traces with byte-identical payload trace."""
from concurrent.futures import ThreadPoolExecutor
import argparse
import json
from pathlib import Path
import subprocess
from time import perf_counter
from capture import ROOT, ORIGINAL, sha, capture

OLD = ('cal','heldout')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('split',choices=OLD)
    args=cli.parse_args()
    subprocess.run(['sha256sum','-c','feedback.sha256'],cwd=ROOT,check=True)
    if args.split=='heldout':
        subprocess.run(['sha256sum','-c','feedback_replay_release.sha256'],cwd=ROOT,check=True)
    subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=ORIGINAL/args.split,check=True)
    rows=json.loads((ORIGINAL/args.split/'manifest.json').read_text())
    name=f'feedback_{args.split}'
    out=ROOT/name
    out.mkdir()
    begin=perf_counter()
    with ThreadPoolExecutor(max_workers=5) as pool:
        assets=list(pool.map(lambda row:capture(row|{'arm':'stock','cqi_cap':15},name),rows))
    assert len(assets)==240 and {r['ns3_run'] for r in assets}=={r['ns3_run'] for r in rows}
    assert all(a['sha256']==b['sha256'] for a,b in zip(assets,rows,strict=True))
    manifest=out/'manifest.json'
    manifest.write_text(json.dumps(assets,indent=2)+'\n')
    (out/'manifest.sha256').write_text(f'{sha(manifest)}  {manifest.name}\n')
    print(f'{name}: {len(assets)}/240 stdout SHA-match, {perf_counter()-begin:.2f}s')
