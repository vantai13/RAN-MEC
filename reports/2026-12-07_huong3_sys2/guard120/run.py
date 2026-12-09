"""Run the existing locked native kernel in the one predeclared fixed-distance scope."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent / 'native'))
import run as native

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('split',choices=('guard120_cal','guard120_truth'))
    args = parser.parse_args()
    subprocess.run(['sha256sum','-c','source.sha256'],cwd=ROOT,check=True)
    if args.split == 'guard120_truth':
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True)
    native.CONFIG['sampler'].update(json.loads((ROOT/'config.json').read_text()))
    native.execute(args.split,4,None)
