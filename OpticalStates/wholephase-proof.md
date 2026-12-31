# An exact finite phase limit with independent planar responses

[Reader](wholephase.md) · [Screen and protocol](wholephase-protocol.md) · [Checks](wholephase-check.md)

## The result and the assumptions

Take $n\ge1$ receivers. An input phase $t$ is uniform over the circle or a regular grid of at least $n+2$ values. For a common analyzer angle $\phi$ each receiver gives a sign. Assume the following.

1. At each input there is a joint law of complex arrows $z_j$ in the unit disk fixed before the dial choice. The signs are independent given the instructions, with means $\operatorname{Re}(z_j e^{-i\phi})$. Allow arbitrary correlations in the instructions and different laws for different inputs.
2. For every fixed dial, measured sign-product moments on each subset are affine functions of $(\cos t,\sin t)$ on the input set. This holds for every fixed measurement on a fixed quantum channel fed one state $(|0\rangle+e^{it}|1\rangle)/\sqrt2$. The reference, apparatus and ancillas must have no other access to $t$. Affineness is imposed on observed statistics only.

Let $R$ be the mean of a uniformly chosen sign when the analyzer is aligned to the input, averaged over $t$. Then

$$
R\le r_n=\frac{1}{2\cos(\pi/(n+2))}.
$$

Equality is attained by a deterministic quantum channel whose outputs on all pure equatorial inputs are fully separable. It follows that this is also the largest average contrast with that separability constraint. The channel works with independently set dials, arbitrary local measurements and any equatorial input phase. The upper bound needs only the common dial. One can interpolate each product moment with $2n+1$ equally spaced analyzer settings.

## The bound using only measured harmonics and the response hypothesis

Randomize each disk arrow independently to one of the two antipodal unit arrows on its line, preserving its mean. A zero arrow can use any fair opposite pair. Conditional product probabilities are unchanged. Use unit arrows henceforth.

For a subset $S$ of size $k$, the coefficient of $e^{-ik\phi}$ in its sign-product expectation is $2^{-k}E[\prod_{j\in S}z_j\mid t]$. This follows by choosing the negative-frequency term in every real projection. The coefficient is affine in the source quadratures by assumption 2. Consequently the following averages over settings and instructions obey

$$
b_k=E\left[e^{-ikt}\binom nk^{-1}\sum_{|S|=k}\prod_{j\in S}z_j\right],\qquad
b_0=1,\qquad \operatorname{Re} b_1=R,\qquad b_2=\cdots=b_n=0 .
$$

For $2\le k\le n$ the three source exponents have nonzero magnitudes $k-1,k,k+1$, all below the grid size. This is exactly where the size condition enters. There is no assumption about how the hidden law varies with $t$.

Independently permute the receivers uniformly. Form $W_0=1$ and $W_j=\prod_{l=1}^j(z_{\pi(l)}e^{-it})$. For $i<j$, cancellation of the first $i$ unit factors gives $E[\overline W_i W_j]=b_{j-i}$, since the remaining indices are a uniform subset. This step permits different arrows at every receiver. It avoids replacing a general hidden law by a common angle without proof.

Use any real coefficients $s_0,\ldots,s_n$. Positivity of a squared length gives

$$
0\le E\left|\sum_{j=0}^n(-1)^j s_j W_j\right|^2
=\sum_j s_j^2-2R\sum_{j=0}^{n-1}s_js_{j+1}.
$$

Write $\theta=\pi/(n+2)$ and $s_j=\sin((j+1)\theta)$ with $s_{-1}=s_{n+1}=0$. The recurrence $s_{j-1}+s_{j+1}=2\cos\theta\,s_j$ gives the bound. This vector maximizes the adjacent-product sum at fixed norm because the tridiagonal adjacency matrix has eigenvectors with angles $l\theta$ and eigenvalues $2\cos(l\theta)$ for $1\le l\le n+1$. These are precisely the [earlier pulse coefficients](from-a-push-to-a-count.md) for $n+1$ slots. If their minimum leakage is $\ell$, then $r_n=1/[2(1-2\ell)]$.

