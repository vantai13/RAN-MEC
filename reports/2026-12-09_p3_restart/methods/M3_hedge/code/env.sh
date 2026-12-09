# Source from R2A_coupling/code. M10 and legacy fixtures are referenced read-only.
export R1A_M10_INPUTS="${R1A_M10_INPUTS:-$(realpath ../../..)/2026-12-08_p3_math}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
P="$R1A_M10_INPUTS/M10_v23/.venv/bin/python3"
