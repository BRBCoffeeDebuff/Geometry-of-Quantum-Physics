# 49M · Choice of basis and radius before the numerical test

[Protocol](darkcube-protocol.md) · [Base](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/06a2516) · 30 December 2026 UTC

The tangent polynomial of the dark event has Hessian eigenvalues $12,18\pm2\sqrt{33}$ before normalization. It has an isolated minimum, suggesting a three-axis dyadic subdivision. Use the centered quadratic cardinal B-spline instead of high-degree tensor Bernstein coefficients to limit the number of nonzero products needed at a query. Polynomial reproduction by splines is classical, see [Sablonnière, Sec. 4 examples](https://arxiv.org/pdf/math/0405033#page=9), survey preprint, and the [published Bernstein background](https://doi.org/10.1016/j.cma.2014.07.014). The short quadratic identity will be verified by expansion. [Werner and Wolf](https://arxiv.org/abs/quant-ph/0102024), [published](https://doi.org/10.1103/PhysRevA.64.032112), treat full correlation inequalities for two observables at each site. We need all marginals and continuously many choices, with a zero forcing one-sided probability budgets.

Choose outer half-angle tangent radius $R=10^{-4}$ and restrict all three coordinates to $[-2R/3,2R/3]$. Use spacing $r/12$ at scale $r$. There are at most $3\times22\times27^2=48114$ retained products per scale. A numerator coefficient below $60r^2$ needs less than .00023 total probability at the first scale. Give scale $j$ probability $.001/((j+1)(j+2))$ for the triple responses and six times that much for corrections preserving the pair and single marginals. Check all seven rows separately. The known center probabilities have positive slack of at least $1/32$ except for three minus signs.

The proposed construction must use one law for all settings, no discarded outcomes. Include independent loss, a fixed finite truncation and a test that the third dial makes a difference. No claim of largest radius or priority.

### Further queries

~~~text
12 site:arxiv.org cardinal cubic B spline quasi interpolation second moment h squared 1/6 reproduce quadratic Marsden identity uniform lattice B-splines
13 site:arxiv.org positive B spline coefficients uniform cubic polynomials Marsden identity quasi-interpolants polynomial reproduction univariate sampling
14 site:arxiv.org local hidden variable multiple parties full correlations without marginals parity product model Bell local completion uniform marginals
15 site:arxiv.org "quadratic" B-splines "1/4" Marsden identity uniform knots coefficients x2 B-splines partition unity
16 site:arxiv.org product parity distribution full correlation Bell inequalities preserving marginals binary output arbitrary number settings locality replacement Bell Mermin Werner Wolf full correlations
~~~
