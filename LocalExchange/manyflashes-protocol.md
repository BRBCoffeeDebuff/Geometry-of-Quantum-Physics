# 91J · How long does one phase clock need to distinguish many signals?

2 January 2027 UTC · [Source 3ccf2ba3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3ccf2ba3e5c09987e9732dff4c6fc30a0dc75b41) · [Plan](../RESEARCH_PLAN.md)

## Minimal target

Let one continuous clock supply phases $j\phi(t)$ for $j=0,\ldots,m-1$. Require $m$ mutually orthogonal one-photon modes sharing the same temporal intensity. In cycles of the **base** phase at its maximum angular rate, bound the common density by $1/A$. How short can the support window be? Permit stops, reversals and an arbitrary dark gap, while constraining the clock speed globally. Test the conjecture that $m$ equal flashes spaced $1/m$ cycle apart achieve the best time. Try to disprove it by concentrating illumination near favorable angles and letting the clock dwell there.

## Prior work and difference

* The unlimited-peak support gap is known. [Gilbert and Smyth, J. London Math. Soc. 62, 489–504, abstract](https://doi.org/10.1112/S0024610700001216) give the longest nonnegative arc for a zero-mean cosine polynomial. [Kozma and Oravecz, Real Analysis Exchange, Theorem 2 with N=1 and K=m−2](https://arxiv.org/pdf/math/0601021#page=2) give the corresponding general interval, [publication](https://doi.org/10.14321/realanalexch.28.2.0447). [Cantor et al., Theorem 2.2](https://arxiv.org/pdf/2503.19729#page=5), [publication](https://doi.org/10.1007/s40879-025-00870-5), discuss related zero gaps. See [31F](../Retention/menu-proof.md), [56B](../OpticalStates/beattime-protocol.md) and the short [89B polynomial proof](finitewait.md). Those tests allow arbitrary masses at isolated angles. The exact cancellation criterion and the regular polygon are prior work.
* [91I](fastphase.md) treats two signals. Here more than one moment must vanish. Classical orthogonal frequency signaling supplies the constant envelope comparator. The question is whether a cap **per second**, even while the phase can pause, changes the optimal answer for a given number of labels. A cap per unit phase would be a stricter assumption. Searches in quadrature, orthogonal signals, gap theorems and bounded moments cannot establish priority. I could verify the older journal abstract and accessible manuscripts, without a full citation index.

## Comparison set before numerical work

Use cyclic time units. Seek the exact shortest duration and an overlap inequality for shorter windows. Try an independent linear optimization over nonnegative amounts at each angle, charging time for traversal plus light beyond the normal amount collectable while moving at maximum speed. Permit atoms at grid points, vary phase span, refine separately, and include a stationary segment, a reversal or reset, two labels, and the delivery-limited case. Test label counts 2–6, hold out 7 at $A=.41$. Deterministic moment and finite-program tolerance $10^{-8}$. Seed 91010.

Choose a three-label illustration $A=.60$, total time .75, actual base phase span .75 centered on zero. Compare ordinary classical interference and one-photon interferometry between mode zero and a randomly selected other mode, with the sign of the output selected to test the derived obstruction. Use the normalized signed score with magnitude at most one, 20000 independent gates, one-sided risk .005, .025 maximum adverse systematic shift, and every launch in the denominator. Seek a contrast that all admissible signals must retain, with zero overlap by an independent reset as the broken comparison. This is a test of a restricted clock, common envelope and calibrated optics.

## Search log

~~~text
probability measure vanishing first n Fourier coefficients spectral gap circle length largest empty arc positive trigonometric quadrature Szego moments support bounded density extremal
site:arxiv.org trigonometric moments first Fourier coefficients vanish maximum gap nodes quadrature unit circle designs spectral measures arc equispaced density bounds
site:arxiv.org optimal clock orthogonal ticks minimum bandwidth Margolus Levitin large number mutually orthogonal states time signal speed limit packing equally spaced spectral weights
minimum pulse duration M-ary orthogonal FSK time limited constant envelope amplitude constrained peak to average spectra trigonometric moment problem optical communication
site:arxiv.org trigonometric quadrature upper density moments extremal arcs vanishing fourier coefficients characteristic function zeros equally spaced interval bounded density bang bang
trigonometric polynomials longest interval nonnegative zero mean maximal positivity interval Gilbert Sturm Hurwitz Kozma Oravecz polynomial first n harmonics
"Gilbert" "Smyth" trigonometric polynomials maximal positive interval generalized lower bounds bounded density orthogonal exponents Delsarte gap support phase circle
upper bounded trigonometric moment densities longest gaps vanishing fourier moments phase measure extremal functions characteristic function bounded density logarithmic Chebyshev Zygmund Markov
~~~
