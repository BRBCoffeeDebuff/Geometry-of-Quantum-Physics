# 78V · How much can a calibration error change the best possible timing score?

1 January 2027 UTC · [Source 733f0cbf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/733f0cbfc33add88401112a115494e94fba012e0) · [Plan](../RESEARCH_PLAN.md)

## Question

Under [78U](uncutclock.md) seek a direct inequality between $B(x)$ and $B(y)$ for arbitrary real timing differences, using just $D=\sum |x_e-y_e|$. No common denominator should be needed. Test a linear bound with coefficient one. If it fails, preserve the failure. Try averaging all the decision functions by one short translation and using the exact fractional matching property on the interior of a time window. Distinguish a proof about the optimum from a uniform bound on the response at fixed rules.

## Prior work

* [Levine and Feizi, Theorem 1, Eq. 5](https://arxiv.org/pdf/2103.10834#page=3), [ICML 2021](https://proceedings.mlr.press/v139/levine21a.html), credit Lee et al. for the Lipschitz bound for uniform smoothing. The one-dimensional case is also the translation distance in [78R](twotimes.md). [78K](privaterows-protocol.md) records related Gaussian smoothing and physical optical controls. Here no actual noise is being added to an experiment. An average is a fractional schedule inside a mathematical bound.
* [78T](countends-protocol.md) and [78U](uncutclock-protocol.md) screen the maximum matching, deficiency and graph limit results. Searches included later smoothing certificates, control stability, graph limits and shift optimization. Indexed results and available open texts only. No priority claim for smoothing, the choice of smoothing width or the matching argument.

## Checks

Use the seven original settings with the 78P permutation and the two independent target times. Require the private pair differences to vanish. Use integral profiles first. Search all ternary public profiles against one-cell changes along each coordinate until a unit-slope counterexample is found, in increasing total profile size. Check at least 500 random profile pairs against the alternative inequality, with exact arithmetic where possible, and test a single nonzero displacement for sharpness. Check against 78T values independently. Verify an averaged schedule on a separate direct implementation and compare to the count at its perturbed profile. Test zero error, adverse changes in a small part of the waveform, and the broken control in which points of a fast alternating response are compared directly.

Use the irrational example of 78U at one and two irrational differences, and report the effect of .001 ps uncertainty in each difference. Compare enclosures with the earlier calculation, including a coarser mesh and a held-out finer mesh. Use integer brackets for radicals. Seed 78022. Numerical smoothing integrals should agree within $10^{-7}$ with a piecewise evaluation for the selected exactly aligned case. Allow .01 absolute error in 100,000 random draws. No additional prospective decision or change to the gate or hardware assumptions.

## Search log

~~~text
site:arxiv.org translation perturbation optimum measurable bipartite matching averaging mollifier stability optimal value graphings approximate matching interval cost
site:arxiv.org convolution smoothing shift integral continuity randomized decision total variation box kernel Lipschitz optimal control discontinuous bang bang delay
site:arxiv.org measurable optimization group shift response convex relaxation integrality matching threshold rounding bipartite submodular delay
site:arxiv.org measurable independent sets forbidden distances continuity Lipschitz density upper bound distance perturbation Bukh zooming
site:arxiv.org measurable matching graphing fractional cost measurable Hall graph limits approximation quantitative modulus of continuity translate
site:arxiv.org temporal networks clock offsets matching calibration stability graph shift energy integrals phase aliases delay smoothing 2025 2026
site:arxiv.org bounded variation translation inequalities L1 averaging rectangular kernel uniform shift probability total variation Lipschitz convolution
site:arxiv.org capacity matching continuous bipartite b matching measurable fractional coupling graphons approximation 2026
site:arxiv.org uniform perturbation stability Lipschitz robustness randomized smoothing distributions total variation sharp uniform ball robust certification
site:arxiv.org chattering lemma optimal controls state delay approximations smoothing costs Holder stability convex relaxation 2025 2026
site:arxiv.org uniform smoothing Lipschitz total variation exact adversarial certification theorem arbitrary norm uniform noise prediction distributions
site:arxiv.org "averaging" graphing bipartite perfect matching coloring equivariant measurable edge integrality hyperfinite amenable actions fractional instability
site:arxiv.org smooth shift graphings optimal control stability quantitative convergence graphings measurable partitions
site:arxiv.org translation stability distance graphs continuity independence ratio Lipschitz measurable linear programming forbidden distances tiling
site:arxiv.org clock calibration optimal control relaxation Hölder continuity total variation smoothing bang-bang translations
site:arxiv.org bipartite graph periodic cover extremal subgraph Hall fractional matching max dual submodularity deficiency translation perturbations
site:arxiv.org transportation Wasserstein convergence Kolmogorov metrics smoothing inequality square root sharp bound translations distance total variation density
"Improved, Deterministic Smoothing" theorem 1 Levine Feizi proceedings conference 2021
site:arxiv.org sharp Lipschitz smoothing arbitrary classifier uniform interval convolution total variation shifts certifiable noise measurement
site:arxiv.org optimal control time delay systems Lipschitz optimal value shift parameters Hölder boundary time dynamics quantitative stability
site:arxiv.org optimal matching cost dependence translations time graphs boundary windows fractional all width matching clocks
~~~
