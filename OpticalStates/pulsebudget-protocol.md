# 45T · Does an average action calibration suffice?

30 December 2026 UTC · [Source 1ae0b6c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ae0b6c3e64a00e476d20be1cc3f35a92fca1319) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Retain [independently randomized phases](separate.md) and settings chosen independently after preparation. Allow arbitrary classical variation of intensity, with a preparation label known even to both counters. Assume the input conditional on that label is coherent in a common waveform with nonnegative normalized action $\mu$ and only $\mathbb E\mu\le m$. For each label allow every conditional response in [45S](separate-proof.md). Seek a bound on mean full rate $r$ versus balanced doubles $C$. Try to beat the fixed-pulse answer and determine whether a first-moment budget still gives a test. No monitor of individual launch strengths is assumed in the mathematical bound.

* [Van Himbeeck et al., Quantum, Eqs. (3)–(4)](https://doi.org/10.22331/q-2017-11-18-33) already distinguish a mean bound from one for each hidden value. [Later work on energy constrained measurements](https://arxiv.org/abs/1905.09117) and the [preprint on entanglement with energy constraints, p. 3](https://arxiv.org/pdf/2510.27559#page=3) concern preparation and measurement scenarios. Our two sites have a specified conditional number distribution at each setting and may already share a source label. This is a stronger preparation assumption than a mean bound alone on quantum states.
* [Lachman and Filip, New J. Phys., Eq. (2)](https://doi.org/10.1088/1367-2630/ab34b0) optimize a linear success and error combination over mixtures of coherent states. Their optical splitting and detection scheme, no extra mean constraint and specific events differ. The peak of a linear functional over unconstrained mixtures is standard. [Pinelis, Math. Methods Oper. Res., Corollary 4 in the preprint](https://arxiv.org/pdf/1204.0249) ([DOI](https://doi.org/10.1007/s00186-015-0530-0)) treats support of extremal moment measures under precise hypotheses. Using affine upper bounds and exhibiting a matching mixture is classical optimization.
* See [45S](separate-protocol.md) for prior threshold, coupling, Poisson and phase results. Search included subsequent single-photon tests, energy-limited communication, Poisson channels, optical fluctuations and moment problems. Access through abstracts and preprints for some sources. No claim of priority.

## Frozen comparison

1. Start with $m=3.8$ and the score $r-C$, then the lower envelope at $r=.8$. Test a rare-bright mixture, including a vacuum component. Compare with [the fixed intensity result](separate-data.csv) at the same mean. Study $m=1,3,10$ and the effect of no mean bound. Keep dark rates as reported observables. No conclusion about the sharp bound with specified dark rates unless proved separately.
2. Compare a direct finite mixture linear program, threshold calculations with full Poisson tails, a continuum proof or certified bound and a deliberate wrong extrapolation. Separate detector decisions from inference about the unknown intensity distribution. Refine the intensity grid. Seek $10^{-7}$ numerical agreement at resolved optima. Include an independent energy or score check beyond the design point.
3. Use a single prospective decision with $m\le3.81$ and the [45S reference records and .002 bias](separate-check.md). State which calibration can actually defend a mean bound in the presence of a hidden tail. Check finite phase alphabets specifically in this larger null. Target both one-sided risks below .01 conditional on any necessary physical calibration.

## Queries

~~~text
1 site:arxiv.org nonclassicality coherent state mixtures fluctuating intensity mean energy constraint antibunching detector independent classical photon counting untrusted detectors
2 site:arxiv.org energy constrained semi device independent mean energy bound hidden variable classical pulse label mixture optical photon energy vacuum shared randomness Poisson communication
3 site:arxiv.org classical energy constraint hidden variable device independent optical source semi device mean peak constraints devices communication shared randomness van himbeeck
4 site:arxiv.org coherent state mixtures mean photon number intensity fluctuating HBT quantum classical correlation detection nonlinear response shared randomness click covariance
5 site:arxiv.org extremal measures moment sets first moment bound sharp probabilities convex hull concave envelope two points theorem Bertsimas Popescu Winkler
6 site:arxiv.org mean energy coherent light distributed detection average power randomization threshold strategies Poisson observations likelihood ratio concave envelope on off
7 site:arxiv.org quantum input semi device independent detectors arbitrary correlations classical light average signal constraint outcomes pulse fluctuations coherent variation nonlinear measurement 2025 2026
8 site:arxiv.org discrete phase randomization mean photon number constraint trace distance error averaged Poisson tail worst case mean photon number Markov
9 site:arxiv.org extreme points moment sets Pinelis corollary finite atomic measures optimizing generalized moments constraints
10 site:arxiv.org Shapiro Jensen generalized moment problem dual bound concave majorant expectation one constraint distributionally robust finite mixture duality
11 site:arxiv.org nonclassicality criteria fluctuating coherent input beams photodetection balanced intensity correlations positive P function threshold unknown correlated efficiencies
12 site:arxiv.org semi device independent randomness energy assumptions peak average measurements side information entanglement energy optical photon number prepare measure 2025 2026
13 site:arxiv.org optimal binary optical receivers coherent states energy constraint Poisson channel peak average energy threshold photon random pulses stochastic signaling
14 site:arxiv.org Poisson approximation coherent state mixtures count variance bounds threshold concentration Glauber Sudarshan P positivity detector noise lower bound
15 "On the extreme points of moments sets" DOI Pinelis 2016
16 "Correlations and randomness generation based on energy constraints" DOI publication 2019 2021
17 site:arxiv.org nonclassical verification detector independent minimum coincidence average energy mixture Poisson HBT classical bounds Lachman Filip 2026
~~~
