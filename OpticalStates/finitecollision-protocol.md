# 57W · Can finitely many four-mode settings force a collision or inconsistent tags?

31 December 2026 UTC · [Source 6ce3619](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6ce36194476b5390369852e5042eb34e7f3a3b6b) · [Plan](../RESEARCH_PLAN.md)

## Scope

Retain [57V](tagcollision-proof.md) with two distinguishable items in perpendicular input modes. We give up the full set of orthonormal detector bases. First allow the ideal one-tag marginals from the known input intensities, then try to remove even these except in the straight-through apparatus. Ask if every setting could have no shared output while the ordered-pair probabilities for fixed rays are independent of completion. Seek an observable inequality with a positive tolerance to calibration errors. Compare the true product model, collision-free rules with the same marginals and two identical fermions whose origins are unreadable.

## Prior work before the search for settings

* [Hrushovski & Pitowsky, Theorem 2, Lemma 1](https://arxiv.org/pdf/quant-ph/0307139), [43Z prior screen](seventyrate-protocol.md) give background for finite constraints. Compactness alone would imply a finite obstruction from 57V. [Waegell & Aravind, Found. Phys. (2011), p. 2](https://arxiv.org/pdf/1103.6058#page=2) discuss the established 24-ray Peres set. See also [PRL (2020)](https://doi.org/10.1103/PhysRevLett.124.230401). A ray set or a parity proof about deterministic outcomes does not by itself rule out our randomized tag assignments.
* [Contextuality of Identical Particles, PRA (2017), p. 2](https://arxiv.org/pdf/1609.01250#page=2) concerns occupation valuations. [Contextuality in Bosonic Bunching, PRL (2014), assumptions p. 1](https://arxiv.org/pdf/1306.3700#page=1) and the [PRL comment, Fig. 1](https://arxiv.org/pdf/1409.7513#page=1) caution against equating unrelated events between contexts. We compare only local tag marginals or ordered pairs of actually unchanged detector directions. No deterministic hidden trajectory through incompatible measurements is imposed.
* [57V literature](tagcollision-protocol.md) covers tagged exchange, multiport consistency and conventional probability. Public papers and selected abstracts. Newer preprints and terminology searches do not yield exhaustive citation coverage. No priority claim.

## Tests fixed in advance

Use four real optical modes first. Try the signed-coordinate Peres family, then short-integer rays or an analytic finite construction. Vary the input orientation if useful. Search by nonnegative linear feasibility and verify any exclusion independently by an explicit inequality. Preserve failures. Allow arbitrary correlations per basis, with no conditioning on a successful output. Report a reproducible exact list of settings if successful and avoid a claim of minimality without proof. Demand probability feasibility residuals below $10^{-8}$ on passing controls. Keep optimization and synthetic design separate from a single prospective held-out test. Include independent alignment, label confusion, losses, failures, systematic error budget and trial calculation.

## Queries

~~~text
1 site:arxiv.org finite Gleason theorem quantum probabilities constructive orthogonality graphs logical indeterminacy finite bases inequalities probabilities ray probability vectors
2 site:arxiv.org 4D Kochen Specker 24 rays Peres Mermin square Cabello 18 vectors orthogonal tetrads noncontextuality finite experimental inequalities
3 site:arxiv.org distinguishable tags collision noncontextuality interference fermions two particle contextuality four mode beam splitter no disturbance probabilities exclusivity bunching
4 site:arxiv.org fermions bunching contextuality identical particles four mode witness exclusivity contextuality test Kurzyński bosonic bunching no disturbance distinction
5 site:arxiv.org noncontextuality inequality quantum statistics indistinguishability photons beam splitter fermions generalized contextuality particle identity 2026
6 site:arxiv.org finite test classical particle paths exchange statistics multiport transition measurements marginal consistency output ports bosonic particle bunching four modes product
7 site:arxiv.org proof contextuality linear programming consistency marginal probabilities orthogonality hypergraph logical indeterminacy principle finite Gleason probability constraints Lovasz
8 site:arxiv.org comment on contextuality in bosonic bunching exclusive events distinguishable trajectories rebuttal hidden variable model use multiple ports
9 site:arxiv.org quantum logical indeterminacy principle Gleason finite approximating probabilities orthogonality graphs 2025 2026 noncontextuality measurement noise
10 site:arxiv.org 24 rays Peres 24 bases dimension 4 vectors orthogonality contextuality symmetric polytopes proof geometry
~~~

## Follow-up during construction

The two incompatible axes in the conditional three-dimensional space led to the existing extended Clifton construction. Before solving our explicit programs, checked [Ramanathan et al., Quantum 4 (2020), Theorem 4 and Fig. 5](https://arxiv.org/pdf/1807.00113#page=12), including the overlap 1/3 and iterative construction, and [Optimal Measurement Structures for Contextuality Applications](https://doi.org/10.1038/s41534-023-00728-2). The orthogonality construction is prior. The proposed contribution is its application to conditioned tag destinations, comparison of finite settings and a quantitative collision bound.

~~~text
11 site:arxiv.org logical indeterminacy 1/3 8 rays Specker bug Clifton gadget two nonorthogonal probability 1 rays frame functions Pitowsky noncontextuality
12 site:arxiv.org Gleason proof finite orthogonal triples two nonorthogonal rays assigned one probability 1/3 0-1 gadget Clifton Ramanathan
13 Clifton graph 01 gadget two vectors inner product 1/3 recursion quantum contextuality extended gadgets  Ramanathan et al logical indeterminacy constructive proof
14 site:arxiv.org Ramanathan '01-gadgets' Kochen Specker inner product Clifton gadget extended 01 proof iterations
~~~
