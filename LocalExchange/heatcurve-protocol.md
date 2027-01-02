# 90M · How low must the heat threshold be for convex silence?

2 January 2027 UTC · [Source 20575c6c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/20575c6cecb8331dfd039f98f086bf0c23604196) · [Plan](../RESEARCH_PLAN.md)

## Does a saturating response always destroy the geometric test?

First use the fast-layer and negligible-cooling limit of [90L](hotlayer.md). For $n$ equal, internally flat intervals and complex amplitudes $z_j$ in units of the square root of the saturation power, the normalized heat is $F(z)=\sum |z_j|^2/(1+|z_j|^2)$. Find the exact $H$ for which $\{F\le H\}$ is convex for every input. Check the distinction between convex heat and a convex silent region. Separate this limit from finite recovery and from unrestricted time resolution.

* [Weber and Reissig, SIAM J. Control Optim. 52 (2014), Thm. 3.1 and assumption H1](https://doi.org/10.1137/130945983), [public version pp. 4–5](https://arxiv.org/pdf/1311.4989#page=4) give a necessary and sufficient boundary curvature condition for one smooth regular inequality with a closed, connected feasible set. This is the general theorem we apply. It is prior work.
* [Barron, CVPR 2019, manuscript Eq. (6)](https://arxiv.org/pdf/1701.03077#page=2) gives exactly this saturating summand after rescaling as the Geman–McClure loss. [90L](hotlayer-protocol.md) supplies the optical relation and references. Searches included additive quasiconvexity, economic utility, nonconvex penalties, sublevel curvature and saturable heating. No exact threshold for the specified sum was identified in accessible sources. No priority claim.

## Attempt to disprove

Candidate universal nontrivial boundary $H=1/2$ for $n\ge2$. Check the tangent Hessian, two-interval witnesses immediately above the boundary, high thresholds and the one-interval exceptions. Compare a direct heat computation on chords against a numerical projection to the tangent space in real coordinates. Compare powers that preserve a fixed physical heat trip level as the time grid is refined. Hold back 17 intervals and a complex phase perturbation. Use seed 90013, tolerance $10^{-9}$. Check a finite relaxation counterexample to extrapolating the static result. For an illustrative calibration set $H=1$, consider the endpoint fields $(r,0),(0,r)$ and their coherent average. Use $r=3$ and compare with $r=1$. Require margin 0.05 on the ideal example. No claim that loss of convexity necessarily violates a particular observed count inequality.

## Search log

~~~text
"Geman-McClure" penalty "convex" sublevel sets sum quasiconvexity continuous l0 saturating rational function separable Hessian
"quasiconvexity" "Geman-McClure" sum separable functions convex level set x^2/(1+x^2) bounded penalty quasiconvex sparse continuous approximation separable function
"separable functions" quasiconvexity convex sublevel sets sum of univariate functions hessian condition necessary sufficient Arrow Enthoven quasiconvex sum Diewert Crouzeix
"convexity" "saturation" threshold energy nonlinear absorber x^2/(1+x^2) convex level surfaces intensity saturating sum of functions Orlicz balls nonconvex radius
"quasiconvex" "additively separable functions" theorem concave functions local convexity strict convexity separable sums Crouzeix Debreu Koopmans
sublevel sets Geman McClure function rational penalty sparsity robust estimation graduating nonconvexity threshold convex region partition of unity quasi convex
site:arxiv.org Geman McClure "convex" x^2/(x^2+1) inflection robust cost initializations radius convexity saturating penalty additive
site:arxiv.org convex sublevel sets sums separable quasiconvex functions negative inverse second derivative sum hessian Debreu convexity criterion additive smooth separable utilities
site:arxiv.org "Geman-McClure" "quasiconvex" objective function sublevel set condition inlier threshold robust estimation
"Geman-McClure" "inflection" robust 1/√3 Geman McClure loss convexity curvature robust estimation Barron
"quasiconvexity of sums" convexity index functions separable Crouzeix Marusciak generalized means quasi convex sums Debreu Geman McClure
"quasiconvexity" additively separable functions negative Hessian criterion Crouzeix Lindberg necessary sufficient conditions aggregate functions convex sublevel sets
site:link.springer.com "Additively decomposed quasiconvex functions" convexity index abstract Crouzeix
site:arxiv.org "Geman-McClure" loss scale squared cost function bounded Barron general adaptive loss 2019 2017
Classical and strong convexity of sublevel sets application to attainable sets SIAM journal Reissig Weber theorem DOI
~~~
