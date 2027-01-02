# 72P · How stable is the conclusion when the two local calibrations have error?

1 January 2027 UTC · [Source 93559f89](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/93559f896e9940a971d0f24651ff48d1e85ac60a) · [Plan](../RESEARCH_PLAN.md)

## Screen and scope

Keep the two real subspaces of [72O](commonvector.md). Quantify the uncertainty of a shared fluctuation if two local self-adjoint scores approximate its vector with given errors. Seek a sharp geometric bound, test whether [71I's separation estimate](realangle.md) supplies the angle and check the weaker use of just a measured pair. Record what norm information is needed about local calibration.

* [Duncan and Taylor, The norm of the sum of two projections](https://doi.org/10.2307/2041910) and [Conde, JMAA, 2021 DOI, abstract and introduction](https://doi.org/10.1016/j.jmaa.2021.125650) cover the norm identity. See [Bauschke and Borwein, SIAM Review p. 396](https://carmamaths.org/resources/jon/Preprints/Talks/Alternating%20Projections/siam-proj.pdf#page=31) on angles and regularity. The projection inequality itself is standard.
* [Beigi, common data](https://arxiv.org/pdf/1210.1689#page=9), [JMP](https://doi.org/10.1063/1.4818985), and [Gaussian maximal correlation](https://doi.org/10.1103/PhysRevA.108.062419) distinguish correlation of particular tests from a supremum. [72O's screen](commonvector-protocol.md) includes perfect correlations. [71G](meterdistance-protocol.md) and [71I](realangle-protocol.md) review spacetime separation and modular estimates. Check their projected subspaces before using any angle. Searches included later inequality, error and field work. Some references accessible only at abstract level. No originality claim about these tools.

## Before testing

Compare the geometry to full classical and quantum probability laws. Use two fair binary signs with mismatch probability e and conditional independence only where stated. Choose e=.1 for the illustrative test, .01 and .3 as held-out controls, and include zero mismatch. Construct a classical direction saturating the equal-error bound and check by diagonalization, a direct norm calculation and finite random directions. Verify whether arbitrarily close alignment remains possible for algebras sharing only constants. Vary population mismatch separately from instrumental error. Include a case of a measured correlation below the actual maximum and a case in which separate detector noise invalidates a naive conversion. Errors below $10^{-10}$ for analytic checks.

At 1,000 and 20,000 independent paired records, simulate signs and independent 10 percent reporting flips in each lab as a separate control. Use seed 72016 and check five theoretical standard errors plus two records. In the clean .1 design only at 20,000, reject mismatch at most .05 for observed mismatch above .075, allowing .01 absolute bias in mismatch. Aim for both errors below .001. Independently verify signs, biases, missing trials and sharpness before using an empirical correlation for a vector angle. Include all records. This tests a specified correlation. It cannot verify a supremum over the full local algebra.

## Search log

~~~text
angle between real Hilbert subspaces common approximate unit vector Friedrichs angle sum projection norm 1 + cosine Deutsch theorem
quantum maximal correlation covariance unbounded second moments local measurement contraction Hilbertian correlation Beigi Werner threshold uncertainty bound
conformal vacuum cluster theorem norm correlation self adjoint vectors positivity two disjoint balls Buchholz Longo free Maxwell helicity distance correlation
robust EPR doubles split QFT maximal correlation angle between spacelike regions standard subspaces absolute inner product lower bound
error bounds approximate intersection common vector principal angles sum of orthogonal projections eigenvalues Davis Kahan simultaneous approximations X
Friedrichs angle tensor product entanglement vacuum maximal correlation algebraic quantum fields quantum maximal correlation perfect correlation faithful infinite dimensional measuring same observables
maximal correlation bounds disagreement covariance common randomness extraction Chernoff data processing HGR
Longo modular compactness net subspace geometric angle far separated conformal QFT many field operators estimate relative errors 2026
sum two orthogonal projections norm 1 plus norm product equation Duncan Taylor norm sum projections arxiv proof
angle between two closed subspaces Friedrichs Deutsch book projection estimate simultaneous distance bound linearly regular Hilbert
correlation coefficient von Neumann algebra faithful state local operator maximal centered real self adjoint norm angle Bell split property EPR
uncertainty commutator estimation measurement first moment noise bounded pointer sensitivity error biased approximants Robertson Ozawa state dependent truncation unbounded domains
"A note about the norm" two orthogonal projections Duncan Taylor arxiv norm sum theorem 2021
The norm of the sum of two projections Duncan Taylor 1976 doi 1970 Hilbert spaces projection
angle between subspaces quantum maximal correlation macroscopic probability HGR conditional expectation multiple correlation inequality locally calibrated commutator estimate cauchy schwarz
~~~