If affineness is approximate, keep the discarded terms. With $A_k=\sum_{j=0}^{n-k}s_js_{j+k}$ the directly corrected inequality is

$$R\le r_n+\sum_{k=2}^n(-1)^k\frac{A_k}{A_1}\operatorname{Re} b_k .$$

Individual $b_k$ are accessible by the common-dial Fourier calculation. The factor $2^k$ can make high orders costly. Small deviations must be propagated through this expression before using the ideal limit.

## A shared-angle law at equality

Set $L=n+2$, $r=r_n$. Let the shared direction be $t+\alpha_j$ with

$$
\alpha_j=\pi+(2j+1)\pi/L,\qquad
w_j=(1+2r\cos\alpha_j)/L,\qquad j=0,\ldots,L-1.
$$

The closest grid points to $\pi$ in circular distance lie at $\pi\pm\pi/L$, so all weights are nonnegative and two vanish. The sum is one by roots of unity. The moments $\sum_j w_j e^{ik\alpha_j}$ are $1,r,0,\ldots,0$ through order $n$. The grid has no alias at $k+1\le n+1$. Thus the mixture of product states

$$\sigma_t=\sum_j w_j \rho_{t+\alpha_j}^{\otimes n},\qquad
\rho_\xi=|\psi_\xi\rangle\langle\psi_\xi|,\quad |\psi_\xi\rangle=(|0\rangle+e^{i\xi}|1\rangle)/\sqrt2$$

has the desired means. In the normalized symmetric basis $D_k$ of strings with $k$ ones, put $B_k=2^{-n}\binom nk$. The diagonal entries of $\sigma_t$ are $B_k$. Entries in row $k+1$, column $k$ are $r\sqrt{B_kB_{k+1}}e^{it}$, with conjugates above. All others vanish. This explicitly verifies affineness of every probability. Simply giving the apparatus the input label to prepare this mixture would change the problem.

## Make the state without reading the label

Let $p_k=r s_{k+1}/s_k$ for $0\le k\le n$. The recurrence gives $1-p_k=r s_{k-1}/s_k$, hence $p_0=1$, $p_n=0$, $0\le p_k\le1$, $p_{n-k}=1-p_k$, and $p_k(1-p_{k+1})=r^2$. Use $n$ Kraus operators

$$
K_k|0\rangle=\sqrt{2B_k p_k}\,D_k,\qquad
K_k|1\rangle=\sqrt{2B_{k+1}(1-p_{k+1})}\,D_{k+1},
\qquad 0\le k<n .
$$

The two columns are orthogonal within each operator. Symmetry of the binomial weights and of $p$ gives $\sum B_kp_k=1/2$, so $\sum K_k^\dagger K_k=I$. The output on $\rho_t$ has exactly the diagonal and off-diagonal entries above. This proves complete positivity, normalization and equality with the product-state mixture for the entire equator. The proof includes $n=1$, the identity channel. For $n=2$ it recovers the known separable optimum and for $n=3$ gives $(\sqrt5-1)/2<5/8$.

A dilation can store the Kraus index in an environment of dimension $n$. For dual-rail optical qubits with equal frequency, providing the other $n-1$ carriers costs $(n-1)\hbar\omega$ of input energy beyond the first photon, before accounting for control work. This mathematical channel is not a proposed passive optical network.

## What is and is not simplified

If the hidden laws themselves also preserve all source mixture identities on the continuous equator, their densities with respect to the central law have form $1+b\cdot e_t$, $|b|\le1$. This follows by affine extension to the disk, using the center and two opposing pairs of basis directions, with positivity on a countable dense set. The mean matched projection is at most $1/2$ by quadrature averaging, as for [measurement and preparation](phaseprice-proof.md). Our finite shared-angle recipe does not have this property. The actual channel has it at the level of observable probabilities.

For finite $n$, $r_n$ exceeds $1/2$ by $\pi^2/[4(n+2)^2]+O((n+2)^{-4})$. The independent responses still assume a binary readout. The result explains a restriction on phase distribution under composition. The common path matrix alone explains neither a detector's quantized action nor a new physical geometry of spacetime.
