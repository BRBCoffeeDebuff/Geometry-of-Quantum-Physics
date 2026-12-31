# 60G · Is the earliest finisher ahead at every earlier stop?

31 December 2026 UTC · [Source 5171a1bb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5171a1bbbf0a77991433921173aafe119bfc0186) · [Plan](../RESEARCH_PLAN.md)

## Narrow question

[60E](fastest.md) fixes $\sin^{2n}(Wt/(2n))$ for reaching the top band of a device achieving the earliest complete crossing. [60F](early.md) proves this is the early probability ceiling for two steps. Test the same statement at three steps and higher. Compare all finite time-independent contacts with the same exchange cap and occupied bandwidth at most $W$. If the extension fails, give an exact optimization over frequency instead.

## Literature checkpoint

- [Szigeti et al., Proposition 1 and Eq. 12](https://arxiv.org/pdf/1905.03914#page=3), [PRA 100, 062320](https://doi.org/10.1103/PhysRevA.100.062320), give the short-time power via shortest paths. [Martinez-Azcona et al. Eq. 4](https://arxiv.org/pdf/2610.03883#page=2) use the product of hoppings. Those precedents motivate varying the product at fixed width. See [60E](fastest-protocol.md) for the endpoint benchmark.
- [Liesen and Tichý, Theorem 1.1](https://arxiv.org/pdf/1310.5880#page=2), [ETNA 41, 159–166](https://etna.ricam.oeaw.ac.at/volumes/2011-2020/vol41/abstract.php?pages=159-166), establish equality of the two approximation objectives for normal matrices, with earlier sources there. [Faber, Liesen and Tichý](https://arxiv.org/abs/2506.09687) revisit broader spectral norm problems. [Dette and Titoff, Theorems 2.1–2.2](https://doi.org/10.1214/08-AOS635) connect discrimination design with best uniform approximation. [Dette, Melas and Shpilev, Theorem 3.1 and Eq. 3.6](https://arxiv.org/pdf/1205.6283#page=6), [Annals of Statistics](https://doi.org/10.1214/11-AOS956), use Chebyshev extrema in real polynomial discrimination. Credit these methods as prior work.
- Compare the resulting attainable contact with the fastest complete crossing. We use complex exponentials, a physical step constraint and a family of all possible spectra on an interval. No claim of priority. Only accessible indexed work was checked.

## Decisive comparisons

Use three steps and normalized half-width time $\theta=Wt/2=\pi$ as primary. Try a Chebyshev extremal launch spectrum against equally spaced binomial weights. Require legal nearest-step contacts at the same width and a strict positive difference above $10^{-9}$ to refute the extension. Check the first nonzero time coefficient analytically and by matrix propagation, two steps as a control, distances four and six held out, two grid sizes, and a rescaled-width confound. Verify by a distinct method and retain all cases. Quantify an accessible early fraction test.

## Search log

~~~text
site:arxiv.org sharp quantum state transfer probability early time spectral bandwidth optimal graph distance n Chebyshev nodes perfect state transfer spin chain short time maximum endpoint
site:arxiv.org Jacobi matrix maximize product off diagonal coefficients spectrum interval Chebyshev polynomials logarithmic capacity extremal measures short time graph transfer
site:arxiv.org best uniform approximation worst case L2 measure extremal approximation minimax Sion Krylov spectral weighted polynomials Arnoldi minimax theorem Greenbaum
site:arxiv.org minimax equality worst case ideal Arnoldi normal matrices polynomial approximation orthogonal weights spectrum max min equality Liesen Faber Tichy
site:arxiv.org Chebyshev optimal propagation quantum walks short-time fastest path perfect transfer Krawtchouk chain early transfer asymptotic
site:arxiv.org T-optimal discrimination polynomial regression degree n extremal design Chebyshev points best uniform approximation support weights Dette Studden Atkinson
Liesen Tichy max-min and min-max approximation normal matrices revisited published DOI complex theorem
site:arxiv.org time optimal design T-optimal discriminating regression models best approximation Dette Titoff 2009 Theorem 2.1 variance uniform
~~~
