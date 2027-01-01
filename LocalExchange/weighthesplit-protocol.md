# 81U · Can two analog readings test angular efficiency without estimating a derivative?

1 January 2027 UTC · [Source abaa00bb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/abaa00bbfc06435c0197c030bd446e370bff1c12) · [Plan](../RESEARCH_PLAN.md)

## Target and prior checks

[81T](smallstore.md) requires an exact comparison of two costs on whole angular sweeps. Randomize one wave fraction uniformly, retain both nonnegative analog amounts and ask for a bounded witness of failure, a lower bound on the efficiency gap, and an explicit upper bound on robust sharing when the gap is assumed small. Exact satisfaction of a single witness would be a much weaker test. Find an example that passes for the wrong reason.

* [44E, Eqs. 1–2](../OpticalStates/divider-proof.md) gives the squared residual. Under the exact tilt and uniform splitter fraction, conditioning the setting on the record gives the ordinary beta family. Goldstein and Reinert, [Eq. 6](https://arxiv.org/pdf/1207.1460#page=4), [J. Appl. Prob.](https://doi.org/10.1239/jap/1389370107), give the beta Stein equation. Use its polynomial case and keep the residual in the integration by parts.
* [Estimating Density Models with Truncation Boundaries, Lemma 1](https://arxiv.org/pdf/1910.03834#page=5) treats boundary weights for score matching. [Newer work](https://arxiv.org/abs/2610.39335) considers product domains. [Calibration tests, abstract](https://arxiv.org/abs/2510.14711) use kernel discrepancies. [Fisher information lower bound, §III](https://arxiv.org/pdf/1508.03878), [IEEE TSP](https://doi.org/10.1109/TSP.2016.2617824), uses moments. These are prior methods. We seek a two-deposit statistic for this particular angle law, without fitting a density, including zero totals. Search limited to indexed results and accessible manuscripts. No priority claim.

## Predeclared control

Hold the candidate step fixed by separate calibration. Sample $p$ uniformly, including all launches. Compare a single unit with a 30% admixture of a pair of independent half-units, mean unchanged. Use 200,000 independent launches at family risk .01, one primary two-sided witness, no tuning on these data. Also use a smaller sample, alternate proportions, true two-unit binomial input, a continuous split, an incorrect sign law, total jitter, storage, detector scale error and a discrete angle grid. Require analytic moments to $10^{-8}$ by independent quadrature where smooth, finite difference convergence of the residual, and .003 sampling error for the primary mean. Seed 81021. Check missing and imprecise readings and state clearly whether density regularity is needed.

## Search log

~~~text
site:arxiv.org Beta distribution Stein operator canonical Goldstein Reinert Jacobi beta score density characterization Stein identity
site:arxiv.org Stein discrepancies fisher divergence beta distribution weighted diffusion score matching compact support generalized score matching boundary test
site:arxiv.org "score matching" bounded domain weighted Fisher divergence boundary integration by parts beta distribution conditional density 2025
site:arxiv.org variational estimation Fisher information "Stein" weighted score Cauchy Schwarz derivative free test weighted Fisher divergence beta distribution 2026
site:arxiv.org quantum Fisher information lower bounds classical optimization variational method of moments linear observable uncertainty entanglement derivative unknown probability measurement optical attenuation 2025
site:arxiv.org "binomial" "Stein discrepancy" Fisher metric measurement quantum estimation efficiency finite weights Cramer Rao equality stability beam splitter 2026
site:arxiv.org Bayesian Cramer Rao "beta prior" binomial posterior score deviation conditional Fisher information integration by parts van Trees scalar risk moment
site:arxiv.org conditional moment restrictions test residual functions beta regression calibration estimation Stein discrepancies survey scores randomized design
site:arxiv.org optical beam splitter photon counting deviation correlations equal angle measurement efficiency first moment beta splitting classical field coincident events upper bound
site:arxiv.org beta binomial conjugacy "Stein" stability binomial likelihood score test conditional probability moment identity optical
"Stein's method for the beta distribution" Goldstein urn operator equation 1.1 doi 2013 electronic journal of probability
site:arxiv.org "Stein's method" "Beta distribution" Goldstein Reinert operator Beta characterization 2025 2026 conditional distributions calibration
site:arxiv.org beta-binomial posterior optimal Stein identity conditional Cramér-Rao power weights Fisher divergence method of moments beta distributions score test observation
site:arxiv.org conditional Stein discrepancy posterior calibration simulation-based inference score divergence conditional goodness of fit closure 2026
~~~
