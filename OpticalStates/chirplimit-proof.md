# 40R · A cross phase cannot connect two finite-rank pair waves

[Reader](chirplimit.md) · [Screen](chirplimit-protocol.md) · [Checks](chirplimit-check.md)

## Precise claim

Take the outputs of [40O](fraction-proof.md), each with an empty state and an independent continuous positive angular frequency. Use dimensionless frequencies $x,y$ in units of $\Omega$ and total $E=x+y$. Energy is taken proportional to angular frequency with a common conversion factor. A fixed linear isometry $V$ takes an incident wave to the two outputs and intertwines their **spectral measures** of total energy. A separate power supply, conservation of the mean alone or a setting-dependent receiver would require a different argument. Use pure outgoing waves and the full tensor product, with no environmental trace.

Compare $f(E)$ and $e^{itE^2/2}f(E)$ for any real $t\ne0$. Physical quadratic spectral phase has coefficient $t/(2\Omega^2)$. Functional calculus multiplies the partial output by $e^{it(x+y)^2/2}$. The two local factors $e^{itx^2/2}$ and $e^{ity^2/2}$ do not affect rank. Thus the two partial waves, up to local unitaries, are $A(x,y)$ and $e^{itxy}A(x,y)$ in $L^2(\mathbb R_+^2)$. Their norms are equal. No dilation symmetry or duration assumption is required.

**Theorem.** If both joint output vectors have finite Schmidt rank, the partial sector has zero weight for these inputs. Conversely, in the single empty-state model any vector supported on the two axes has rank at most two. The two finite ranks need not be equal or known in advance.

## Proof by slices

Projection onto the two positive factors cannot increase rank. Suppose the projected $A$ is nonzero. Choose a bounded interval of $x$ on which it still has positive joint mass. If both ranks are finite there are fixed finite-dimensional spaces $U,W$ of functions on this interval such that for almost every $y$ the slice $A(\cdot,y)$ is in $U$ and $e^{ity(\cdot)}A(\cdot,y)$ is in $W$. This is immediate from finite sums of product functions and Fubini. Nonzero slices occur on a set of $y$ of positive measure.

For real $s$ form the Gram matrix of an orthonormal basis of $W$ and an orthonormal basis of $U$ multiplied by $e^{isx}$. The diagonal blocks are identities. Each cross entry is the Fourier transform of an integrable function on a bounded interval. The entries with either sign extend to entire functions of $s$, hence so does the determinant. It tends to one along the real axis as $|s|\to\infty$ by Riemann–Lebesgue. It therefore cannot vanish on a positive-measure set. But every nonzero slice gives an intersection of the two spaces at $s=ty$, forcing a zero there. Contradiction.

For separable auxiliary multiplicities with Lebesgue spectral representation, take one nonzero pair of component projections first. These local projections preserve the phase and finite-rank implications. A continuous label shared by both outputs instead of a tensor product is a different hypothesis. The conclusion for two pulses concerns their illuminated spectrum. For a scalar input of full support almost everywhere, the decomposable column then has zero partial component almost everywhere for **all** packets. Otherwise the response may be different elsewhere.

## Finite bounds and their physical meaning

Normalize a nonzero partial wave to one. Write $m_X(x)=\int|A(x,y)|^2dy$ and $m_Y$ similarly, and let $M_X,M_Y$ bound these probability densities. Let $P_t$ denote the purity of the first marginal after the cross phase. The square of the Hilbert–Schmidt norm of its reduced density is
$$
P_t=\iint\left|\int A(x,y)\overline{A(x',y)}e^{it(x-x')y}dy\right|^2 dx\,dx'.
$$
If the initial Schmidt rank is $r$, write $A(x,y)=\sum_{j=1}^r a_j(x)b_j(y)$ with orthonormal $b_j$. Cauchy–Schwarz in $j$ bounds the squared modulus by
$$
M_X\sum_j\left|\int b_j(y)\overline{A(x',y)}e^{it(x-x')y}dy\right|^2.
$$
Extend the outer $x$ integration to the whole line and use Plancherel for fixed $x'$. Integrating $x'$ then yields
$$
P_t\le \frac{2\pi M_X}{|t|}\sum_j\int |b_j(y)|^2m_Y(y)dy
\le \frac{2\pi r M_XM_Y}{|t|}.
$$
The density bounds justify the squared integrals by Tonelli. The expression is invariant under frequency-unit changes. This finite bound can be weak for small chirp or narrow spectra.

There is also a stable version. Retain the largest $r$ terms with omitted squared norm $\epsilon$. The truncated wave $B$ has both marginals bounded pointwise by those of $A$, by Schmidt orthogonality. Apply the preceding estimate to the subnormalized $B$. The trace norm of the difference of reduced states after phase is at most $2\sqrt\epsilon$ by expanding the two rank-one projectors and contracting the partial trace. Thus
$$
\sqrt{P_t}\le\sqrt{2\pi rM_X M_Y/|t|}+2\sqrt\epsilon .
$$
If a rank-$s$ approximation at the second phase captures weight $1-\eta$, then $(1-\eta)/\sqrt{s}\le\sqrt{P_t}$ by Cauchy–Schwarz on the reduced eigenvalues. This gives a necessary condition without any spectral phase fit. A finite set of measured bin heights alone does **not** bound the continuum density maxima. One needs a calibrated regularity or source model, or a different comparison.

Even without rank or density assumptions, $P_t\to0$ as $|t|\to\infty$ for every normalized ordinary pair wave. For almost every $x\ne x'$ the inner transform tends to zero by integrability. Its squared modulus is dominated by $m_X(x)m_X(x')$. Dominated convergence suffices. A fixed upper bound on effective modes for **arbitrarily large** chirps thus excludes partial transfer as well. Unlimited chirp may demand unlimited pulse duration. This argument does not give a uniform rate for all inputs.

## Ways the premise can fail

* A single input can have rank one with complete conversion into a pair. A response can also compensate one quadratic phase in advance. A linear delay multiplies two local phases and never tests the theorem.
* On lattices $x=x_0+n\Delta$, $y=y_0+m\Delta$ with $t\Delta^2=2\pi$, the $nm$ phase vanishes modulo a turn. The remaining factors are local. A rank-one product stays rank one. This applies to an actual discrete spectrum or to a misleading simulation grid.
* Two ports, a bounded frequency interval, small chirp and a finite list of readout bins are all compatible with infinite exact rank. A product wave on a compact rectangle already furnishes such an example after chirp. Finite accuracy permits truncation of every normalizable pure vector. Mixed sources can have low marginal purity without entanglement.
* An axis superposition can have any relative norm consistent with total conservation. The result does not fix those norms or turn the superposition into one exclusive event. Nor does it force an incident action value. The cross phase is ordinary quantum kinematics.
