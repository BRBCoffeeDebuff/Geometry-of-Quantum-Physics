# 63W · What does a finite precision conservation test really exclude?

31 December 2026 UTC · [Source 9a7ce7e2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a7ce7e2db7dac872d8a3a2ce4e8854be702260e) · [Plan](../RESEARCH_PLAN.md)

## Prior, scope and proposed failure

In [63V](onepath.md) replace exact conservation by an absolute defect at most $\epsilon$ times incident energy at a fixed delay, for every input. Keep the other assumptions. Seek a finite upper bound on the failure of additivity for two separated bands and test uniformity as the gap closes. Try an alternative cost coupling the magnitudes at $\omega$ and $r\omega$ for $r$ close to one. Distinguish error per unit energy from error per unit action. Units for angular frequency and delay are reciprocal.

* [Goldenshluger, Juditsky and Nemirovski, Theorem 2.1 and finite set example p. 7](https://arxiv.org/pdf/1311.6765#page=7), [Electronic Journal of Statistics](https://doi.org/10.1214/15-EJS1054). Use the least favorable Hellinger affinity between sets of binary distributions. Here the binomial law is a computable **energy distribution** mixed over the entire input spectrum. The cost is unknown and may be nonlinear.
* [Bompais and Amini, Theorem 3.2](https://arxiv.org/pdf/2304.02462#page=3), 2023 preprint and [IEEE CDC proceedings listing](https://www.proceedings.com/content/072/072617webtoc.pdf#page=46), treat asymptotic stability with imperfect quantum measurements. Their object is the filtered trajectory. See the repeated measurement predecessors in [63V](onepath-protocol.md). Compare [33Y §3](../ActionScale/boost-proof.md) on failure of approximate scale tests through oscillatory weights. There the cost is quadratic and dilation is approximate. Here keep dilation exact.
* Public search by approximate functional equations, nearby energies, indirect measurement and hypothesis testing does not determine priority. Use the standard affinity calculation without a novelty claim.

## Prospective design

Use delay one, equal unit **total** incident energy split equally, band stability constant 2 and per-energy residual $10^{-4}$ in the chosen units. Compare the separated and close bands of 63V, holding out log-centered $\pi/8$ and $7\pi/8$ at the same half-width 0.04. Compare exact interval endpoint bounds through depth 4,096 to direct binomial mixture overlaps through depth 64. Check the endpoint pair and the failure case with independent quadrature, tolerance $10^{-8}$ under refinement.

Use the alternative action plus 0.8 times the magnitude cross integral in log frequency. Prepare two equal log-width bands with ratio $r=1.01$, then $1.001$ and $1.0001$, centered first at one, half log-width $(\log r)/8$. Test one split, several repeated splits, and direct addition of the two separate costs against the combined one. Standard wave action is additive. With independent cost readings each accurate to 0.01 of combined incident action, reject a direct additivity discrepancy above 0.05. Include the cost of spectral resolution and a control with a longer delay.

## Search log

~~~text
site:arxiv.org stability repeated weak non demolition measurements finite step errors invariant probability distribution observation separation perturbations noisy convergence Bauer spectral
site:arxiv.org repeated weak measurements measurement discrimination Chernoff Hellinger finite outcomes Bhattacharyya affinity distinguishability exponential convergence repeated quantum nondemolition
site:arxiv.org decoherence nonselective weak measurement position density kernel cos difference repeated random kicks multiplication phase damping
site:arxiv.org phase estimation indistinguishability nearby eigenvalues total evolution time lower bound eigenstate preparation filtering resolution perturbations 2026
site:arxiv.org approximate functional equations stability near diagonal quadratic norm orthogonally additive disjoint additive spectrum multiplication functions
site:arxiv.org fixed delay interferometer frequency resolution Ramsey phase estimation dephasing bound distinguish close frequencies small separating finite error
site:arxiv.org Chernoff information Hellinger affinity iid product Bhattacharyya Bernoulli repeated observations product measure
site:arxiv.org repeated quantum measurements pointer states discrimination error finite time nondemolition statistical tests error rates perturbation convergence 2025 2026
site:arxiv.org imperfect quantum nondemolition measurement stability repeated measurements probability perturbation noise Ballesteros 2026
site:arxiv.org quantitative stability Gleason approximate symmetries derivation Born rule instability small perturbations finite precision measurement
Hoeffding probability inequalities bounded random variables equation 2.3 theorem 1 1963 doi Bernoulli
"On Asymptotic Stability of Non-Demolition Quantum Trajectories with Measurement Imperfections" DOI Bompais
site:arxiv.org Hellinger affinity composite hypothesis testing least favorable pair Bernoulli Juditsky Nemirovski convex optimization detector theorem
"Hypothesis testing by convex optimization" goldenshluger DOI electronic 2015
"On Asymptotic Stability of Non-Demolition Quantum Trajectories with Measurement Imperfections" "10.1109" pages CDC
~~~
