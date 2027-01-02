# 85W · Do finite-time deposit products have a separate bound with many ports?

2 January 2027 UTC · [Source 65ca17d2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65ca17d25f0047798834f80d83e165fb813975dd) · [Plan](../RESEARCH_PLAN.md)

## Claim and precedent

Return to [Note 12](../PhaseRouting/README.md) with a uniform complex residual ray in $m$ active components. Find a lower bound on $S=\sum_{i\ne k}q_iq_k$ in expectation, using measured first moments and center retention. Check whether it still holds at finite duration with unequal or disconnected links. [85V](turnmeters.md) treated two channels only. The [84M](metervariance.md) large-duration prediction on the original pulse is a point of comparison.

* [Cavalletti and Mondino, Theorem 1.1](https://arxiv.org/pdf/1502.06465#page=3), [Inventiones](https://doi.org/10.1007/s00222-016-0700-6), gives the Lévy–Gromov isoperimetric comparison. Its smooth version suffices. [Nakajima and Shioya, Theorem 1.8](https://arxiv.org/pdf/1801.01302#page=6), [Advances](https://doi.org/10.1016/j.aim.2019.04.043), supplies the Lipschitz distribution comparison. [Memarian, Theorem 4.2](https://arxiv.org/pdf/1710.03952#page=14), preprint v3, addresses exact projective isoperimetry. We will not rely on an exact classification of minimizers. The projective space is generally not a round sphere.
* The metrology bound is [prior work](turnmeters-protocol.md). Here the main question is how the dimension, gain law, unobserved phase and center product enter a joint bound. No claim of a sharp many-port constant. Selected versions and searches, no priority claim.

## Predeclared comparisons

Use 60/30/10 at durations 8, 32 and 128, then four and eight components, unequal links and one active link. Compare to the ordinary sphere of representatives and the exact binary geometry. Derive and check the derivative bound before applying it. Run independent Haar sampling and deterministic quadrature refinements. Test a norm-conserving propagator against adaptive integration on selected inputs (population tolerance $10^{-6}$), compare the 128 result to the earlier 84M runs, and retain any nonpositive sharing floor after charging the center. An exclusive assignment with the same means is a control. Propagate uncertainty in the first means and product together for one test.

## Search log

~~~text
"complex projective space" sharp isoperimetric profile geodesic balls tubes complex hyperplanes projective CPn quotient sphere Levy
"complex projective space" "isoperimetric problem" tubes area volumes Hopf fibers isoperimetric regions complex projective 2025 2026
"complex projective" concentration of Lipschitz functions lift Haar pure states Levy lemma Gaussian isoperimetric inequality quantum information entropy concentration
site:arxiv.org pure state sphere concentration Levy lemma Lipschitz functions measurement probabilities projective space quantum information
site:arxiv.org "isoperimetric" "complex projective spaces" CP2 2026 Hopf surfaces projective
site:arxiv.org Lipschitz sensitivity Haar pure quantum states measurement distribution variance ensemble gradients inequalities
site:arxiv.org multiport splitter classical action wave branch multistate Landau Zener time signal probabilities bound gain near-degeneracies
site:arxiv.org multipartite measurement event Lipschitz concentration Levy lemma real sphere quantum statistics marginal probabilities
"The Isoperimetric Inequality for Compact Rank One Symmetric Spaces and Beyond" arxiv withdrawn false
"complex projective space" "isoperimetric problem" solved geodesic balls stability hopf tubes 2026 Milman
"complex projective spaces" "isoperimetric problem" isoperimetric inequality "open" 2025 2026 stable tubes
"complex projective plane" isoperimetric problem 2026 solution tubes geodesic balls preprint
site:arxiv.org "complex projective spaces" and "isoperimetric" tubes stable boundary hyperplanes
site:arxiv.org "isoperimetric" "complex projective" Milman Viana Hopf Perdomo classification
site:arxiv.org Levy Gromov isoperimetric comparison theorem Ricci positive constant probability volume sphere normalized Cavalletti Mondino Theorem 1.1
site:arxiv.org "Fubini-Study" "Ricci" 2(n+1) sectional curvature 4 Kähler Einstein CP n normalized Ricci curvature
"complex projective space" "Ricci curvature" "2(n+1)" Fubini-Study metric distance diameter pi/2
"Lévy–Gromov" "complex projective" isoperimetric profile isoperimetric inequality comparison sphere Ricci
site:arxiv.org curvature complex projective space 2m Ricci scale 4 Fubini study distance CP diameter
~~~
