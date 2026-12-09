# RAN–MEC full manuscript v05 · reproduction materials

Owner: Doan Van Tai. This is a local research artifact. The paper ZIP contains the IEEEtran manuscript and figures. This ZIP additionally contains the original experiment sources, configuration, calibration data, recorded traces and results used by the paper. It keeps earlier design and outcome boundaries separate.

## Check the copy

Run `sha256sum -c MANIFEST.sha256` at the extracted package root. All raw data and source bytes indexed there are as archived. For portability, paths in historical `*.sha256` files that pointed to the original WSL checkout are copied to relative paths where the files are included. Published and third-party papers are accessed through the cited bibliographic records. User-supplied review texts used as hashed audit inputs are in `review_inputs`.

## Recheck outcomes

Python 3.14 with NumPy, Numba and Matplotlib was used for P4 and P5. Python-only checks for native LTE use CSV traces already archived. See `recheck.sh` for the independent reanalysis; it creates a disposable copy because the original experiment scripts use exclusive creation. Run `bash recheck.sh` from this folder after activating the environment. It compares the fresh audit and summaries against the saved ones and repeats the key manuscript evidence checks. It does not regenerate RF outcomes.

For full simulation reruns, follow the individual DESIGN, REPORT and log files. Use an independent output folder and remove only the archived outputs from that working copy before invoking exclusive writers. For P5, run `block.py calibrate`, write calibration hashes, run `block.py evaluate`, write the evaluation hash and run `score.py`. For P7 run `run.py`, then the independent `audit.py` and `score.py`. To rebuild the native radio model and known-capacity fixture, use ns-3.47 release sources corresponding to revision e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f, the EPA trace bundled with ns-3, and set `NS3_DIR` before running their build scripts. Proprietary materials and system-built ns-3 binaries are not part of this package. The native `inputs.sha256` retains the original reference checksums for those external simulator inputs.

## Locator

- `reports/..._p1`: controlled FIFO exact oracle and matching
- `reports/..._long_paper`: larger FIFO and TCP loopback
- `reports/..._p4`: segmentation, denominator and byte frontier
- `reports/..._p5`: calibration, serialized block records and interval checks
- `reports/..._ran_validation`: separately calibrated socket-level LTE probes
- `reports/..._p6`: native queue traces and known-capacity simulator replay
- `reports/..._p7_generalization`: fresh FIFO profiles
- `reports/..._p7`: literature report, retrieval log and pending candidates
