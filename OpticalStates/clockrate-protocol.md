# 51O · What is the error exponent when the clock face is revealed late?

30 December 2026 UTC · [Source d961e35](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d961e35888f673840f0751bb2ebfc8630f1b0018) · [Plan](../RESEARCH_PLAN.md)

## Question

Uniform true phase on the full circle. A fixed classical record is made before disclosure of the phase modulo $2\pi/m$ for fixed integer $m\ge2$. The reader must name the true one of the $m$ equally spaced candidates. Include every launch. For the nonnegative orders and free reference of [51N](edgeclock.md), ask for the best leading constant multiplying $\log(1/e)$ in the required mean order as the mean error $e$ tends to zero. Compare the same clock with the list supplied before the readout, plus a generator of both signs for two candidates. The binary late task is the primary one. No inference from two to more without a proof.

## Prior comparisons

* [Nair et al., Thm 2(b)](https://arxiv.org/pdf/1206.0673#page=5), [PRA](https://doi.org/10.1103/PhysRevA.86.022306), already achieve zero error for the **known** $m$-ary phase alphabet with mean $(m-1)/2$. The basis can follow the offset. That solution is a control.
* [Imai and Hayashi, p. 6, displayed limit above Fig. 4 discussion](https://arxiv.org/pdf/0810.5602#page=6), [NJP](https://doi.org/10.1088/1367-2630/11/4/043034), obtain the prolate limiting tail exponent 2 for a rescaled interval with compact Fourier support. [Hayashi, §I](https://doi.org/10.2201/NiiPi.2011.8.9) considers a maximum and a second moment. [Optimal coherent phase estimation, Thm 1 and following bounds](https://arxiv.org/pdf/2403.18927#page=10), [published](https://doi.org/10.1103/l5y6-6zxv), and [recent compilation work](https://arxiv.org/abs/2611.15076) use a finite register. Here the interval is fixed, the tail in harmonic order can be infinite and only the first moment on one side is charged.
* [51N](edgeclock-protocol.md) supplies the Carleson formula and the comparison to covariant phase estimation. [51C–E](halfwave.md) give finite perfect records for two-sided controls. A continuous choice of a finite alphabet, with an arbitrary record and decisions, needs a converse applicable to every instrument. Search was limited to indexed papers and accessible texts.

## Predetermined tests

Seek a converse by discarding all boundary pairs on the same side of the decision, and an achieving sequence by regularizing a compactly supported brightness then choosing its outer wave. Try $m=2,3,5$, reserve $m=7$ and asymmetric decision masks for checks. Compare direct real boundary integrals to reconstructed coefficients at moderate errors ($10^{-5}$ absolute energy tolerance on refinement), then separate limiting slopes from finite-energy estimates. Use disjoint decisions in a known alphabet as the deliberately unfair control. No numerical fit to claim the exponent.

## Queries

~~~text
1 error exponent quantum phase estimation confidence probability interval band limited covariant phase estimation optimal energy mean photon number exponential error
2 site:arxiv.org exact error exponent tail canonical phase estimation mean photon number infinite support confidence angle constant leakage Hayashi prolate function sine
3 site:arxiv.org error exponent classical postmeasurement information phase quantum discrimination antipodal phase covariant measurement clock energy half circle exponential
4 site:arxiv.org minimum mean number fixed concentration phase confidence interval probability angular energy prolate exponential optimal quantum metrology
5 site:arxiv.org Dirichlet space outer function concentration boundary arc harmonic measure exponential small uncertainty Hardy function Carlson norm
6 site:arxiv.org semicircle tail positive spectrum Hardy relative exponential decay quantum estimation phase confidence energy 2026 optimal error exponent
7 site:arxiv.org Hayashi Imai confidence phase interval optimal phase estimation asymptotic exponential decay outside interval mean energy bandwidth number tagged ancilla
8 site:arxiv.org quantum phase estimation optimal high confidence interval bound Bessen exponential tail fixed epsilon Rall 2026 query complexity
9 site:arxiv.org Fourier estimation phase error exponent tail prolate phase measurement threshold lower bound maximum phase error delta query complexity fixed probability logarithm
10 site:arxiv.org optimal lower bound phase estimation energy average case tradeoff tail probability exponential concentration quantum channel fixed accuracy confidence
11 site:arxiv.org fractional logarithmic Sobolev small sets restricted functional inequalities Fisher information concentration angular circle probability densities entropy Dirichlet boundary minimal Dirichlet energy
12 "phase estimation" "confidence" exponential "mean photon number" phase estimation width optimal confidence interval prolate spheroidal phase estimation Hayashi Tsuda 2026
13 site:arxiv.org m-ary phase shift keying symmetric states phase discrimination mean energy no phase reference postmeasurement information optimal phase estimation M-ary PSK error exponent bandwidth
14 site:arxiv.org high confidence phase estimation optimal worst-case success probability tail O(log) prolate discrete 2025 2026 query complexity exact coefficient tapered
15 site:arxiv.org optimal clock single shot success time slot average energy interval probability general clock time estimation confidence discrete covariant time operator quantum metrology exponential tails
16 site:arxiv.org optimal probe phase probability window estimation Holevo error margin "phase estimation" tail bound mean photon number budget constant interval quantum 2026
~~~
