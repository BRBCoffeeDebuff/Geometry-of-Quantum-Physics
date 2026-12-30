# A correlated phase average without a trusted blank

[Reader](blankscan.md) · [Checks](blankscan-check.md) · [Literature and protocol](blankscan-protocol.md)

Use [52P notation](signedbit-proof.md), now allowing every initial magnetic weight. In each irreducible block the path orders are $(n-b,b)$, $b=L,\ldots,L+N$ where $L=(n-N)/2$. Write $B(u)=\exp(iuQ_b)$ and $A=e^{i\phi}U(V)$. The measured score is the expectation of the Hermitian part of the averaged operator. The target projector $\Pi$ selects $N=2,n=2,b=0$ with all multiplicities. Write $w=\mathrm{tr}(\rho\Pi)$.

## Why correlated angles suffice

Two independent uniform turns on either side give $P_0 A P_0$, where $P_0$ projects on $b=0$. This is Fourier projection twice. Using the **same** angle gives instead
$$\frac1{2\pi}\int_0^{2\pi}B(u)AB(u)\,du=\sum_b P_{-b} A P_b.$$
The $b=0$ block obeys 52P. Every other surviving block pairs $b$ and $-b$, with no diagonal. Its Hermitian part has norm bounded by the larger absolute rotation entry between them. The indices differ by a nonzero even integer, and the absolute entries agree by transposition and sign symmetry of the real splitter. In each copy no other terms survive. Thus it suffices to bound **every** off-diagonal amplitude of nonzero even step by $9/16$. This includes coherent inputs. If both path orders were nonnegative, all these pairs would be absent immediately.

### Large spins

The same tensor decomposition as in [52P](signedbit-proof.md) gives
$$|d^j_{m'm}(\beta)|^2=\sum_{l=0}^N\bar c_l(m')c_l(m)P_l(2t-1),\qquad |c_l(m)|^2\le(2l+1)/(N+1),$$
where the $c_l$ are the coefficients of $|j,m\rangle\otimes\overline{|j,m\rangle}$ on each spin's zero-weight vector. Cauchy–Schwarz bounds $\sum_l|c_l(m')c_l(m)|$ by one. On $[.749,.751]$ the [same rational subdivision](signedbit-legendre.csv) bounds $1000|P_l|$ for $l=0,\ldots,9$ by
$$1000,\ 502,\ 267,\ 440,\ 297,\ 267,\ 330,\ 267,\ 267,\ 270.$$
For higher degrees use 267 by Bernstein. The excess over .267 times the dimension bounds sums to $3.795/(N+1)$. Hence for $N\ge80$ the squared amplitude is at most $.267+3.795/81<.314<(9/16)^2$.

### Small spins

For indices $0\le a<c\le N$ in the symmetric basis the entry at nominal transmission is
$$2^{-N}\sqrt{\binom Na/\binom Nc}\ [u^c]\,(\sqrt3-u)^{N-a}(1+\sqrt3u)^a.$$
This follows by rotating the two variables in the normalized monomial basis. Its square is rational. The norm of the derivative of a rotated basis vector with index $a$ is $\|J_y|j,j-a\rangle\|=\sqrt{[N(N+2)-(N-2a)^2]/8}$, by the two ladder coefficients. Bound the entry derivative by the **smaller** of the row and column norms, since the generator commutes with the rotation. Angle change is below .00232 radians by the derivative of $2\arccos\sqrt t$.

The [integer check](blankscan.py) rounds square roots up to a multiple of $10^{-12}$, using integer division and integer square root. The [maximum for each dimension](blankscan-data.csv) includes all 41,860 choices with $2\le N<80$ and positive even $c-a$. The largest upper endpoint is below .56137 for $N=8$, indices zero and two. No phase or reference adjustment increases the modulus. This proves the desired strict inequality.

The surviving blank competitor $N=4,n=-4,b=0$ attains $9/16$ at the nominal setting. Thus $2P_+-1\le(3/4)w+(9/16)(1-w)$ is still sharp. The calibrated version uses .751 and $.751^2$ as before, prior to averaging errors.

## Failures

1. Opposite rotations retain $b'=b$, so the shifted $(8,6)$ passes. A single-sided rotation retains $AP_0$, including coherences with the target. Within the ordinary spin-one block its Hermitian part has maximum $(1+.75)/2=.875$ in **score** by diagonalizing the symmetrized outer product. The maximizing vector has target weight .875, yet its bright rate .9375 exceeds the pure pair's .875.
2. For any finite menu of $U(2)$ commands multiply the target representation by $\det^h$ with positive integer $h$. The two orders each increase by $h$. By [torus recurrence](orderbit-proof.md) choose arbitrarily large $h$ making all the determinant powers approach one simultaneously. The target weight is then zero but the controls converge in operator norm on this copy. No fixed finite menu of these controlled transformations can give a uniform gap at finite precision, even with a fixed finite number of adaptive uses and the same ancillary operations, by telescoping the products. This does not forbid a separate measurement of the offset.
3. The same-sign average relies on the integer Fourier law. A common fractional shift on the [covering group](emptyarm-proof.md) evades that premise.
