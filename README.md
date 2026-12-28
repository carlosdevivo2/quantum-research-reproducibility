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

Please cite the corresponding preprint when discussing or using the research results. Additional verified supplements will be added separately.
