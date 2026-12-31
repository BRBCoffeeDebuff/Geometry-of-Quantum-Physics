# 39F · Leave the receiver quantum and vary the source

29 December 2026 UTC · [Source 79749e5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/79749e50248c2237b2c23aa5ac384f54935c04ad) · [Original two arms](bright-check.md)

## Smallest question

Keep the same two calibrated quantum readouts on the same single input mode. Can an arbitrary positive mixture of coherent states yield the contrast attributed to one photon? Check both the threshold chosen in 39E for a different comparison and the existence of a separating threshold. Compare with the shortest conventional classification using a photon-number meter. We do not assume a known mean for the mixture.

## Prior work before derivation

* [Kovtoniuk et al., Phys. Rev. A 109 (2024)](https://doi.org/10.1103/PhysRevA.109.053710), [Eqs. (2), (5)–(6)](https://arxiv.org/pdf/2310.14263#page=3), bound any linear combination of records by its supremum on coherent states. This support-function result covers the proposed comparison. [Kovtoniuk, Bohmann and Semenov](https://doi.org/10.1103/pknl-24xd), [2026 manuscript Eq. (14)](https://arxiv.org/pdf/2601.13869#page=3), specialize to no-click statistics on a single detector. [Innocenti et al., npj Quantum Information 2022](https://doi.org/10.1038/s41534-022-00538-y) treat finite photon probability data.
* [Rivas and Luis, Phys. Rev. A 79 (2009)](https://doi.org/10.1103/PhysRevA.79.042105), [Eq. (3.5)](https://arxiv.org/pdf/0809.3034#page=4), give the direct number-outcome bound. [37N](symbol-protocol.md) already credits it. [Sun et al., Phys. Rev. A 86 (2012)](https://doi.org/10.1103/PhysRevA.86.012107), [Eqs. (4)–(7)](https://arxiv.org/pdf/1204.3381#page=3), average swept two-level emission over number sectors. Our receiver can take more than one step or go backward. We require a finite-duration absorption calculation and an independently switched high-energy monitor. [39B](chirp-protocol.md) and [39E](bright-protocol.md) log nearby searches and earlier references.
* The geometry of the convex hull and number-sector averaging are established. Test the specific monitor cut with a finite receiver and an unbounded source distribution. Find which calibrations are actually needed. Literature index and web search including successors were limited to indexed records and available manuscripts. No priority inference.

## Frozen decisions

1. Use $q=0$, $g=1/128$, $W=1/2$, $F=W\log(2)/\pi$, $T=F/g^2$ and the matched sweep of 39B. The receiver reports $k\ge1/2$. The other arm reports initial number at least three. Use receiver rate minus monitor rate, all launches. Compare an ideal one-photon input, arbitrary coherent mixtures, the 39E classical canonical comparator and the direct frequency of exactly one photon. The benchmark 0.490982 is known from 39B.
2. Try to break the 0.25 cut. Separately test a conservative conditional bound assuming zero vacuum hits in the ideal model, one-photon response in $[0.48,0.50]$ and two-photon response at most 0.85. These are candidate calibration windows. Check their consistency with the finite evolution. Also report what survives with unknown two-photon response. Use the midpoint between the safe upper bound and 0.48, adverse total bias 0.04 per contrast, sum of two one-sided risks at most 0.01. If this fails, keep the failure. Compare direct one-count decisions at the same bias and risk. Only the revised two-arm design is primary. Use independent launches and keep calibration error separate.
3. Use a full signed momentum ladder. Check small-number responses against independent propagation, vary occupation and integration cutoffs and retain failed variants. Seek $10^{-9}$ agreement on refined low-number probabilities. Use an unrestricted high-number tail in the proof. Supplement with a numerical enclosure of the optimized contrast and compare a deliberately truncated estimator, a bright contaminant and the long-sweep two-state prediction. Hold out strengths $1/32$ and $1/64$. Distinguish numerical errors, calibration assumptions and analytical inequalities.

## Search ledger

~~~text
n10037  nonclassical light test arbitrary POVM convex hull coherent states measurement geometry photon number probability extremal classical states tight bounds Semenov Kovtoniuk
n10038  photon number statistics p0 p1 p2 p3 single photon nonclassicality threshold classical photon counting mixtures tight bounds low order probabilities
n10039  one photon nonclassicality test chirped oscillator detector momentum recoil binary records Landau Zener coherent state mixture Jaynes Cummings transition probability photon number
n10040  arbitrary measurement nonclassicality test POVM upper bound coherent states sup measurement classical simulation scenarios tight PRL 2025 2026
n10041  single photon probability 1/e Rivas Luis bound classical states photon statistics measurement nonclassicality joint records 0 1 photons coherent state bound
n10042  chirped light particle recoil single photon transfer momentum efficiency threshold coherent laser Landau-Zener multi-photon interference detector two-level measurement quantum classical witness
n10043  site:arxiv.org 'nonclassicality' probability of one photon classical light arbitrary measurements Poissonian P_1 coherent state convex optima 2026 Kovtoniuk successors photon-number detector threshold
n10044  chirped Landau Zener photon number Jaynes Cummings coherent state detector sweep one channel field state statistics spin field probability photon transition exp n energy response threshold
~~~
