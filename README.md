# Quantum foundations — reproducibility materials

**Carlos Gabriel Rondon De Vivo** · Independent researcher · Glendale, California, USA

[Personal website](https://rondondevivo.com/) · [ORCID](https://orcid.org/0009-0001-1841-6990) · [Google Scholar](https://scholar.google.com/citations?user=GoyewpV3eBMC&hl=es)

This repository contains numerical code, synthetic inputs, reference outputs, and verification instructions accompanying selected research preprints. These are theoretical calculations and simulations, not experimental measurements.

## Reading Time from a Quantum Reference (13 December 2026)

*Exact measurement trade-offs and the limits of geometric ordering.*

- [Author's publication page](https://rondondevivo.com/publications/reading-time-from-a-quantum-reference.html)
- [Archived preprint record on Zenodo](https://zenodo.org/records/25174984)
- [Computational supplement and instructions](reading-time-from-a-quantum-reference/README.md)

Quick verification (Python 3, standard library only):

```sh
cd reading-time-from-a-quantum-reference
python verify.py
```

The original supplementary files are unchanged; the supplied verifier checked all 30 listed SHA-256 digests and passed the archived summary checks on 27 December 2026. This is a check against the distributed outputs, not a new independent full simulation or a proof of the theoretical claims. For regenerating the numerical results, follow the package's instructions and pinned dependencies.



## Additional original supplementary archives

Download the ZIP and extract it to an isolated working directory. Each archive includes its own instructions, source code, reference outputs and checksum manifest. The original archives are preserved, including their original file names and internal structure.

| Preprint | Archive | Canonical record | Verification results (27 December 2026 unless otherwise noted) |
| --- | --- | --- | --- |
| Quantum Records and the Arrow of Time | [ZIP](RondonDeVivo_QuantumRecords_Supplement.zip) | [Zenodo](https://zenodo.org/records/25468366) · [Publication page](https://rondondevivo.com/publications/quantum-records-and-the-arrow-of-time.html) | SHA-256 checks passed; original check.py passed, including comparison of 15,000 archived values. |
| Agreement and Memory in Quantum Histories | [ZIP](RondonDeVivo_Agreement_and_Memory_Supplement.zip) | [Zenodo](https://zenodo.org/records/25536060) · [Publication page](https://rondondevivo.com/publications/agreement-and-memory-in-quantum-histories.html) | SHA-256 checks passed; selected original validation scripts passed. |
| Interference-Protected Memory in Autonomous Two-Body Quantum Systems | [ZIP](RondonDeVivo_Interference_Supplement.zip) | [Zenodo](https://zenodo.org/records/25553968) · [Publication page](https://rondondevivo.com/publications/interference-protected-memory.html) | **28 December 2026.** All 52 SHA-256 checks passed. A clean build from source (`bash run.sh --full`) with CPython 3.12.16 and the pinned dependencies, including `python-flint==0.9.0`, reproduced all 25 numerical data files byte for byte. `python check.py` passed on both archived and regenerated data. The five regenerated PDFs differed in binary content but matched in text, page dimensions and rendering at 72 dpi. |
| Erasure Bounds and the Temporal Orientation of Verifiable Records | [ZIP](RondonDeVivo_Verifiable_Records_Supplement.zip) | [Zenodo](https://zenodo.org/records/25619702) · [Publication page](https://rondondevivo.com/publications/erasure-bounds-and-verifiable-records.html) | `bash reproduce.sh --verify` verified all 66 entries in the archive manifest. Optional exploratory scripts are not part of the proof pipeline. |
| Coherent Extensions of Even Qubit Algebras and Reconstruction on Physical Overlaps | [ZIP](Coherent_Extensions_Source.zip) | [Zenodo](https://zenodo.org/records/25684757) · [Publication page](https://rondondevivo.com/publications/coherent-extensions-and-physical-overlaps.html) | `python3 reproduce.py --verify-only` verified all supplied checksums; full regeneration not rerun. |

### Download integrity (SHA-256 of the original ZIPs)

```text
a74fe48dcdd9718b27bf4568739d01aca9e57087ca7c077d5f8930712410b9d2  RondonDeVivo_Agreement_and_Memory_Supplement.zip
28da9b3ba0209cc942f901d9c2c65a44f964c570eaf4cd36e221e7eea3624757  RondonDeVivo_QuantumRecords_Supplement.zip
ecbf14ab96adf84ece3c00bfd25731dceae784ae02078e5e45bc19b80532440c  RondonDeVivo_Interference_Supplement.zip
cddec530f0e328d23db5e62267513c26412e1a1c84a6d0090d130ea17f2388eb  RondonDeVivo_Verifiable_Records_Supplement.zip
8684c06aa4ffe3afb31a52ce31294e444d6b44a05959516006dd9ad5121a9d91  Coherent_Extensions_Source.zip
```

## Citation and scope

Please cite the corresponding Zenodo record when using or discussing the results. This repository supplements those records; it does not assign new DOIs or present theoretical simulations as measured physical data. The reported checks are integrity and selected computational checks, not independent replication, peer review, or certification of the theoretical claims. Follow the original package instructions for full regeneration.
