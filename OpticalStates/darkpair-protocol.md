# 45O · Can analytic responses bury double clicks in ordinary detector loss?

30 December 2026 UTC · [Source bdcfced](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bdcfced3311a350b2c96fcd9303acd15478884b2) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Allow missed launches and compare **only** coincidence with two single-port calibrations at opposite phase settings. Take a fixed splitter fraction $x=(1+\cos\psi)/2$ and pre-existing records independent of the setting. Given the records, the two local binary responses are independent. Ask what follows if each conditional click probability is real analytic, then a nonnegative trigonometric polynomial of degree at most $n$. Avoid derivatives of the observed mean. Try to defeat the claim with smooth nonanalytic monotone responses that reproduce every attenuated one-photon probability. Test whether switching from analytic to smooth changes the answer even for a finite set of common instructions.

## Literature before the calculation

* [45K](quietshare-protocol.md) and [45N](softturn-protocol.md) cover optical anticorrelation and local response costs. [Bohmann et al., Eq. (4) and Appendix](https://doi.org/10.1103/PhysRevResearch.1.033178) use monotone response to a common random intensity. Here the hidden causes can anticorrelate the two sensitivities. [Grangier et al., Eq. (7), Fig. 2](https://doi.org/10.1209/0295-5075/1/4/004) and [later benchmarks](https://doi.org/10.22331/q-2022-12-13-875) already test single-photon anticorrelation.
* Use the analytic identity theorem, Fejér–Riesz factorization and [Boyd's norm inequality as reproduced by Pritsker and Ruscheweyh, Eqs. (1.8)–(1.9)](https://arxiv.org/pdf/1307.5455#page=2), [published article](https://journals.msp.org/mscand/article/view/606). Also [generalized signal processing, Theorem 3](https://arxiv.org/pdf/2308.01501#page=4) and [photonic circuits, Fig. 2](https://doi.org/10.1140/epjqt/s40507-022-00135-0). The optical challenge is to place a bound on conditional probabilities. [44T](passdial-proof.md) and [45M](reversals-check.md) explain why bounding an average fringe or the number of paths alone is insufficient.
* The construction of dependent uniforms by mixing conditionally independent distributions from partitions of unity is prior. See [Pfeifer et al., Part III, §2 Theorem 1](https://uol.de/f/5/inst/mathe/Preprints/2019-01.pdf#page=3) on the continuous version and references to Parts I–II. Test the support required here. Literature searched by product norms, receiver assumptions, smooth probability couplings and later work. Some results only available from abstracts and excerpts. No priority claim.

## Frozen experiment and mathematical tests

1. Determine the sharp efficiency threshold for exact exclusion on an interval and for equally spaced phases at fixed conditional degree. Seek a robust coincidence floor for $n=1$ and any useful quantitative extension. Compare with arbitrary analytic degree, smooth and piecewise smooth alternatives. Require local independence after the paired instructions, allow independent residual noise. Check constant, zero, aligned and mismatched cases.
2. Test positive polynomials by independent wave propagation, quadrature and numerical minimization. Try too few phases and high harmonics. Check a smooth construction at efficiencies .6, .8, .9 and .99 by numerical integration to $10^{-8}$ on resolved grids. Assess how many instructions and how sharp a response are required. Distinguish exact exclusion from small leakage.
3. Primary analogue is the degree-one test with independently measured endpoint rates and the smallest practical phase average. Use $0.8$ efficiency, independent dark probability .0002 and one incident photon with up to 1% replacement by pairs. Include all outcomes. Aggregate probability error .002, one-sided error and miss below .01. Separate a test against the known analytic budget from any comparison with conventional quantum mechanics.

## Queries

~~~text
1 site:arxiv.org inequality products polynomials norm factors unit circle lower bound Mahler measures coefficient convolution Pritsker Boyd sharp L2 polynomials
2 site:arxiv.org multislit coincidence double suppression polynomial detector hidden variable finite Fourier spectrum beam splitter analyticity classical optics nonclassicality two detectors loss loophole
3 site:arxiv.org anticoincidence classical detector response analytic perfect anticorrelation detection efficiency no click Bell optical single photon threshold detectors local probability functions anticorrelated detector
4 site:arxiv.org photonic linear optical phase shift data reuploading Fourier nonnegative trigonometric polynomial phase estimation query complexity arbitrary threshold interferometer synthesis Fejer Riesz quantum signal processing
5 site:arxiv.org lower bound integral product two nonnegative trigonometric polynomials opposite points extremal products factor inequality polynomials norm Lp
6 site:arxiv.org coherent states analytic photon detection probabilities zero response detector vacuum coherent state measure detector tomography analytic function unambiguous discrimination
7 optimal inequality lower bound norm product of polynomials factors on unit circle L2 norm evaluation points polynomials opposite points convolution reverse Holder
8 site:arxiv.org losses anticorrelation single photon beam splitter no double detections classical local models analytic hidden response measure zero pure pulse mismatch optical coincidence 2025 2026
9 site:arxiv.org product factor polynomial L2 norm Pritsker Mahler inequality Boyd norm product two polynomials sharp constants unit circle 2025
10 site:arxiv.org positive trigonometric polynomials probability functions quantum signal processing generalized phase estimation discrimination degree finite Fourier bound optical multipass
11 site:arxiv.org zero exclusion analytic response local hidden variable Hardy Born Malus law efficiency coincidences no click perfect correlation photodetection optical epr
12 site:arxiv.org single photon anticorrelation Fourier order visibility trig constraints detector efficiency joint anticorrelation image local intensity monotone Grangier
13 site:arxiv.org polynomial product inequality norms unit circle L2 lower bound convolution Batista Beauzamy Bombieri products polynomials coefficients 2026
14 site:arxiv.org trigonometric polynomial Fejer Riesz lemma sampling grid equally spaced discrete minimum nonnegative phase estimation degree n test
15 site:arxiv.org smooth copula partition of unity copulas stochastic dependence random variable diagonal uniform marginals conditional independence compact support B splines density
16 site:arxiv.org order constraints shifted uniform random variables smooth coupling compact band partition unity copula kernels doubly stochastic
17 site:arxiv.org local hidden variable model perfect anticorrelation finite detection efficiency 50 percent coincidence single photon beam splitter analytic conditional response functions
18 site:arxiv.org monotone analytic no click detector nonclassicality unequal detectors click correlations Bohmann Chebyshev monotonicity imperfect
19 site:arxiv.org polynomial factors norm Boyd unit disk L2 unit circle Fejer Riesz extremal evaluation two points product sharp ratios 2025
20 "partition-of-unity copulas" general construction patchwork kernel marginal density formula Pfeifer DOI
21 "Partition-of-Unity Copulas" continuous case copulas diagonal marginals density formula 2018 pdf
22 "Inequalities for products of polynomials I" doi Pritsker Ruscheweyh Boyd
~~~
