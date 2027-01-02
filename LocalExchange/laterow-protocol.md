# 89M · Does the inverse-time error for an open path hold uniformly over starting sites?

2 January 2027 UTC · [Source c125c438](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c125c438f34998812bacb0166b7755ded5bf05f6) · [Plan](../RESEARCH_PLAN.md)

## Claim under audit

For the adjacency walk on an $n$-site path and a uniformly random observation time between zero and $W$ in inverse-link units, let $P_W$ be its position kernel and $P_\infty$ its long-time mean. Test whether $(W/(n+1))\|P_W(c,\cdot)-P_\infty(c,\cdot)\|_1$ is bounded uniformly in size, starting site and time. Separate the endpoint used by a clock from the most sensitive interior site. If a correction is required, seek an upper bound of matching size for arbitrary waits and specify whether fixed accuracy is affected.

## Prior and search limits

* [Nagaj and Wocjan, arXiv v4 Appendix A Lemma 1, A8–A12](https://arxiv.org/pdf/0802.0886#page=14), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.78.032311), and [Nagaj, arXiv v3, Appendix A.1 Lemma 1](https://arxiv.org/pdf/0908.4219#page=14), [J. Math. Phys.](https://doi.org/10.1063/1.3384661), state the inverse-time estimate for basis starts. The actual application just below Lemma 2 on [p. 13 of the former](https://arxiv.org/pdf/0802.0886#page=13) uses the leftmost site. This audit concerns the uniform interpretation of those public equations. [89L](walksplit.md) already tested A10–A11 and established a different sufficient bound at fixed precision.
* [Godsil, Kirkland, Severini and Smith, p. 3](https://arxiv.org/pdf/1201.4822#page=3), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.109.050502), prove independence of positive frequencies on power-of-two denominators and use late simultaneous phase approximation for state transfer. [Coutinho, Guo and van Bommel, Theorem 1 and following discussion](https://arxiv.org/pdf/1612.05603#page=3), [Quantum Inf. Comput.](https://doi.org/10.26421/QIC19.7-8), treat path transfer. [Viren, Proposition 1.4](https://arxiv.org/pdf/2612.12347#page=3), Dec. 2026 preprint, examines a phase ramp obstruction at denominator nine and different chosen time distributions. These are distinct from the upper endpoint of a fixed uniform averaging interval.
* [Kargin, Theorem 1.2](https://arxiv.org/pdf/1004.0188#page=5), [J. Phys. A](https://doi.org/10.1088/1751-8113/43/33/335302), gives lower bounds for discrete-time walks allowing initial superpositions. Compare [Godsil's limiting matrix, Lemma 4.3](https://arxiv.org/pdf/1103.2578#page=8). The proposed test uses a single initial site, a real bounded observable and the actual continuous-time average.
* Searched for previous corrections, later clock and walk papers, worst-time estimates, transfer on paths, phase recurrences and recent mixing results. See also [the previous log](walksplit-protocol.md). Public manuscripts, abstracts and indexing only. No inference of originality from missing hits.

## Design

Use the center on paths with $m=n+1$ a power of two starting at 8. Try a bounded low spatial cosine to isolate a family of spectral gaps. Test endpoint controls and ordinary observation windows separately. Distinguish a point in the closure of the phase orbit from an attained laboratory time. Compare direct averaged matrices against the reduced observable, with a separate exponential quadrature test to $10^{-9}$ on small paths. Check the size dependence of the scaled witness through at least $m=4096$, the endpoint bound, one non-power control and a deliberately false independent-mirror assignment. Search explicitly for near recurrences on small paths and preserve misses. Include an instrumental precision cost, multiple search disclosure and the distinction between a uniform upper bound, a worst-time sequence and typical data.

## Search log

~~~text
"Fast universal quantum computation" "mixing" "Nagaj" counterexample line Cesaro path uniform O(L/T) lower bound
site:arxiv.org continuous time quantum walks path lower bounds time averaged mixing logarithmic worst recurrence Kronecker total variation distance
site:arxiv.org quantum walk mixing lower bound finite chain logarithm time average line pretty good state transfer uniform convergence Kronecker
site:arxiv.org path quantum walks tight bounds average mixing time inverse eigenvalue gap time average convergence total variation lower bound arbitrary late
site:arxiv.org "path" pretty good state transfer Kronecker powers of two eigenvalues independent cosine path Godsil
site:arxiv.org transition probabilities pretty good state transfer "rationally independent" path Chebyshev multiple phases power two quantum walks
site:arxiv.org uniform Cesaro convergence continuous quantum walks on paths lower bound inverse time tight logarithmic O(L/T)
site:arxiv.org "time-averaged" quantum walks lower bounds convergence rate inverse gaps Kargin path graph total variation
site:arxiv.org "Hamiltonian" Feynman path clock mixing time improvement inverse accuracy log additive Nagaj Wocjan
site:arxiv.org quantum walks average mixing time "on a line" "Lemma" convergence limiting distribution clock Nagaj error
site:arxiv.org "pretty good" approximation phases quantum walks multiple state transfer paths strong cospectrality dense recurrence cyclotomic
site:arxiv.org finite path graphs quantum walk Cesaro time convergence uniform path endpoints average mixing "lower bound" 2026
"Nagaj" "converges" "limiting distribution" "mixing" path continuous time logarithmic dependence quantum walk A8 lemma error
site:arxiv.org "pretty good state transfer" "linearly independent" powers of two path cyclotomic fields eigenvalues quantum states Godsil 2012
site:arxiv.org quantum state transfer paths Godsil number theoretic nature prime power 2 Kronecker rational independence positive eigenvalues
site:arxiv.org path long time quantum walks almost periodic phase alignment mixing matrix time average lower bound logarithmic clock path tight
site:arxiv.org "clock" "line" "Aharonov" "Nagaj" mixing time continuous quantum walk convergence limiting distribution L/T line
site:arxiv.org mixing time path line graph lower bound finite continuous time quantum walks long time bound spectral gap time averaged probability clock position
site:arxiv.org "time averaged" continuous time quantum walk finite graphs Fourier discrepancy convergence path mixing times recurrence spectral gaps lower bounds
site:arxiv.org "time average" quantum walks Cesaro lower bound position probabilities Fourier observable convergence infinite-time average tight line
site:arxiv.org convergence rate time averaged continuous time quantum walks path mixing graph theorem arbitrary basis spectral gap inverse clock log mixing
site:arxiv.org "average mixing matrix" paths approximate universal mixing Kronecker continuous walk graph isometric approximation 2026
site:arxiv.org "time average" "pretty good" quantum walks mixing number theory path maximum probabilities universal mixing phase
site:arxiv.org "cyclic" convergence time averaged discrete circle logarithmic mixing time quantum walks Fourier time path Kargin bound
~~~
