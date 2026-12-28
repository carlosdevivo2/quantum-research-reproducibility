# Reading time from a quantum reference

**Computational supplement to the preprint by Carlos Gabriel Rondon De Vivo**  
Exact measurement trade-offs and the limits of geometric ordering  
13 December 2026

All states are synthetic. The simulations compute Born probabilities, with no measurement shot noise. The timing grids, Hamiltonians, and preparation rules are inputs. None of the scripts uses a cosmological data set, makes a network request, or requires access to the original research notes.

## Quick check

Extract the archive, open the directory containing this file and run the following command with Python 3.

```sh
python verify.py
```

The verifier uses only the standard library. It checks the SHA-256 manifest and recomputes summaries from the distributed tables. It verifies the archived index bounds, several control comparisons, the conjugation check, directional validation, monotonicity, dimensions, calibrated scores, and direct trace-norm residuals. This checks consistency and file integrity. The mathematical arguments are in the paper.

## Full reproduction

Keep an untouched copy for comparison. In a second copy run the following from this directory on Linux. The reference environment used Python 3.12.16 and the package versions in requirements.txt. Installation requires access to the packages.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python schedule.py
python temporal.py
python symmetry.py
python direction.py
python rebuild.py 4
python channels.py
python region.py
python figures.py
python verify.py --results-only
```

The one optional step is rebuilding the Bures tree. It is the most expensive part and uses a multiprocessing fork context. On systems without fork, omit the rebuild command and use the supplied results/tree.csv. The positive integer argument sets the worker count. A smaller count reduces simultaneous memory use. model.py limits common BLAS thread pools before NumPy is imported. Leave Python assertions enabled. To force an entirely fresh run, remove the results and figures directories from the working copy before running all commands, including the tree rebuild.

All outputs are written next to these scripts. Only the two inputs in inputs/ are needed for a complete run. A second execution in a separate directory in the reference environment produced identical CSV files, including tree construction with a different worker count. Other BLAS and LAPACK versions may change small singular values, tied edges, or partitions near a cut. Byte differences are possible even when conclusions agree. The numerical checks in verify.py use the reference values and explicit tolerances. If a check fails, compare the sampling schedule, cuts and ranks before inferring a change of physical significance.

## Data and code map

| File | Content and role |
| --- | --- |
| inputs/sampling.csv | Archived, zero-based row index, model and seed, dimensionless time, within-path index. |
| inputs/legacy.npz | Historical component labels and cut values for the sensitivity comparison. Arrays are named labels and epsilon. Their role is confined to the archived comparison. |
| model.py, schedule.py | Generate the five eight-qubit families, trace out the final four qubits, and independently check the archived window selection. |
| temporal.py | Within-path geometry, discrimination bounds, stationary conditioning and controls. |
| symmetry.py | Evolve each conjugated history, construct real bases, and test the exact displacement and purity identity. |
| direction.py | Encode the initial derivative before reading a time. The exploratory and validation samples use disjoint seeds. |
| rebuild.py, channels.py | Construct the Bures tree, cut the nested partitions, and evaluate both output channels. |
| region.py, figures.py | Check the analytic formulas, apply the channel fractions to fresh paths, and render the three vector figures. |

## Results and conventions

| Output in results/ | Interpretation |
| --- | --- |
| archive.csv | One row per archived history. The 10-position partial path contributes only to geometry and ordering. The other 333 rows supply the calibrated bounds in Table 2. |
| controls.csv | Five paired conditions for each of the 200 unfiltered draws. Dense paths are used only for ordering and neighboring-pair comparisons. |
| overlap.csv, bootstrap.csv | Initial-reference overlaps and stratified bootstrap means, percentile limits and extrema for Figure 2 and the control analysis. |
| symmetry.csv | Reflected pairs, maximum matrix-entry residuals, and the signed difference between the initial-reference and purity scores in Section 10. |
| direction.csv | One centered window and four reflected pairs per seed. Select sample=validation for Table 3. The time column is empty for a window. |
| direction_intervals.csv | Centered validation means and 95 percent stratified bootstrap intervals for the directional reading and paired improvement over the initial projector. |
| tree.csv | Reconstructed tree of 9,999 edges sorted by Bures distance. Vertices reference the archived row index. |
| legacy.csv, rebuilt.csv | The 19 matched cuts, effect ranks, entropy values in nats, retention fractions and calibrated means. Table 4 compares component counts. |
| calibrated.csv | Calibrated means before aggregation, one row per cut and complete path. Path numbering follows complete paths in first-appearance order. |
| checks.csv | Absolute errors between the spectral formulas and explicit full-pair trace norms for 25 random measurements. |
| transfer.csv | Predictions for the fresh forward ensemble, by measurement level. Figure 3 uses these and the calibrated means. |

All scores are fractions. Multiply by 100 for percentages. A blank cell indicates that a quantity was not evaluated in that condition. In the CSV headers, M in oracle_M and error_M denotes the classical measurement output C of the paper. K denotes the outcome plus surviving quantum block. RC and RK are fractions of discrimination contrast retained. The extra ceiling column stores a loose analytic check used internally. The plotted attainable set uses Theorem 2. The field single_fine counts blocks containing exactly one finest component. The field gcd is the greatest common divisor of block dimensions in the common dilation.

In temporal.py, swap uses a symmetric outcome to select the first class. No sign is learned. oracle is the optimal binary score given the path. pgm is an attained exact-position score. upper is the minimum of the checked dual, path and dimension bounds. success is the acceptance of the specified clock POVM. tau is an absolute ordering statistic, unrelated to the density matrix denoted by the Greek letter tau in the paper.

In direction.csv, negative and positive refer to the extremal eigendirections of the initial derivative. Both use the same symmetric-outcome decision. best_symmetric uses the full pair or window difference when constructing the reference and therefore has additional information. The table in the paper uses the symmetric decision throughout. best_antisymmetric is the corresponding optimized reverse rule. The two input states are prepared independently conditional on the history. The directional preparation needs the signed generator. The stored system alone supplies no external time calibration.

The three PDFs in figures/ can replace the identically named files in the separate LaTeX source package. The manuscript contains the proofs, all physical assumptions, the role of AI assistance, and the interpretation of these numerical checks.
