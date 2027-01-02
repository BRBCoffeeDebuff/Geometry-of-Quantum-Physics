# 60M · How to test many meters with a few settings

[Index](README.md) · [Prior work and test design](bases-protocol.md) · [Program](bases.py) · [Data](bases-data.csv) · [Bosonic checks](bases-tests.csv) · [Replay](README.md#replay)

At a three-port interferometer, use four different ways to mix the inputs. Choose them so that a wave directed to one definite port in one arrangement would divide equally if analyzed in any of the other three. Give each arrangement equal chance **after** the prediction. Then at least half the mean squared departure from a common meter scale must show up as prediction error. The number of possible recorded excitations can be infinite.

![Calibration gap for several mode counts and errors in the three-mode settings](bases.png)

## The exact test from a few optical overlaps

Keep [60L](prism.md), now with $m\ge2$ equal-frequency modes, matched product geometric occupation weights, arbitrary conditional preparations with that average, passive mixtures, and independent stationary local readings. Each setting $U$ specifies an ordered orthonormal basis of output directions $u_i$ in the one-particle input space. For independent $U,V$ form two real matrices

$$
(G_k)_{ij}=\mathbb E\,|\langle u_i,v_j\rangle|^{2k},\qquad k=1,2 .
$$

The largest universally valid $\gamma$ in $\mathbb E[(Y-x)^2]\ge\gamma D_{\rm cal}$ is

$$
1-\max\left\{\lambda_{\max}(G_1|_{\mathbf1^\perp}),\ \lambda_{\max}(G_2)\right\}.
$$

The **best over controls** is $(m-1)/(m+1)$. Equality holds exactly when the pooled directions, with each basis weighted by its selection probability and each direction equally within its basis, reproduce the uniform second moment of rank-one projectors. Such a distribution is called a complex projective 2-design. Haar-random bases suffice. Among finite implementations at least $m+1$ settings are necessary. With exactly that many, they must be equiprobable and mutually unbiased. This last design criterion is [established mathematics](bases-protocol.md).

### Proof

Expand each centered local reading in the same orthonormal number polynomials as in 60L. The two-direction correlation there applies in any number of modes by restricting to their span and using the matched thermal product's unitary invariance. For coefficient vector $c$ in degree $k$, the retained squared norm of the averaged conjugation is $c^\mathsf{T}G_kc$ and the input norm squared is $c^\mathsf{T}c$. Each $G_k$ is a Gram matrix of the averaged tensor powers of the row projectors. The common slope is the all-ones vector in degree one, and $G_1$ preserves it. All $G_k$ for $k\ge2$ have nonnegative entries bounded by $G_2$ entrywise, so testing the absolute values of a unit vector bounds their largest eigenvalues by that of $G_2$. The same eigenbasis forecasts and sharp meters as in 60L attain the extreme directions. For unbounded signed scores one can also truncate in the mean-square norm and add offsets to get nonnegative scores approaching the same ratio.

Let $\Pi_u=|u\rangle\langle u|$ and $D=\mathbb E_U\sum_i\Pi_{u_i}^{\otimes2}/m$. It has trace one on the symmetric square of dimension $m(m+1)/2$. Consequently

$$
\lambda_{\max}(G_2)\ge\frac{\mathbf1^\mathsf{T}G_2\mathbf1}{m}
=m\,\mathrm{Tr}(D^2)\ge\frac{2}{m+1}.
$$

Equality of the last bound requires $D$ proportional to the symmetric projector. Conversely this condition makes every row sum of $G_2$ equal $2/(m+1)$. It also controls the linear errors. For any traceless Hermitian $Z$ of unit Frobenius norm,

$$
\mathbb E_U\sum_i (\mathrm{Tr}(Z\Pi_{u_i}))^2=1/(m+1)
$$

by contraction with $Z\otimes Z$. For a centered unit vector $c$, the matrix $\sum_i c_i\mathbb E\Pi_{u_i}$ is traceless. Pair it with $Z$ and use Cauchy–Schwarz. Its squared norm, $c^\mathsf{T}G_1 c$, is at most $1/(m+1)$. This proves sufficiency for the full calibration problem, including all orders, without assuming that a finite design reproduces higher optical moments.

### Limited choices

For setting weights $w_a$ put $b=\sum_a w_a^2$. Comparing an arrangement with itself gives the identity overlap matrix. Between two different bases each row of squared overlaps sums to one, so its sum of squares is at least $1/m$. Testing $\mathbf1$ in $G_2$ gives

$$
\gamma\le (1-b)(1-1/m).
$$

Mutually unbiased choices attain this. Their $G_1$ is $bI+(1-b)\mathbf1\mathbf1^\mathsf T/m$, and $G_2$ has constant row sum $b+(1-b)/m$. For $r$ such choices equal weights are optimal, $b=1/r$. This also proves the stated $m+1$ lower bound and equality conditions. Existence of a complete set in every dimension is not assumed.

## Test and controls

For an odd prime $m$ take the identity together with the $m$ arrays with entries $\exp(2\pi i(ak^2+jk)/m)/\sqrt m$ for row $j$, column $k$ and setting $a=0,\ldots,m-1$. Row orthogonality follows by summing a geometric series. Across different arrays, square the magnitude of the quadratic sum and group pairs by their difference. Every nonzero difference gives a nonconstant linear phase and cancels, leaving squared overlap $1/m$. For two modes use the three axes in 60L.

The [setting table](bases-data.csv) checks two, three, five and seven modes through degree six, including the frame potential computed separately. In three modes uneven weights give 0.46667, a repeated basis 0.41667 and a 0.37-radian phase defect 0.49265, against the ideal 0.5. [Direct bosonic propagation](bases-tests.csv) constructs every output by applying creation operators, summing geometric sectors through 11 at $z=0.02$. A normalized common quadratic error gives loss 0.5 within $4\,10^{-14}$, with less than $4\,10^{-13}$ missing second moment. No numerical cutoff enters the proof.

To implement the three-mode check, determine all pairwise basis overlaps optically, bound losses, mode mismatch and choice leakage independently, and use the two matrices with calibration uncertainty propagated to their largest eigenvalues. For example subtract a certified operator-norm error from the inferred gap. With gap at least 0.48, scores and prediction in $[0,1]$, 50,000 independent trials, total upward systematic correction 0.001 and observed average loss below 0.003, the one-sided 99% upper loss is below $0.003+0.001+\sqrt{\log(100)/100000}<0.012$. Reject $D_{\rm cal}\ge0.025$ on these conditions. Assign misses worst loss. This calibrates the specified bounded score. For unbounded readings control the tails separately. Ordinary wave propagation is enough to characterize the settings. The proof still takes the occupation structure as input.
