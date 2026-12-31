# 65N · Can one fast probe fix the response to a different wave?

31 December 2026 UTC · [Source 0b399193](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0b3991932eb8ef59d334affff13425ab61f6ab30) · [Plan](../RESEARCH_PLAN.md)

## Prior work and hypothesis

[65M](thresholdlag.md) gives the fastest early fraction from two half-band averages by harmonic extension. If a device nearly attains that bound on a single growing pulse, how well does it predict the response to another wave? Keep hidden dimensions at each exit. Do not assume a measured phase curve, a single output mode or an already optimal implementation.

* [Ephremidze and Gerstacker, Theorems 1 and 2](https://arxiv.org/pdf/1610.06310#page=2), preprint version, give Robinson's energy delay principle and its matrix extension at fixed spectral factor data. The first coefficient is an old extremal problem. [Ephremidze, Shargorodsky and Spitkovsky, Theorem 2](https://arxiv.org/pdf/1603.01101#page=4), [DOI](https://doi.org/10.1007/s40590-016-0117-7), bound distance between scalar outer factors using errors in the spectrum and its logarithm. [Matrix extension, Theorem 1.4](https://arxiv.org/pdf/1804.00039#page=4), [JLMS](https://doi.org/10.1112/jlms.12258). Our available data are bin averages and a measured early fraction. The actual device need not be outer.
* [Optical phase retrieval, Eqs. (18)–(19)](https://arxiv.org/pdf/1401.0461), [JOSA A](https://doi.org/10.1364/JOSAA.32.000456), uses extra structure of a reflection experiment. [Bechhoefer, Sec. V](https://arxiv.org/pdf/1107.0071#page=3), [AJP](https://doi.org/10.1119/1.3614039), explains why all-pass factors can elude a magnitude measurement. Treat these ambiguities and the Hardy evaluation bound as standard. Screened indexed literature on prediction, stability, minimum delay, phase retrieval and later citations. No priority claim.

## Design

Use the [65M](thresholdlag.md) full-line apparatus, unit time, opposite .80/.20 sorting on the two halves and the early fraction $C(i)$. Hold out the pulse growing twice as fast, $C(2i)$. Derive a prediction with no use of the latter record. Also test a long, narrow probe near detuning one, and a control secretly switching the transfer on the held-out preparation. Try to recover all temporal responses or exhibit a failure, including recombination across exits.

Check a finite series against direct analytic evaluation to .003 on the primary held-out growth rate, vary grids and test at least 100 random causal networks with multiple paths. Retain all outputs. Compare conventional coherent wave and one-excitation predictions. Use seed 65014 and 100,000 independent triggers in each of four families. Allow .003 bias and .01 sampling margin for each estimated probability. Reject when the doubled-rate reading lies below the conservative lower prediction after error propagation. One primary comparison. Count missing readings, invalid trials, finite-duration error, reset and delay drift.

## Search log

~~~text
site:arxiv.org stability spectral factorization outer functions sharp quantitative continuity H2 distance log modulus Aleksandrov Peller Shargorodsky
site:arxiv.org almost minimum phase causal system nearly optimal energy delay theorem stability all-pass group delay filter reconstruction phase retrieval single measurement
site:arxiv.org "minimum phase" phase retrieval stability nonminimum single sample all pass optical transfer function reflectance Blaschke factors early time
site:arxiv.org quantitative stability Jensen Hardy space extremal outer functions sharp geometric mean spectral factorization vector valued
site:arxiv.org "energy delay theorem" Min phase Robinson operator-valued minimum phase energy optimal impulse response
site:arxiv.org inner function at zero vector analytic function Schur distance constant norm L2 model space boundary Caratheodory Schwarz Pick stability
"On matrix generalization of Robinson's Energy Delay Theorem" later papers broad causal delays Robinson equality matrix-valued
"Quantitative results on continuity of the spectral factorization mapping" DOI scalar 2025 2026 spectral factors energy delay Hardy
site:arxiv.org "minimum energy delay" outer vector Hardy filters spectral factorization Szegö single point prediction error stability Szegő
site:arxiv.org stability phase recovery Blaschke factors causal frequency transfer Jost reflectivity Kramers Kronig 2026 Hardy phase retrieval
~~~
