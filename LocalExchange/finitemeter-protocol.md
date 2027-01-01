# 78Z · Can finite clock calibration certify the timing assumption?

1 January 2027 UTC · [Source bec36623](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bec366232187af01f2bb6722aeb4dcf7297c3ed4) · [Plan](../RESEARCH_PLAN.md)

## Screen and scope

For the [78Y apparatus](delaymenu.md) suppose each of two independent timing displacements has a density positive almost everywhere inside a bounded interval. A calibration supplies the **exact expectations** of any finite list of bounded measurable functions of the two displacements in one launch. These may average over known settings, independent reference probes and menu choices. Can some other independent, smooth pair of timing laws preserve all those numbers yet let a precise reader distinguish each repeated occurrence on a finite list of paths? Exclude exact coincidences modulo the menu step in the proposed counterexample. Do not require a common new law across the two groups for coupled tests. Try to preserve evenness when the target laws are even. Address the implications for a full spatial count record at one setting at a time.

* [Bayer and Teichmann, Corollary 2](https://www.wias-berlin.de/people/bayerc/files/tchakaloff.pdf#page=3), [published 2006](https://doi.org/10.1090/S0002-9939-06-08247-1), give positive atomic quadrature. [75R](finiteclock.md) already applies this to a clock. [Di Dio, Theorem 2.5 and Corollary 2.7](https://arxiv.org/pdf/2411.03145#page=5), 2024 preprint citing his earlier Theorem 17, give interior moment representations using Dirac-approximating families, including smooth densities. These are close prior results. Preserving a finite list of averages with smooth peaks is not a discovery here. The gap to check is simultaneous separation under **all forbidden translates**, independent group laws, and a local imitation of the seven count distributions.
* [Random nodes with positive weights, Theorem 1.1](https://arxiv.org/abs/2610.32699), 2026 preprint, concerns sampling for positive quadrature. [Simon, Brukner and Zeilinger, p. 2](https://arxiv.org/pdf/quant-ph/0006043#page=2), [PRL 2001](https://doi.org/10.1103/PhysRevLett.86.4427), formulate finite-precision tests using operational switch positions. Here the **same switch** can supply distinguishable physical inputs. This claim concerns one calibration premise, not a general loophole in contextuality tests.
* Joint statistics on multiple copies of the **same** unknown law need not be linear. [Gretton et al., Theorem 7](https://arxiv.org/pdf/0805.2368#page=7), 2008 manuscript, is a warning about exact distribution comparisons with rich test spaces. Check this limitation explicitly. Searched by method, title, cited and later work, including finite-precision discussions. Limited to accessible articles and indexed records. No priority claim.

## Comparison fixed in advance

Use 78Y's truncated normal targets on $[-40,40]$ ps, step 10 ps and first/second additional delays $0.4i,4$ ps for name index $0\le i<10$. Check that a **single even density** can preserve eight 10 ps bin probabilities and each bin's conditional mean and second moment, while giving TV one for each of the ten shifts. Try four equally spaced smooth peaks per bin, centers at subinterval midpoints and radii .025 ps. Preserve any failure before increasing the number to seven. Require nonnegative weights, moment errors below $10^{-9}$ in ps units, and a positive geometric gap checked on every shift. Evaluate independent quadrature, then test a reader on 100,000 launches per setting with seed 78026. Keep every blank and multiple. Require exact identification of each supported row's occurrence and agreement of the spatial flag probabilities with the saved 78Y comparator within .007. Hold out an extra timing shift equal to one full step, a finer calibration and a control with explicit time error. Check full-record scope, pulse duration, and the role of precommitment.

No new decision on data. If the counterexample succeeds the 78Y decision cannot be justified from these finite averages alone at **any** sample size. Specify an assumption or measurement that would change that conclusion.

## Search log

~~~text
Tchakaloff theorem arbitrary full measure set measurable finite moment exact quadrature atomic support Richter Bayer Teichmann theorem
site:arxiv.org Richter Tchakaloff atomless smooth truncated moment problem with densities Dirac approximation di Dio Gaussian distributions interiors
site:arxiv.org exact cubature chosen dense subset arbitrary approximations Tchakaloff exact integration positive weights nodes dense
site:arxiv.org finite calibration density moments exact smooth distributions with disjoint support statistical indistinguishability total variation matching moments
site:arxiv.org weak convergence total variation distance components separated smooth density finite measurement exact moments quadrature distribution
site:arxiv.org finite precision contextuality operational equivalence hidden variable dense sets independent measurement hidden timing finite precision Meyer Kent Clifton criticisms
site:arxiv.org tests Kochen Specker hidden variables timing finite calibration hidden contexts indistinguishability optical repeated measurement communication
site:arxiv.org finite moment matching supports no forbidden differences prescribed set continuous functions measure quadrature smooth distribution disjoint translates
site:arxiv.org Tchakaloff quadrature support inside measurable set random samples convex hull barycenter exact moments 2026
site:arxiv.org distribution testing moment matching alternative priors total variation one finite observable distributions no smoothness discretization 2026
site:arxiv.org "absolutely continuous representing" moment functionals Dirac approximating families measurable functions smooth compact support Philipp di Dio
site:arxiv.org "Absolutely Continuous" "Dirac" truncated moment problem smooth densities absolutely continuous representing measures L1 functions interior 2025 di Dio
Tchakaloff finite moments exact representing measure compactly supported smooth arbitrary open sets forbidden distances di Dio 2026 Lebesgue
site:arxiv.org kernel two sample test characteristic Gaussian MMD equal if and only if two distributions same Gretton 2012 equation
site:arxiv.org timing resolution hidden distributions contextuality finite precision noncontextuality critique operational equivalence imperfect correlations repeated events optical device 2026
site:arxiv.org optically contextuality inequalities finite precision detector mismatch secondary procedures hidden variable idealizations Spekkens 2016 optical
site:arxiv.org Caratheodory theorem random sampling barycenter interior probability convex hull Hayakawa exact cubature theorem 2020
"Absolutely Continuous Representing Measures of Moment Sequences" emphasis densities di dio journal doi 2025 2026 approximating families
site:arxiv.org di dio the multidimensional truncated moment problem theorem 17 Dirac approximating Gaussian smoothing interior absolutely continuous measures
site:arxiv.org "Random nodes with positive weights" Hayakawa generalized Tchakaloff finite moments samples full dimension 2026 convex hull
site:arxiv.org applied timing information measured finite calibration smooth distributions detector indistinguishability smooth bumps delay distributions timing photonic contextuality 2026
~~~
