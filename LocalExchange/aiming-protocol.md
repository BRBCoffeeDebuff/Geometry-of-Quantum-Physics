# 67X · How much can an adaptive wave actually gain?

31 December 2026 UTC · [Source 9c54ce86](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9c54ce8612635913ab8905d637236f7d98ec9453) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Retain [67W's](heatchord.md) selected heat score, two isolated stores, eight physical phase choices and twelve launches. The previous calculation gave each wave the best sorted partial sums for all directions at once. Seek a rigorous upper and lower numerical bracket for the attainable worst exponential moment, allowing the wave to use all past settings, and a finite sample comparison for the same readout.

* [Yang, p. 7, convexity comparison of Bellman operators](https://arxiv.org/pdf/1810.03847#page=7), [JOTA](https://doi.org/10.1007/s10957-020-01747-1), bounds discretization by convex interpolation. [Lan and Shapiro, p. 18](https://arxiv.org/pdf/2303.15672#page=18), preprint version, discuss statistical bounds for multistage policies. Retain the standard dynamic programming and convexity methods. [65I](relaylimit-protocol.md) used sequential phase optimization for a different measurement. [67V](twolamps-protocol.md) and [67W](heatchord-protocol.md) cover loss, angular geometry, and the existing score. Search also included martingale transforms, option bounds, polygon controls and optical feedback. The specific numerical question is how to keep a bound valid for all continuous actions in this optical apparatus. No claim of priority.

## Before analysis

Keep $z=9.75$, $K=1$, $A=1.002$, $h=.998$, $\eta=.95$ and .001 each vacuum and pair. Use the original 11-hit and 12-hit contributions of 67W. Seek a guaranteed number of blocks below 49,778 (half the full-run benchmark) with conditional risks .001 and .05. Optimize analytically or numerically before any simulated comparison. Use the positive wave tilts .82, .90, 1, 1.1, 1.2 and 1.3. Use negative photon tilt magnitudes .40 through 1.00 in steps of .01 and mean cutoffs .000500 through .000950 in steps of .000001. Retain all failed comparisons and use conservative exponential risk bounds. Tilts and cutoff are choices of proof and design, no data fitting.

Check a one-step result by direct angle maximization. Compare a fixed direction, a discretized adaptive policy and [67W's](heatchord.md) envelope at the selected tilt. Use inward and outward rounding and refine the phase and state grids individually. Require a bracket width below 2% of the excess above one on the selected exponential moment, positive shifts bounded for all directions and numerical checks at $10^{-8}$ where exactly comparable. Check an intentionally leaked current choice. Simulate the chosen adaptive policy independently of the bound, five standard errors for a mean comparison, seed 67024. Report benefits on equal criteria and any additional calibration costs.

## Search log

~~~text
site:arxiv.org dynamic programming convex Bellman upper lower bound piecewise linear interpolation outer approximation state action space uncertain distributions worst case martingale options
site:arxiv.org sharp martingale inequalities Bellman convex functions predictable transform maximum expectation terminal tail adaptive independent sign
site:arxiv.org convex dynamic programming bounds numerical approximation piecewise linear interpolation convex state discretization stochastic optimal control
site:arxiv.org certified interpolation option pricing optimal uncertain volatility convexity Bellman dynamic programming discrete binomial martingale bounds worst case adaptive
site:arxiv.org quantum optical phase control adaptive policy maximize convex payoff finite outcomes fixed measurement steering inequalities martingale feedback classical optical power
site:arxiv.org "convex" "upper bounds" "interpolation" Bellman recurrence random walks maximum angles geometric optimal control optima outer polygon approximation
~~~
