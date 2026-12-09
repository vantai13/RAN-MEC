"""Score explicit evaluation seeds from an existing directory of M3 raw files."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "code"))
from runs.hedge_score import TRAIN, score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("eval_seeds", type=int, nargs="+")
    args = parser.parse_args()
    seeds = tuple(sorted(set(args.eval_seeds)))
    if len(seeds) != len(args.eval_seeds) or set(seeds) & set(TRAIN):
        parser.error("Evaluation seeds must be unique and disjoint from training")
    score(args.raw_dir, args.output_dir, seeds)


if __name__ == "__main__":
    main()
