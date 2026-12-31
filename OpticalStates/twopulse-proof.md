# A sharp independent-pair test for each available clock width

[Reader](twopulse.md) · [Checks](twopulse-check.md) · [Literature and protocol](twopulse-protocol.md)

### Experiment and result

Use the [53P nine-tone table](gateclock-target.csv), writing $p_i$ for the sum of squared integer amplitudes at frequency $i$ in both paths, divided by their **common** total $Z$. Each independent single excitation has state $\rho$ with these frequency masses. Let $d$ be the maximum length of an initially coherent consecutive-energy window as in [53P](gateclock-proof.md). After tracing out the drive, frequencies separated by at least $d$ have vanishing off-diagonal blocks.

At a balanced splitter exchange the two incident beams, matching every internal mode, and score one excitation in each exit regardless of internal label. For a pure pair $u,v$ the coincidence tensor is $(u\otimes v-v\otimes u)/2$. Squaring and averaging gives the established [swap formula](twopulse-protocol.md) $P_{\rm coin}=(1-\operatorname{Tr}\rho^2)/2$ for identical independent inputs. No absolute timing gate is needed. Distinct independent inputs give overlap $\operatorname{Tr}\rho\sigma$, bounded by the mean of their purities.

For **these frequency masses**, simultaneously for $1\le d\le9$,
$$
\max\operatorname{Tr}\rho^2=
\max_{\text{partition into consecutive blocks of length at most }d}
\ \sum_B\left(\sum_{i\in B}p_i\right)^2. \tag{1}
$$
Each partition is achievable by keeping the given optical amplitudes pure within each block and mixing the resulting subnormalized states. They are orthogonal across blocks, and the [energy-conserving realization](gateclock-proof.md) applies. The maximum on the right is computed by trying every possible last block and solving the shorter prefix recursively. The upper bound is a finite rational certificate, described below. This is **not** a proof of (1) for every spectrum.

### Relaxation by vector overlaps

Factor $\rho$ as a Gram matrix of vectors $v_{ia}$ indexed by frequency and internal label. At frequency $i$ let
$$G_i=\sum_a |v_{ia}\rangle\langle v_{ia}|/p_i.$$
It has trace one and orthogonal support to $G_j$ whenever $|i-j|\ge d$. Thus
$$\operatorname{Tr}\rho^2\le \sum_i p_i^2+2\sum_{0<j-i<d}p_i p_j z_{ij},\qquad z_{ij}=\operatorname{Tr}G_iG_j.$$
To prove linear constraints on off-diagonal $z$, sample independent unit eigenvectors of $G_i$ according to their eigenvalues. It suffices to prove them for $z_{ij}=|\langle u_i,u_j\rangle|^2$, then average. Set $z_{ii}=1$ in the constraints. Zero masses can be omitted or represented by fresh orthogonal directions. Always $0\le z_{ij}\le1$. For $i<j<k$ with $k-i\ge d$, $z_{ij}+z_{jk}\le1$ by orthogonality at the ends. This relaxation alone is loose for widths 4 and 6.

### Extra inequality for the two loose cases

Let $a=4-d/2,\ b=8-a$ and take $0\le i<a$, $j=8-i$, $k=i+d$, $\ell=8-k$. Write $c=u_4$, $A=z_{a4}, B=z_{4b}$ and $r=1-A-B\ge0$. Put $X=z_{ia},Y=z_{bj}$. Then
$$X+Y+2(A+B+z_{4k}+z_{\ell4})\le7.$$
To see this, decompose $c$ along the two orthogonal vectors $u_a,u_b$ and a residual of squared norm $r$. The vector $u_i$ is orthogonal to $u_b$ and $u_k$, so
$$\sqrt{XA}\le\sqrt{1-z_{4k}}+\sqrt{(1-X)r}.$$
The right endpoint similarly bounds $\sqrt{YB}$ using $\ell$. The case $s=X+Y-1\le0$ is immediate. Otherwise $XA+YB\ge s(1-r)$. Squaring with $(u+v)^2\le2(u^2+v^2)$ and adding gives
$$s(1-r)\le2(2-z_{4k}-z_{\ell4})+2(1-s)r.$$
Dropping the resulting nonnegative $sr$ on the left yields the claim. The new constraint couples the two ends even when the simple pair tests miss an inconsistency.

### Check the exact upper bound

The [dual table](twopulse-dual.csv) contains nonnegative multipliers for the rows constructed in [the verifier](twopulse_exact.py). Labels unit, orth, ends and lower refer to the upper, orthogonality, extra and nonnegativity inequalities respectively. Multiply them by the stored fractions and sum. The coefficient on each $z_{ij}$ must be $(Zp_i)(Zp_j)$ exactly. Twice the resulting right side plus $\sum_i(Zp_i)^2$ equals the maximizing partition score times $Z^2$. All these checks use integers or exact fractions. The optional search with linear programming merely selects rows. Its floating output has no role in proving the equalities.

### A reused drive defeats the inference

Let $x$ denote the normalized optical target, including both paths. With two fresh definite-energy drives the emitted marginal is the mixture of its nine frequency parts. Reuse **one** sufficiently elevated ladder with the same shift coupling twice. In the joint pure output the coefficient $x_{ai}x_{bj}$ is tagged by the drive level $J+2j_{\rm in}-i-j$. The tag is unchanged upon exchanging the two pulses. After the drive is traced out, the pair remains entirely symmetric. It has zero coincidence probability although each marginal is exactly the same frequency mixture as for fresh drives. Equivalently a common uniform time origin applied to two pure copies gives the identical joint state. For reference-free experiments a common unknown phase is physically distinct from independent random phases. This failure needs no entanglement between the two outgoing pulses.
