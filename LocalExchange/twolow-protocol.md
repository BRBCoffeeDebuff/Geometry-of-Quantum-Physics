# 84J · Which two ports are nearest to sharing a transfer in a many-port sweep?

2 January 2027 UTC · [Source e2077e0c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e2077e0cafb29253ce98deda8ccaaf84c2785a09) · [Plan](../RESEARCH_PLAN.md)

## Originality and scope before the calculation

Return to [Note 12](../PhaseRouting/README.md), [the binary edge calculation](../PhaseRouting/FollowUp/edge.md) and [its certified constants](../PhaseRouting/FollowUp/boundary.md). Test a possible factor $p_i p_j$ in the small-gap statistics of the lowest two programmed frequencies. First separate the geometry of a close pair from the actual transfers. A second step must justify any replacement of the gap condition by measured deposits for more than two branches.

* [Oliynyk Eq. 4.10](https://arxiv.org/pdf/quant-ph/0504019#page=10) and [Kadri §§II, IV](https://arxiv.org/abs/2612.10051) supply the single selector or equivalent competition as credited [previously](../PhaseRouting/README.md). Treat it as given. The order of exponential arrivals is also the usual size-biased ordering.
* Particularly close prior math is Shekhovtsov, [ICML 2023, PMLR 202](https://proceedings.mlr.press/v202/shekhovtsov23a.html), [proof of Theorem 1, Eqs. (58)–(61)](https://proceedings.mlr.press/v202/shekhovtsov23a/shekhovtsov23a.pdf#page=16). Eq. (60) has the pair factor $p(x)p(j)/2$ from derivatives on Gumbel decision boundaries in the zero-temperature limit. The minimum of exponential clocks is related by a negative logarithm. Their observable is a gradient, with no fixed-total detuning transformation or dynamical transfer. Credit the pair factor mechanism to prior work.
* On the dynamics side, [Yatsenko, Guérin and Jauslin, Phys. Rev. A 70, 043402](https://doi.org/10.1103/PhysRevA.70.043402), [Eq. (51)](https://arxiv.org/pdf/quant-ph/0312080#page=7) give the two-state power-law scale. [Finite crossing model](https://doi.org/10.1103/PhysRevA.72.053404), [abstract](https://arxiv.org/abs/1010.1280) has a tilted level and parallel levels with constant finite-duration couplings. [Morris–Shore transformation for non-degenerate systems](https://doi.org/10.1103/PhysRevA.102.063113), [discussion of Eqs. (19)–(20)](https://arxiv.org/pdf/2009.11191#page=4) treats an effective Hamiltonian approximation. The required step here is uniform control of the low projection even when three or more levels approach, and conversion to an observable ensemble probability.
* Searches by physical name, order statistics, categorical limits and later citations used selected papers and abstracts. No exhaustive forward index or priority claim.

## First test registered

Take fixed $m\ge3$, the normalized simplex and the detuning of Note 12. Sort scores only in the geometry calculation. Compare the ordered gap and unordered close-pair frequencies with the size-biased top two and with two independent draws conditioned distinct. Try the 60/30/10 case and a four-port holdout with 50/25/15/10, also replace $p_i$ by $p_i^2$. Reduce a dimensionless frequency window from .04 to .0005. Use direct independent sphere draws, separate quadrature with absolute target $10^{-9}$, and the small-window limit. Flag any independent sample discrepancy above six marginal standard errors. Include the simultaneous three-way tail. Do not infer observed output statistics here.

## Search log

~~~text
site:arxiv.org multilevel star Landau Zener lowest swept central level nearly degenerate band population final small level spacing Demkov Osherov endpoint
site:arxiv.org "power-law" adiabatic pulse turn off near degeneracy multilevel dark states adiabatic switching Yatsenko Guérin Jauslin
site:arxiv.org multilevel population transfer nonadiabatic dynamics Morris Shore nearly degenerate lower levels parallel couplings STIRAP star
site:arxiv.org adiabatic evolution endpoint degenerate eigenvalues switching power law asymptotic probabilities near crossing ensemble disorder gap distribution
"near ties" "Dirichlet" exponential races runner up distribution smallest gap second minimum size biased categorical sampling
site:arxiv.org Gumbel-max nearly tied two classes near tie gradient temperature gap probability p_i p_j softmax asymptotic binary leading categorical variance
site:arxiv.org many state Landau Zener bow tie star small detuning final populations finite duration frequency chirped pulse simultaneous resonance adiabatic transfer
site:arxiv.org "p_i p_j" categorical "zero-temperature" gumbel softmax gradient Rao Blackwellized Shekhovtsov
site:arxiv.org "Gumbel" "ties" asymptotics categorical straight through top gap pair softmax tie probability product Gumbel tricks
site:arxiv.org Demkov Osherov degenerate levels finite duration coupling constant ramp chirp multiple parallel transitions Vasilev Vitanov
site:arxiv.org Morris Shore transformation near degenerate nondegenerate multilevel systems approximate block couplings Vitanov Zlatanov
"near-resonant quantum adiabatic dynamics" "lifting" Yatsenko Guérin pulse power law cites ramping 2025 population transfer endpoint
site:arxiv.org Dirichlet distribution ratio race smallest score random simplex second minimum size biased permutation hidden measurement quantum nearest race probabilities
site:arxiv.org Shekhovtsov zero temperature limit Gumbel Rao estimator categorical proof probabilities
site:arxiv.org Shekhovtsov simple gradient estimator categorical Gumbel Rao low temperature explicit formula probability
"near ties" "exponential race" "gap" two independent categorical draws different probability sampling distribution order statistics Plackett Luce
site:arxiv.org probability nearly tied top two Gumbel softmax order statistics gap limit Gumbel top 2 probability second place
"Cold Analysis" "Gumbel" Shekhovtsov zero-temperature limit Rao PMLR
"Gumbel-Rao" zero temperature analysis limit Alexander Shekhovtsov ICML categorical
site:proceedings.mlr.press gumbel softmax zero temperature estimator Rao Shekhovtsov
"gumbel" analytical "near ties" gradient limit straight through zero temperature categorical probability p_i p_j
~~~
