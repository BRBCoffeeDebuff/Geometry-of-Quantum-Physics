# 45R · Does measuring the vacuum change the joint prediction?

30 December 2026 UTC · [Source 9794b6f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9794b6f70b5203d2876ebdb1a65eb8252026b5a6) · [Plan](../RESEARCH_PLAN.md)

## Small claim and relation to prior work

Add a trusted third local input, vacuum, to the two pure probes of [45Q](quantumready-proof.md). Each receiver has just one binary quantum effect and any shared memory prepared before the setting. No other setting information. The idle arm gets vacuum when the whole pulse goes to the other arm. Can the observed rates on these empty inputs strengthen the bound on balanced coincidences? Quantify the effect of **nonzero** dark rates without independent additive noise.

* The vacuum-removed coherent vector is the $m=0$ case of [Meher and Sivakumar, preprint, Eqs. (2)–(3)](https://arxiv.org/pdf/1801.05704). See also their [published work, §3](https://doi.org/10.1007/s11128-019-2553-6) on phase sensitivity. [Van Himbeeck et al., Quantum, p. 6 of the preprint](https://arxiv.org/pdf/1612.06828#page=6) already use a nonvacuum projector to constrain preparations. Here it is the response to vacuum which is measured. A filtered vector used in a calculation need not be physically prepared.
* [Zhang et al., New J. Phys., Eq. (28)](https://doi.org/10.1088/1367-2630/14/11/115005) use the positivity bound on off-diagonal elements of the detector effect. This is the relevant generic control for a small dark response. [Sperling et al., PRL, Eq. (1)](https://doi.org/10.1103/PhysRevLett.118.163602) use a conditional multinomial model. [Bohmann et al., Phys. Rev. Research, Eq. (4)](https://doi.org/10.1103/PhysRevResearch.1.033178) give a nonnegative no-click covariance criterion using a classical field and their local detector response hypotheses. The present null allows arbitrary prior entanglement of the receivers, which can correlate their answers even to one fixed field.
* [Branciard et al., PRL, Eq. (1)](https://doi.org/10.1103/PhysRevLett.110.060405) already consider local trusted quantum inputs and arbitrary joint memory. Their separating inequality bounds strategies with separable resources. The target here is a different constraint intended to hold even with entanglement. See also the [two-input screen](quantumready-protocol.md) and [binary receiver bound](halfway-protocol.md). Screen included later optical certification, state filtering, unambiguous discrimination and detector tomography. Abstracts and accessible preprints only for some works. No originality claim.

## Fixed comparison

1. Begin with the exact dark limit. Express everything through the three input overlaps, including relative phase. Establish what is sharp. Compare the floor with that from the full and half inputs alone, using the **same source**. Try to break a purported universal improvement or a correction proportional to the dark probability. Check vanishing signal, orthogonality, unequal dark rates and setting leakage.
2. Use the coherent family $f,\ f/\sqrt2$ from [45P](halfway-proof.md), normalized full action $\mu$, and a synthetic three-vector example with known reduced overlap .75. Examine $\mu=1,3,4,10$, plus the calibrated boundary of applicability of the .75 theorem. Test one region where only the vacuum-assisted calibration works. Check against a photon expansion and actual complex receiver matrices independent of the inequality. Target $10^{-8}$ absolute numerical agreement on identities, report truncation and roundoff separately. Use additional unequal memory sizes and phases for validation. Keep all unsuccessful simplifications.
3. Compare the [same optical counting records](halfway-record.csv), with .8 efficiency, up to 1% pairs, .0002 dark probability, .002 bias per primary rate, independent launches and a fixed recovery gate. Choose one prospective test of the extended null with both one-sided risks below .01, including calibration of the dark probability. Aim to reuse the idle arm data. Report if more expensive than 7,500 launches. Treat optical overlap calibration separately from the statistical decision. The single photon is an alternative state, never a coherent input of equal mean power.

## Queries

~~~text
1 site:arxiv.org quantum optics detector independent nonclassicality balanced beam splitter coherent inputs dark counts coincidences unknown response quantum memory
2 site:arxiv.org no dark counts zero vacuum response coherent states unambiguous discrimination detector POVM projecting out vacuum upper bound
3 site:arxiv.org vacuum state coherent states unambiguous comparison state filtering projection orthogonal complement Gram matrix evidence detectors discrimination mixed states
4 site:arxiv.org dark counts phase sensitive detector tomography coherent states quantum POVM off-diagonal elements small vacuum click probability projection
5 site:arxiv.org semi device independent quantum correlations vacuum component trust calibration coherent inputs arbitrary measurement entangled detectors energy constraints vacuum threshold
6 site:arxiv.org quantum input nonlocal games optical nonclassical coherent states trusted probes untrusted entangled detectors single photon anticorrelation dark counts
7 site:arxiv.org gentle measurement lemma vacuum projection square root dark probability coherent detection response matrix elements detector measurement error
8 site:arxiv.org quantum filtering hypothesis testing three pure states one POVM vacuum one-sided false positive coherent light unambiguous identification
9 Quantum beam splitter detection device independent nonclassicality Sperling subsequent correlation measurements unknown detectors detector mismatch 2024 2025 2026
10 site:arxiv.org detection device independent nonclassical light shared memories untrusted measurement coherent probes 2024 2025 2026 coincidence classical inequality
11 site:arxiv.org detector tomography phase sensitive weak field homodyne displacement photon counting POVM Fock basis off-diagonal elements
12 site:arxiv.org quantum detector non-dark-count coherent detection off diagonal no vacuum positive operator probability bound photoelectric effect
13 site:arxiv.org vacuum filtered coherent states overlap nonlinear correlated quantum phase states filtering vacuum removed
14 site:arxiv.org three coherent states Gram matrix prepare measure distributed guessing game two receivers coincidence bound entangled memory vacuum 2025
15 site:arxiv.org entanglement verification trusted quantum inputs high loss weak coherent coherent states measurement device independent witness coherent probes vacuum dark noise two parties
16 site:arxiv.org POVM tomography phase-sensitive quantum detectors reconstruct off diagonals coherent Zhang Coldenstrodt Ronan Walmsley
17 "Number state filtered coherent state" Meher publication journal DOI vacuum truncated
18 site:arxiv.org measuring quantum coherence detector basis vacuum photon dark counts off diagonal quantum measurements resource power POVM
19 site:arxiv.org light calibration confidence unambiguous state exclusion vacuum weak signals correlations homodyne dark counts quantum semi device independent 2025
~~~
