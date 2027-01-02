# 84X · Does a joint exit law pick out a minimum-motion path to a simplex face?

2 January 2027 UTC · [Source 2920bfbe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2920bfbecf1a7b70f439f76fc09786ff83b455b1) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior

Extend [the two endpoints](twosides.md) to motion within the uniform simplex. Compare the **joint** record of first face, time and entire exit point. Ask which autonomous drifts give that law, and whether minimum mean integrated squared speed or compatibility with combining channels selects the straight flow. This metric is a proposal on dimensionless shares.

* [Oliynyk Eq. (4.10)](https://arxiv.org/pdf/quant-ph/0504019#page=10), [Kadri §§II and IV](https://arxiv.org/abs/2612.10051), [Aerts & Sassoli de Bianchi](https://doi.org/10.1016/j.aop.2014.09.020), [Eq. (60) and the simplex construction](https://arxiv.org/pdf/1404.2429#page=18), and ordinary [cone volume](https://arxiv.org/pdf/1305.5335#page=1) already supply the cell geometry. [74Q](turnclock.md) and [84V](latebit.md) give the common-exposure clock and conditional slice. No new probability rule or prior claim about radial coordinates.
* [Arlotti, Banasiak & Lods](https://arxiv.org/pdf/math/0610808#page=8), manuscript Props. 2.11–12, and [free transport](https://arxiv.org/pdf/1812.05397#page=8), Prop. 2.2, use boundary integration along characteristics. We retain the nonzero Jacobian divergence and ask for the converse from the full exit law. The minimizing argument is the usual orthogonality of gradients to divergence-free tangent fields, also underlying Kelvin's minimum energy principle.
* [Opinion pooling review, Thm. 1](https://personal.lse.ac.uk/list/PDF-files/OpinionPoolingReview.pdf#page=7), citing Aczél & Wagner and McConway, gives a closely related additive constraint on probabilities. We impose grouping on the signed instantaneous drift only. [84R](threeclocks.md) concerns a different grouping condition on an entire family of kernels.
* Targeted survey of cone volumes, hidden measurement, exit measures, transport, energy minimization, dynamics under aggregation and subsequent reference trails. Some items accessible as preprints or previews. No priority claim.

## Fixed comparison

Take the 60/30/10 triangle. Launch uniform shares. Test direct outward motion, add divergence-free circulation tangent to all sides, break that condition with a position-dependent speed. Predict what can differ in the time, exit position, winner on matched launches, and cost. Use numerical integration without choosing the target face. Refine steps independently and check selected runs with adaptive integration. Require $10^{-6}$ absolute agreement for ordinary individual trajectories. Check the joint law with bins of the transformed time and position and uncertainty on paired disagreements. Include the two-port analytic limit and at least four ports. Keep misses. Reject any claim that endpoint statistics determine the actual path if a different motion can reproduce the same statistics.

## Search log

~~~text
uniform exit law simplex homothetic radial vector field Liouville conditional invariant measures first exit distribution flux time and point inverse
"simplex" random point radial projection uniform face distribution independence homothetic cone measure facets Dirichlet proportions barycentric exponential ray
hitting flux boundary distribution deterministic flow divergence conditionally invariant Liouville conditionally invariant measure escape open dynamical systems uniform escape exponential
Santaló formula reverse flow boundary time volume formula divergence flux parameterization transport nondivergence deterministic ODE exit
minimum kinetic energy vector field prescribed divergence and normal flux gradient field Hodge projection least action Neumann variational theorem
Born rule simplex measurement outward vector field uniform first hit hidden measurement Oliynyk Aerts conditional exit flow dynamics volume simplex
minimum kinetic action exiting boundary deterministic mass prescribed distribution exit time velocity least energy flow Benamou Brenier continuity equation
"simplex" first hit flow Born rule projection deterministic measurement simplex linear flow instability radial probability first hitting face
simplex LV replicator dynamics "reverse KL" natural gradient field p-x Fisher Shahshahani Kullback Leibler
"integration formula" "exit time" boundary transport regular fields divergence theorem invariant measure Arlotti Lods flow
site:arxiv.org integration formula transport equation exit times boundary measure invariant flow divergence Arlotti
site:arxiv.org "minimum kinetic energy" incompressible potential flow Kelvin theorem divergence free normal velocity same boundary
"Kelvin" minimum energy theorem kinetic energy flow normal velocity fluid irrotational
"Helmholtz-Hodge" orthogonal decomposition gradient divergence free boundary tangential minimum energy
site:arxiv.org cone volume measure polytopes normalized facets volume pyramid cone measure definition
site:arxiv.org Bode measurement simplex hidden variables Aerts membrane dynamics Born simplex geometry subdivision projection quantum measurement
"simplex" Markov equivariant natural vector fields under lumping aggregation merging coordinates two distributions replicator dynamics x-p unique
projectivity merging categories natural transformations simplex preserving coarse graining two input distributions convex combination linear pooling opinion aggregation marginalization McConway
coordinate independent aggregation of probability distributions marginalization property theorem linear opinion pool convex pooling uniqueness eventwise additivity
"lumping" dynamic consistency coarse graining linear opinion pools aggregation probability measures functional equation signed dynamics
~~~
