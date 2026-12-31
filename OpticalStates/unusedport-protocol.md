# 59G · Can a path report make the unused output informative?

31 December 2026 UTC · [Source cc7a1b8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cc7a1b8ca48d3fbdbea07defda25cf5b97425ded) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the two instruments of [59D](shortlist.md), which give identical unconditioned light. Three equal paths, pair interference reduced by half, calibrated likelihood of each report separately on each input. Can a splitter followed by recombination tell a meter that sometimes reveals the whole path from one that always rules one out? Try retaining each report, setting aside one reference arm with probability given by its conditional share, undoing the equal split on the other arms, and counting light exiting orthogonally to the restored arm. Sum over the reference choices, keep every trial. Ask if that score bounds the saving in [recording cost](jumpcost-proof.md) over whole revelation at the same coherence. Include arbitrary path counts and unequal positive report likelihoods.

## Closest work

- [Englert et al., Int. J. Quantum Inf. 6 (2008), §2.3.2, Eq. 21](https://arxiv.org/pdf/0710.0179#page=8) use normalized diagonal purity to quantify path knowledge. [Bagan et al., PRL 116 (2016), Eqs. 5–8](https://doi.org/10.1103/PhysRevLett.116.160406) express reduced coherence in terms of path marker overlaps and consider discrimination. [Paul & Qureshi, PRA 95 (2017), Eq. 10](https://doi.org/10.1103/PhysRevA.95.042110) measure coherence by a multislit intensity comparison.
- [Melo, Jiménez & Neves, NJP 28 (2026), Eqs. 25–27](https://arxiv.org/pdf/2601.13083#page=5), [DOI](https://doi.org/10.1088/1367-2630/aeac7b), characterize information from a detector report by mutual information. [Acalapati, preprint, Eqs. 1–3](https://arxiv.org/pdf/2607.18732#page=2) uses a distance to a dephased reference. The comparison here uses quadratic movement and a conditional measurement on the remaining arms.
- [34Y](../RayGeometry/jumps-proof.md) already identifies the internal direction lost when summing path shares, assuming exact grouping. [59F](overlapcost-proof.md) rules out a universal preference for a single answer under worst-case cost. We ask for a bound without imposing equal grouped laws. The search includes later duality papers and selected earlier references in their bibliographies. Open texts and indexed metadata only. No priority claim.

## Comparison before computation

Use ordinary diagonal nonnegative report operators, equal input amplitudes and a lossless linear recombiner. A classical ensemble of waves with the same report law predicts the same intensities. Separate fixed optics from optics selected using reports. Compare direct orthogonal transformations with a second geometric calculation. For three paths at half coherence preselect the unused-port frequency after the recorded choice as the confirmatory observable. Test the extremes, two paths, hidden phases, intermediate likelihoods and held-out four and eight paths. Require $10^{-9}$ for deterministic identities and check the full allowed mixture of the two instruments. Count calibration and missing data in any proposed rejection region. No physical click is inferred from a fractional deposit.

## Queries

~~~text
1 site:arxiv.org quantum interferometer multipath duality distinguishability conditional visibility path meter variance wave particle three path recombiner dark port conditional record
2 site:arxiv.org which way information multipath interferometry l1 coherence linear entropy predictability triality density matrix pure quantitative Bohr Durr Englert Bera
3 site:arxiv.org quantum eraser path information detector record postselection conditional visibility purity distinguishability feedback dark port two paths
4 site:arxiv.org posterior variance after quantum measurement interferometer which way detection weighting dark port predictability conditioned path elimination list dephasing tradeoff
5 site:arxiv.org 2025 2026 quantum path information exclusion multipath interference detectors coherence measure tripartite triality linear entropy conditional multipath predictability
6 site:arxiv.org quantum measurement disturbance tradeoff path entropy eigenstate record unambiguous subset measurement nonselective channel monitored dephasing variance conditional interferometric visibility
7 site:arxiv.org quantum coherence path information three slits closing one slit joint measurement path detector conditional mutlipath distinguishability reconstructed contrast multibeam
~~~
