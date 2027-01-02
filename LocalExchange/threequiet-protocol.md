# 90G · Can three mixtures test a counter that sees a whole waveform?

2 January 2027 UTC · [Source 72907878](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/72907878408b47ce041c3818abedb31e5c0983c8) · [Plan](../RESEARCH_PLAN.md)

## Can three mixtures test a detector with memory of the pulse?

Classical inputs may be any two complex histories $A,B$ known before a fresh uniform choice. Retain port labels and all outcomes. For each previously assigned noise history allow two different port rules. The set of waveforms leaving each port silent is convex and invariant under global phase, or empty. Test the conditional inequality $D\le\sum C_j$ of [90E](dimroute.md) for a dim direct gate and three balanced settings at $0,120,240$ degrees. This changes the **response** premise of [90F](pulsearcs.md) and varies the signed directions around a whole circle.

* [La Cour, Found. Phys. 44 (2014) pp. 1060–61](https://doi.org/10.1007/s10701-014-9829-6), [author copy](https://arxiv.org/pdf/2104.12801#page=3), uses thresholds on the magnitudes of complex components and selects a single crossing. A single amplitude threshold is already a prior example. Here simultaneous and missing counts are central to the comparison.
* [Bohmann et al., Phys. Rev. Research 1, 033178 (2019), Eqs. (4)–(5)](https://arxiv.org/pdf/1905.12645#page=2) derive bounds on no-click correlations after multiplexing using Chebyshev's integral inequality. [Published version](https://doi.org/10.1103/PhysRevResearch.1.033178). That comparison does not require this two-input, multiple-choice construction. See [90C](quarterflags-protocol.md) to [90F](pulsearcs-protocol.md) for interferometer, filtering, anticorrelation and score precedents.
* [Alexeev, Cahill and Mixon, Full Spark Frames, Def. 1 and following paragraph](https://arxiv.org/pdf/1110.3548#page=3) and [Fickus and Mixon, Numerically erasure-robust frames](https://www.sciencedirect.com/science/article/pii/S0024379512003102) study reconstruction after measurement loss. The two-row inversion is elementary Vandermonde interpolation. Here a bound on the **sum of absolute coefficients** must also hold, with different erased settings at the two ports. Screened indexed earlier and later work, including detector-agnostic inequalities and threshold models. Public text and abstracts only where necessary. No priority inference.

## Checks fixed before calculation

Try $t=3/8$ and, for equally spaced odd $m$, $t=\cos^2(\pi/(2m))/2$. Try to beat each cap with separate linear sensors. Test arbitrary complex fields, unequal port filters, peak and integrated thresholds, zero inputs, a binwise AND rule, a phase-sensitive gate, and the held-out 13-phase case. Enumerate missing subsets independently of the geometric derivation. Cross-check direct complex multiplication with inversion and a two-photon amplitude calculation. Use seed 90007, tolerance $10^{-9}$.

The sole proposed physical test here uses three full settings and 33% direct transmission. Allow phase errors of 0.02 radians per setting, no other changes of mode or gain for the nominal comparison. Assume the [90E](dimroute.md) matched photon pair, efficiency 0.70, dark probability 0.0001, independent uniform choices and a conditional upward bias budget of 0.00005. Forecast all outcome frequencies, exact fixed-end power at evidence 200 after 2,500 triggers, stress 1% and 3% loss of squared overlap and 1% extra photon. Require 90% power in the matched design. Compare 20,000 simulated repetitions. Reserve error 0.005 for this design and 0.005 for one possible alternative. Do not select the rule after acquisition.

## Search log

~~~text
classical light Hong Ou Mandel threshold detectors convex balanced set no-click phase settings arbitrary temporal linear filters interference detector nonclassicality
site:arxiv.org detection classical fields arbitrary detector response no click detector independent inequalities phase settings temporal filter hidden variables HOM
"Hong-Ou-Mandel" classical threshold detectors changing relative phase fields two detectors nonclassicality coincidence phase modulation
"no-click" convex sets classical wave optics response thresholds detectors interference nonclassicality no-detection amplitude semiclassical hidden variable linear filter optical
"trine" phase shifts interference optical classical bound coincidence phase threshold "Hong-Ou-Mandel" three balanced beam splitters
nonclassicality independent of detector response click counting inequalities optical arbitrary responses multimode Siegert relations detector agnostic
"absolute convex hull" frames phase retrieval erasure robust lower bound optimal frames phase normed spaces sets measurements threshold robustness
frame theory full spark erasures robust frames trine equiangular tight frames phase retrieval threshold detection two measurements complex balanced convex norm
"classical" complex amplitude threshold model detection polarization hom interference three phases La Cour deterministic single photon detector threshold mode fields
Bohmann Detection-device-independent verification of nonclassical light 1905.12645 DOI update multimode no click optical network moments 2025 threshold click
full spark frames Alexeev Cahill Mixon DOI erasure robust Vandermonde subsequent 2026 frame lower bound complex erasure trine
"convex" "no-click" detection phase randomization beam splitter nonclassicality witnesses interference threshold detectors temporal "Hong-Ou-Mandel"
"threshold" classical waves model Hong Ou Mandel effect differential phase shifted coincidences 2026 detectors projection interference arbitrary waveform phase response optical nonlinear
classical light threshold detector amplitude model La Cour HOM interference 2025 click counts
"Detection-device-independent verification" "Phys" 2019 Vogel DOI click inequality Bohmann
"Detection-device-independent" spatial light modes classical light covariance click-counting Bohmann 2024 2025 experiments
site:arxiv.org full spark frames Vandermonde trine norm lower bound suppression interference amplitude threshold linear filter detection inequalities three settings finite optical measurements no click classical test
site:arxiv.org trine interferometric heralded photon experiment classical threshold model postselection correlation detection coincidence phase measurements detector independent multiphoton interference
site:arxiv.org anti-concentration small ball probabilities complex norms trine phases optical settings linked response threshold convex sets erasure codes projection
~~~
