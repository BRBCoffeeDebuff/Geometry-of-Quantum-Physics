# 30R · Does choosing a minimum predict the order of the marks?

28 December 2026 UTC · [Source aa1466e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa1466e92dc3b1204624cb54645f0becfebaa04a) · [Traffic cost](balance-proof.md)

## Prior result and remaining question

The cost in 30Q is absolute energy flow. Now allow the destination string itself to be chosen by minimizing that cost over a whole run. Test whether *any* weighting of the minima can give ordinary independent fair records, and how much randomness a positive budget permits. Count observable strings, without treating two starting fills realizing the same record as two observations. This is a proposed temporal boundary rule for funding. No identification with optical length, phase action or relativistic distance.

* [Wang et al., preprint](https://arxiv.org/abs/2201.12238), §II Definitions 4–5, exactly identify the range of a binary running sum. The same constraint occurs in direct-current balanced recording. [Philips Journal of Research 40 (1985), p. 6](https://pearl-hifi.com/06_Lit_Archive/02_PEARL_Arch/Vol_16/Sec_53/Philips_Jour_Rsch_1978_thru_1998/Philips%20Journal%20of%20Research%20Vol-40-1985-1-6.pdf#page=6), indexed extract, already gives the cosine capacity law. Use the established result and derive the correspondence.
* [Soriaga and Siegel, presentation, slide 9](https://cmrr-star.ucsd.edu/static/pubs/shaping_pr.pdf#page=9) and [Liu et al., manuscript](https://arxiv.org/abs/2205.03731), Theorem 5 and Eq. (30), give the finite graph entropy versus average cost construction using weighted edges and the Perron root. [Gutiérrez and Pérez-Espigares, Phys. Rev. E](https://doi.org/10.1103/PhysRevE.103.022319), [Eq. (3)](https://arxiv.org/abs/2010.11219), use exponential path weights for random walks. Take those tools as prior work. A probability weight on paths is an additional postulate.
* [Zhang and Alanwar, preprint](https://arxiv.org/abs/2609.26126), Theorem 1, considers generation with limited memory and a conservation condition at the endpoint. The present constraint is at every gate. No memory limit on the process selecting labels. Search followed references and later work on balanced codes, costs and weighted walks. Some older scans, journal metadata and newer items were available only in part. No priority claim.

## Fixed design

Use the same one-frequency calibration, fair source, physical half-wave and equal-capacity model as [30Q](balance-protocol.md). First take K = 1 and minimize over all labels and fills. Compare a flat distribution on allowed strings with other choices, independent fair bits and an ordinary fair particle. Then allow a mean cost budget. Bound the Shannon entropy per observed bit without assuming independent records or that the fill is measured. Test causal and whole-history constructions, fixed endpoints, symmetry, zero storage and an uncontrolled external supply.

* Enumerate label strings through length 12. Independently compare constrained walks, distinct strings, and weighted partition sums with dynamic propagation. Compare long-run mean rates with the independent 30Q calculation. Take K = .5, 1, 2 with 1.5 held out. Use weights per half-unit transfer of 0, .1, .25, .5, 1 with .37 held out. Target $10^{-9}$ for probabilities and log rates, $10^{-6}$ for derivative checks. Deterministic tests only.
* One separate idealized test for the **zero** flow one-unit model. Score a nonoverlapping triple if all three recorded A bits agree. Count both original flags even on misses and doubles. Use 600 triples and reject at 75 or more successes. Same .006 conditional A-bit error as 30Q and at most .005 **per gate** error in net physical half income less nominal payment. Require size below .005 and power above .95. Keep the 30Q power calculation separate and account for both tests as one family if used together. All other variants are diagnostic.

## Search ledger


~~~text
m5599  maximum entropy rate bounded running digital sum binary balanced sequences capacity spectral radius cosine cost charge balance constrained coding
m5600  bounded running digital sum binary sequences capacity shannon 2 cos k + 2 stationary distribution methods communication DC free constraint charging
m5601  entropy rate optimal overflow penalty bounded running digital sum reflected random walk stationary constrained binary coding finite-state channel per-symbol cost Gibbs
m5602  capacity cost function noiseless finite state constrained system finite type Shannon stationary input distribution edge cost pressure entropy thermodynamic formalism spectral radius
m5603  maximum entropy sequence finite state machine average cost shaping constrained coding weighted capacity Varn Golin Liu 2026
m5604  entropy production random walk with two reflecting boundaries large deviations boundary visits local time tilted transition matrix constrained entropy typical trajectories
m5605  local field classical detector quantum clicks entropy rate single photon random number generation temporal correlations energy storage dead time finite memory classical threshold limits
m5606  holographic boundary geometric coding constrained energy transport light detector memory entropy bound classical photon detection randomness costs information accumulation
m5607  Gibbs Markov chain singular pinning endpoints reflecting lattice random walk topological pressure entropy rate cost constrained transfer matrix discrete adsorption walk two walls
m5608  binary signals bounded running digital sum soft power constraints entropy rate charge overflow reflected walk digital sum non-return to zero codes 2026
m5609  Shannon noiseless channel capacity maximum entropy Markov chain graph Perron measure Parry constrained systems cost sequences Soriaga Siegel on the design of finite state shaping encoders Liu 2026
m5610  capacity bounded running digital sum binary sequences 2 cos pi DC free coding Chien Freiman Wyner Immink formula capacity bound width sum range limited charge
m5611  capacity binary strings with average cost constraint finite state graph asymptotic enumeration 2025 cost-constrained channels Shannon weighted adjacency matrix spectral radius
m5612  temporal hidden-variable detector whole history minimization single photon sequence maximum entropy trajectories minimum action retrocausal click history 2026
~~~
