"""Capture new independent episode splits with the original frozen ns-3 executable."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT.parent/'2026-12-07_huong3_sys2'/'native'
sys.path.insert(0,str(ORIGINAL))
import run

CONFIG = json.loads((ROOT/'fresh_config.json').read_text())


def checked(path):
    subprocess.run(['sha256sum','-c',path],cwd=ROOT,check=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('split',choices=tuple(CONFIG))
    cli.add_argument('--workers',default=4,type=int)
    args = cli.parse_args()
    checked('capture.sha256')
    if args.split != 'cal2':
        checked('truth.sha256')
    run.ROOT = ROOT/'native'
    run.CONFIG['sampler'].update(CONFIG)
    original_scenarios = run.scenarios

    def scenarios(split):
        rows = original_scenarios(split)
        if split == 'shift2':
            return (row|{'fading':'eva','treatment':'d_eva_same_distances'} for row in rows)
        return rows

    run.scenarios = scenarios
    run.execute(args.split,args.workers,None)
