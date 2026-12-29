# Computational verification · 28 December 2026

[Supplement index](README.md) · [SHA-256 list](SHA256SUMS) · [Integrity checker](verify.py)

The five full runs reproduced 19 + 20 + 62 + 25 + 51 = **177 numerical output files** byte for byte. The count excludes figures and manuscript PDFs. It counts files, including summaries and an inventory table, rather than independent experiments. The data are synthetic.

## Environment and method

Linux x86-64, CPython 3.12.16, Bash and the package versions in each supplement. Across the collection these include NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, Matplotlib 3.10.8, python-flint 0.9.0, SymPy 1.14.0, mpmath 1.3.0 and ReportLab 4.4.10. The C++ enumerations used g++ 14.2.0. Leave Python assertions enabled. The drivers constrain numerical library threads where indicated.

1. In a fresh checkout run `python3 verify.py`. This compares seven ZIPs and one directory manifest to the top-level hashes, then checks all eight manifests.
2. Work on a separate copy of the directory or a fresh extraction of a single ZIP. Keep the original outputs for comparison. In the directory containing its main README, install its pinned dependencies as needed.
3. Use the corresponding commands below. Some drivers overwrite data and figures. Differences in libraries, fonts, precision or hardware can affect byte comparisons. Check numeric tolerances and model assumptions before interpreting any difference.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLBACKEND=Agg
```

## Reading Time

**Archived results.** Inside [the directory](reading-time-from-a-quantum-reference/), run `python verify.py`. All 30 hashes and the supplied summary checks passed. The archived mean bounds on identifying one of 30 positions were 0.09388870 and 0.12460169. This check used the supplied hierarchy. The Bures tree and the full simulation were not rebuilt.

## Quantum Records

**Full run.** Run `python check.py` followed by `python reproduce.py --jobs 2`. All 19 regenerated result CSVs matched exactly. A separate comparison used the 5,000 validation rows of `results/direction.csv` in *Reading Time*. Match on model, seed and time, with a blank centered time mapped to zero. For the initial, negative and best_symmetric scores the largest absolute discrepancy over 15,000 values was about 1.33 × 10⁻¹⁵. The comparison extract itself was excluded from the 19 files.

## Agreement and Memory

**Selected checks.** Run the short sequence described in the archive README.

```sh
for task in twotime calibration contrast audit extras branches figures
do
    python "src/$task.py" || exit 1
done
```

The validation steps passed, including 768 projection checks. Seven regenerated CSV and JSON files matched the archived outputs. The full trajectory sweeps were outside this run. The small [classical example](examples/agreement.py) is a separate enumeration, independent of the simulation driver. It does not establish optimality over quantum measurements.

## Local Records

**Full run.** Run `python verify.py`, then `python -I -S src/certify.py --replay` and `bash run.sh`. The integer replay uses only the standard library. For the 319-site finite graph with junction bonds of 3/4, attainability for the earlier sign is bounded below by 0.91615 and prediction of the later sign is bounded above by 0.59236. All 20 files in the numerical comparison matched, comprising 18 CSV and two JSON files. The finite certificate applies to the stated preparation and allowed measurements.

## Temporal Orientation

**Full run.** Run `bash run.sh all`. The shorter `bash run.sh bridge` tests the principal comparison using archived companion inputs for some figures. At the specified age in the 16-site example, the differences between earlier and later success were approximately +2.382 and −1.858 percentage points. A second deterministic route checked ten sizes and 16 response times. The complete run reproduced 54 JSON and eight CSV files. The sign of a score difference is specific to the chosen filters and task.

## Interference-Protected Memory

**Full run.** With `python-flint==0.9.0` installed, run `python check.py`, then `bash run.sh --full`. All 52 integrity checks passed. The checks on the reference and regenerated data passed. All 25 numerical data files matched byte for byte. A clean rebuild also found that the five figure PDFs differed in binary content but matched in text, dimensions and rendering at 72 dpi.

For B8, the lower bounds exceed 0.9997778 for the prescribed readout list and 0.9994781 for the terminal sequence. In a separate early-echo experiment without intermediate queries the exterior guessing probability is below 0.50001835. The reduced calculations use interval enclosures. They do not assemble a full 18,740-qubit wavefunction.

## Erasure Bounds

**Quick run.** Run `bash reproduce.sh --verify`, then `bash reproduce.sh --quick`. The 66 manifest entries passed. The quick procedure used the 20 supplied experiment tables and recomputed four proof and reader tables. The numerical checks passed. The full experiment suite was not regenerated.

## Coherent Extensions

**Full run.** Run `python reproduce.py --out verification_run` with a new output path and a C++17 compiler available. The three groups reproduced 17, 26 and eight CSV files. All 51 files matched byte for byte, covering 36,644 rows excluding headers. One table inventories the reference files. The two graph counts agreed through seven vertices. The finite checks leave the general mathematical arguments for separate review.
