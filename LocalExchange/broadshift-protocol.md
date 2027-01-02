# 85T · How dark can a continuous shift look under a density cap and a mean budget?

2 January 2027 UTC · [Source 7ac83a8f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7ac83a8fe34fb17bb961215ef1b61577da02c39c) · [Plan](../RESEARCH_PLAN.md)

## Scope

Use the calibrated full-turn test from [85S](whenturn.md). Require a nonnegative shift, probability density bounded by $D$ per shift unit, and mean at most $\mu$. Can we obtain the sharp lower bound on the dark probability and a simple conservative certificate that could be used with counting errors? Try removing each resource bound in turn.

## Prior results

* [Bobkov, Chistyakov & Götze, Theorems 1–2, pp. 1–2](https://sfb701.math.uni-bielefeld.de/preprints/sfb11052.pdf#page=1), [published](https://doi.org/10.1214/ECP.v17-2053), already bound characteristic-function modulus away from one with density and variance controls, and discuss quantiles without the second moment. Their general separation principle is prior. Here the phase origin and a single frequency are fixed, the law is one-sided, and an upper bound on its first moment is available.
* The [bathtub principle, Lieb and Loss, Analysis, Theorem 1.14](https://fs.namln.org/Lieb%2C%20Loss%2C%20Analysis.pdf#page=47) gives the fixed-mass threshold rule for a bounded density. We apply it to a penalized periodic function. The remaining task is to optimize with the mean bound, include noncompact support and provide a checkable finite-precision detector rule. Literature screen included Fourier separation, probability inequalities and constrained densities. Selected references only. No claim of originality of these methods.

## Tests

Primary design $\mu=4,D=.25$, admitting the broad fit from 85S if its peak is below that cap. Also check the same mean with caps .5, 1 and 2, and a low mean .25 with caps 2, 4 and 10. Reject infeasible assumptions before optimizing. Compare continuous threshold integration to a distinct piecewise-constant density optimization on successively refined grids (aim for agreement within .0001), verify a conservative dual floor without trusting an optimizer, and include a broken control. Report an unconditional rejection rule including reference drift, background, finite counts and a separate justification needed for the cap.

## Search log

~~~text
"density" "characteristic function" sharp upper bound bounded density finite first moment maximizer lattice Ushakov Rogozin
"characteristic functions" "bounded density" sharp inequalities variance absolute continuous upper bound characteristic function Fourier small ball Bobkov density
"sharp" "characteristic function" maximum fixed density finite mean lattice high concentration inequality uniform distributions
site:arxiv.org "bounded density" "characteristic function" Prokhorov Statulevičius finite variance gap Bobkov Chistyakov
site:arxiv.org maximum characteristic function bounded density and first moment nonnegative bathtub principle sharp bound Fourier coefficient
site:arxiv.org "bathtub principle" constrained optimization nonnegative densities fixed mean dual moments bound
"quantization" "continuous" Ramsey phase integer detuning "bounded density" distinguish number distributions sharp bounds phase concentration
"Fourier transform" "bounded density" variance optimal extremal comb convolution maximum modulus characteristic functions Statulevicius
site:arxiv.org moment optimization density upper bound indicators linear programming bathtub measure Lasserre
"sharp" "1-|f(t)|" density absolute continuous characteristic function Statulevičius moment bound Chistyakov
"bathtub principle" Lieb Loss theorem 1.14 integral minimization mass levels pdf
"Bounds for characteristic functions in terms" quantiles density Statulevicius inequality theorem 1.1
site:arxiv.org "Statulevičius" bounds on characteristic functions "bounded density" first absolute moment
site:arxiv.org measure optimization "bounded density" moment problem dual minimizing expected value constraints generalized bathtub principle
"bathtub principle" multiple constraints moment linear programming theorem linear combination density bound
"separation" "characteristic functions" finite first absolute moment bounded densities gap maximum Chistyakov Bobkov doi
~~~
