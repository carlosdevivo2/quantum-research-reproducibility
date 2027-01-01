# Quantum records, memory and time

**Carlos Gabriel Rondon De Vivo** · Independent researcher · Glendale, California, USA

[Research website](https://rondondevivo.com/) · [ORCID](https://orcid.org/0009-0001-1841-6990) · [Google Scholar](https://scholar.google.com/citations?user=GoyewpV3eBMC&hl=es) · [INSPIRE](https://inspirehep.net/authors/3214760)

What can a physical record tell us about the past? This repository contains the code, synthetic inputs and numerical results for nine preprints. The related journal article [Page-Curve Cosmology](https://doi.org/10.3390/quantum8030059) gives the cosmological motivation. The calculations here concern specific mathematical models. Their interpretation depends on the state, dynamics and observations available to each reader.

## Start with a four-bit example

Two readers can agree on every bit and still recover an entire four-bit history only one time in sixteen. [Run the example](examples/agreement.py) to enumerate all 4,096 inputs for each choice of how many reference pairs are exchanged. This is the classical illustration of Section 1.1 of *Agreement and Memory in Quantum Histories*. It checks a particular decoding rule.

From the repository root, use Python 3.10 or later. Both commands use only the standard library.

```sh
python3 examples/agreement.py
python3 verify.py
```

The second command checks [the distribution hashes](SHA256SUMS) and all 622 files listed in the nine public manifests. It reads ZIP members in memory without extracting them or executing any research code. Run it on a fresh checkout. For calculations, extract the chosen ZIP into a separate folder and follow its README. The first supplement is an ordinary directory.

## Preprints and computational supplements

Each title opens the author's abstract. The Zenodo record provides the manuscript and the DOI to cite. Verification details include the environment, commands, numerical results and limits of each check.

| Preprint | Record | Code and data | Checks |
| --- | --- | --- | --- |
| [Reading Time from a Quantum Reference](https://rondondevivo.com/publications/reading-time-from-a-quantum-reference) | [Zenodo](https://zenodo.org/records/25174984) | [Directory](reading-time-from-a-quantum-reference/) | [Summaries](VERIFICATION.md#reading-time) |
| [Quantum Records and the Arrow of Time](https://rondondevivo.com/publications/quantum-records-and-the-arrow-of-time) | [Zenodo](https://zenodo.org/records/25468366) | [ZIP](RondonDeVivo_QuantumRecords_Supplement.zip) | [Full run](VERIFICATION.md#quantum-records) |
| [Agreement and Memory in Quantum Histories](https://rondondevivo.com/publications/agreement-and-memory-in-quantum-histories) | [Zenodo](https://zenodo.org/records/25536060) | [ZIP](RondonDeVivo_Agreement_and_Memory_Supplement.zip) | [Selected checks](VERIFICATION.md#agreement-and-memory) |
| [Local Records in a Stationary Quantum System](https://rondondevivo.com/publications/local-records-in-a-stationary-quantum-system) | [Zenodo](https://zenodo.org/records/25536411) | [ZIP](RondonDeVivo_Local_Records_Supplement.zip) | [Full run](VERIFICATION.md#local-records) |
| [Temporal Orientation without a Mean Current](https://rondondevivo.com/publications/temporal-orientation-without-a-mean-current) | [Zenodo](https://zenodo.org/records/25549594) | [ZIP](RondonDeVivo_Temporal_Orientation_Supplement.zip) | [Full run](VERIFICATION.md#temporal-orientation) |
| [Interference-Protected Memory in Autonomous Two-Body Quantum Systems](https://rondondevivo.com/publications/interference-protected-memory) | [Zenodo](https://zenodo.org/records/25553968) | [ZIP](RondonDeVivo_Interference_Supplement.zip) | [Full run](VERIFICATION.md#interference-protected-memory) |
| [Erasure Bounds and the Temporal Orientation of Verifiable Records](https://rondondevivo.com/publications/erasure-bounds-and-verifiable-records) | [Zenodo](https://zenodo.org/records/25619702) | [ZIP](RondonDeVivo_Verifiable_Records_Supplement.zip) | [Quick run](VERIFICATION.md#erasure-bounds) |
| [Coherent Extensions of Even Qubit Algebras and Reconstruction on Physical Overlaps](https://rondondevivo.com/publications/coherent-extensions-and-physical-overlaps) | [Zenodo](https://zenodo.org/records/25684757) | [ZIP](Coherent_Extensions_Source.zip) | [Full run](VERIFICATION.md#coherent-extensions) |
| [Pairwise Certification of Coherent Terminal Relations in a Static Quantum Exchange Network](https://rondondevivo.com/publications/pairwise-certification-of-coherent-terminal-relations) | [Zenodo](https://zenodo.org/records/25872659) | [ZIP](RondonDeVivo_Pairwise_Certification_Supplement.zip) | [Full run](VERIFICATION.md#pairwise-certification) |

## Reproducibility and citation

On 1 January 2027 the *Pairwise Certification* run reproduced six five-site tables, checked 34 seven-site intervals with each of two methods and regenerated both figures. The two interval checks share the same candidate matrices.

On 28 December 2026, five complete computational runs reproduced all **177 CSV and JSON files** included in their numerical comparisons byte for byte. Three other packages underwent narrower checks. [Read the verification record](VERIFICATION.md) before interpreting these results. Repeating the supplied programs tests computational consistency. Independent implementations, mathematical review and experimental tests address separate questions.

The ZIPs for *Local Records* and *Temporal Orientation* are computational editions with their own manifests. They include calculation code and reference data. The *Pairwise Certification* archive contains the scripts, integer certificates, search seeds and reference results for the five- and seven-site paper.

Please cite the corresponding preprint using its existing record. To identify the exact software revision, include the Git commit along with the archive hash from [SHA256SUMS](SHA256SUMS). [CITATION.cff](CITATION.cff) describes the collection.

## Research animations

[Quantum Information and Time](https://www.youtube.com/playlist?list=PLPOJFY5pTggs) collects ten short animations with English captions. The [illustrated index](https://rondondevivo.com/#animations) pairs each video with its paper and a written explanation.

- [More Access, Less Entropy?](https://www.youtube.com/watch?v=uR1oD461iTk) shows how the order of access changes the entropy curve for three Bell pairs. This six-qubit example was created for the video, drawing on Appendix A.1 of [*Page-Curve Cosmology*](https://doi.org/10.3390/quantum8030059).
- [Same Entropy, Different Memories?](https://www.youtube.com/watch?v=k3Wg5ytNUKg) follows two four-cell histories with identical entanglement spectra and different record counts. See Theorem 1 of [*Quantum Records and the Arrow of Time*](https://zenodo.org/records/25468366) and the [computational checks](VERIFICATION.md#quantum-records).
- [Can you tell which moment?](https://www.youtube.com/watch?v=kbOhuS26vxw) compares ordering a set of states with locating a single specimen along a known path. See [*Reading Time from a Quantum Reference*](https://zenodo.org/records/25174984) and the [supporting files](reading-time-from-a-quantum-reference).
- [They agree. Are they right?](https://www.youtube.com/watch?v=3KqRqSM9bpE) shows how swapping reference bits can preserve agreement while reducing the probability of recovering the full history. See [*Agreement and Memory in Quantum Histories*](https://zenodo.org/records/25536060) and the [supporting files](RondonDeVivo_Agreement_and_Memory_Supplement.zip).
- [Is the past easier to read?](https://www.youtube.com/watch?v=OcLt5Hu3ygo) compares bounds on the recovery of an earlier and a later sign at a three-arm junction. See [*Local Records in a Stationary Quantum System*](https://zenodo.org/records/25536411) and the [supporting files](RondonDeVivo_Local_Records_Supplement.zip).
- [Same ring, opposite bets](https://www.youtube.com/watch?v=37Ub_mVxcHo) follows two readers whose bits favor opposite temporal directions on the same ring. See [*Temporal Orientation without a Mean Current*](https://zenodo.org/records/25549594) and the [supporting files](RondonDeVivo_Temporal_Orientation_Supplement.zip).
- [Where did the bit go?](https://www.youtube.com/watch?v=Fq3IGkUoW04) illustrates the protected interval and the later return of information in a separate, unobserved run. See [*Interference-Protected Memory*](https://zenodo.org/records/25553968) and the [supporting files](RondonDeVivo_Interference_Supplement.zip).
- [Still running, still remembering?](https://www.youtube.com/watch?v=BF3jebACcwg) plots the outcomes for two groups of 512 simulated reader pairs, counting survival and successful verification separately. See [*Erasure Bounds and Verifiable Records*](https://zenodo.org/records/25619702) and the [supporting files](RondonDeVivo_Verifiable_Records_Supplement.zip).
- [Same score, same guarantee?](https://www.youtube.com/watch?v=h_F8szbfNtg) compares process fidelity and worst-case fidelity for two encodings on a shared region. See [*Coherent Extensions and Physical Overlaps*](https://zenodo.org/records/25684757) and the [supporting files](Coherent_Extensions_Source.zip).
- [Can pairs tell us enough?](https://www.youtube.com/watch?v=wdUYdq_Z9tE) shows what 20 arrangements can reproduce and where the ground-state constraint enters the certification result. See [*Pairwise Certification of Coherent Terminal Relations*](https://zenodo.org/records/25872659) and the [supporting files](RondonDeVivo_Pairwise_Certification_Supplement.zip).
