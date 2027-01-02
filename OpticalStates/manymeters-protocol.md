# 55C · Can coincidences carry the test when many photons are missed?

30 December 2026 UTC · [Source 50d7597](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/50d7597e7b00803b0883b29d0523848aa1a6a340) · [Plan](../RESEARCH_PLAN.md)

### Fixed comparison

Use [55A](blindtriple-proof.md) with larger active groups and the same hidden choice, one input mode, equal passive mixing, independently hidden phases, arbitrary local responses and a shared apparatus. The [55B](hiddenmodes-proof.md) extension is available if its additional mixing assumptions hold. Score the number of active reports and the number of pairs reporting together. Try eight active among 32 sites. Target a strictly positive inference on one-photon weight even for an ordinary one-photon source with 82% detector efficiency and background $10^{-5}$ per gate. The nine-site error score was vacuous here. Test a two-photon source, a bright source, shared decision rules and fixed-action fields. Seek a bound on all $n\ge2$ without a photon cutoff.

### Closest literature

* [Kumazawa, Sasaki and Koashi, Eq. (1)](https://arxiv.org/pdf/1710.00457#page=2), [published](https://doi.org/10.1364/OE.27.005297), use averaged coincidence probabilities and known detector efficiencies. [Direct estimation from multiplexed clicks, Eq. (4)](https://arxiv.org/pdf/2610.03040#page=2), arXiv version, uses a balanced response matrix. See also [click-based stellar rank](https://doi.org/10.1103/hct3-6hgn), [the earlier search on nonclassicality](blindtriple-protocol.md) and [the arbitrary local field bound](../Absorption/locality-proof.md). We cannot assume that two receiver bits are independent even given the input occupations.
* [Ouimet, Theorem 2.1](https://arxiv.org/pdf/2001.08512#page=2), [published](https://doi.org/10.1016/j.jspi.2021.03.006), treats a precise multinomial local limit. [Mossel, Oleszkiewicz and Sen, Theorem 1.10](https://arxiv.org/pdf/1108.1210#page=4) in the arXiv version provides general reverse hypercontractive bounds for suitable semigroups. We need a finite statement about negatively correlated site occupancies with impossible joint events in the tails. Compare their pair law with independent binomials on a central set, retaining a separate price for what is excluded. Citation screening selective. No priority claim.

### Checks before calculation

Try retaining at least 95% of each binomial marginal with the pair density at least one fifth of the product on that set. If it fails, preserve the case. Require proof at large $n$ and exact integer arithmetic on finite leftovers. Compare direct routing, analytical independent detectors, arbitrary local number tables, a violated setting assumption, an imperfect source and a larger held-out group of available sites. Use $10^{-9}$ on ordinary probability checks. Give sample cost, calibration conditions and all-trial failure rules.

## Queries

~~~text
1 multiplexed untrusted local detector efficiency lower bound single photon multiphoton coincidence rate random active subset binomial occupancies nonclassicality
2 site:arxiv.org device independent photodetector witness click count coincidences pair many photon number single photon efficiency unequal arbitrary Sperling multinomial lower bound
3 site:arxiv.org multinomial bivariate joint lower bound local limit ratio product marginals reverse hypercontractivity correlated binomials lower tail balls bins
4 site:arxiv.org independent source token counting rigidity multiparty untrusted measurement detection losses product probability exclusive clicks distinguishability network nonlocality
5 site:arxiv.org multiple warning detectors threshold shared randomness detection loophole single photon beam splitter efficiency bounds perfect antibunching multipath measurement arbitrary correlated array
6 site:arxiv.org all photon numbers anti bunching certification lower bound detector array click statistics calibration unknown efficiency coincident Hanbury Brown Twiss 2025 2026
7 site:arxiv.org lower bounds joint probability functions biased product spaces discrete reverse hypercontractivity Mossel correlated spaces common source symmetric Boolean functions
8 site:arxiv.org sharp binomial probability mass concentration central ratios Stirling Robbins likelihood ratio binomial to poisson multinomial probability
9 site:arxiv.org symmetrization quantum strategy correlation shared entanglement nonlocal games approximate de Finetti classical shared randomness many players bounded shareability
10 site:arxiv.org nonclassical light detection agnostic unbalanced multiplexed click-counting correlation hierarchy detectors Hanbury Brown Twiss nonclassicality 2026 prior
11 site:arxiv.org detection independent single-photon sources characterization threshold detector auto-correlation Sekatski benchmarking single photon 2026 multiport
~~~

### Inference refinement after preliminary calculations

For 200,000 ordinary launches the initial shortcut of scoring every multiple as eight reports lost the entire inference at 0.5% pair contamination. Keep that negative control. As a separate prospective design use the actual counts and the established [bounded-mean betting method of Waudby-Smith and Ramdas, introduction p. 3](https://arxiv.org/pdf/2010.09686#page=3), arXiv version. Fix a factor of one plus the excess over the null mean divided by 700 to keep the factors positive over the full score range. Test a 10% single-photon null with bias allowance 0.005, rejection at product 100. Evaluate the expected log and a variance bound for independent trials before proposing this design. This is an adaptation on theoretical controls. No physical data have been inspected.

~~~text
12 site:arxiv.org estimating means bounded random variables by betting Waudby Smith Ramdas wealth process equation Kelly confidence interval bounded mean
13 site:arxiv.org inverse confidence sequences bounded random variables betting fraction test supermartingale mean 2024 2025
~~~
