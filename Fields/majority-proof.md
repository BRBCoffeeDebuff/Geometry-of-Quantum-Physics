# 26W · Four exact support tests of an odd-spin channel

[Reader first](majority.md) · [Originality screen and frozen controls](majority-protocol.md)

## Device and claim

Take the [26T pair and two tag bases](steering-proof.md#source-and-conventional-prediction) before the cyclic coordinate change. The square normal is now $e_z$. Write

$$
0<h<1,\quad a=(1+h)/2,\quad b=(1-h)/2,\quad r=\sqrt{1-h^2},\quad
\psi_z=(\sqrt a,z\sqrt b)^T,\qquad
u_z=(r\,\mathrm{Re}\,z,r\,\mathrm{Im}\,z,h),\quad z\in\{1,i,-1,-i\}.
$$

Here $z$ is a complex phase. Tags in either basis are fair under the usual quantum rule. Conditioned on a tag, the input qubit has ray $\psi_z$. A **single** trace-preserving completely positive map $\mathcal E$ independent of the settings and the tag produces $M$ spin halves, $M$ odd and finite. It may discard an environment. The only input correlated with the source is that qubit. An independently chosen axis $v$ is applied identically to all spins. The effect $P_v$ reporting A is the positive spectral projector of $J_v=\sum_i\sigma_v^{(i)}/2$, using $\hbar=1$ for spin labels only. Since no zero projection occurs, $P_{-v}=I-P_v$. All launches count.

**Conditional theorem.** If $\operatorname{tr}P_{u_z}\mathcal E(|\psi_z\rangle\langle\psi_z|)=1$ for all four phases, the output is supported in the spin-$1/2$ sector. In its usual decomposition into spin times multiplicity, $\mathcal E(\rho)=\rho\otimes\tau$ for a fixed normalized multiplicity state $\tau$. Thus on *every* input the majority effect pulls back to the ordinary spin projector $(I+\sigma_v)/2$. Other measurements on the output are outside the claim. This uses the quantum state, channel and probability postulates throughout.

For either tag basis the right state after ignoring the sign is $\mathcal E(\mathrm{diag}(a,b))$. The left sign probability is $1/2$ independent of $v$ by trace preservation. This checks both unconditional laws before using correlations and holds even with a refined right measurement. A transferred control, a correlated extra input, discarding runs or an analyzer that does more than the prescribed rotations would change the question.

## 1. Linear support constraints

Take any Kraus decomposition. For each $z$ the sum of squared norms $\sum_\nu\|(I-P_{u_z})K_\nu\psi_z\|^2=0$ makes **every** term zero. Decompose collective rotations into irreducible spin-$n/2$ blocks, $n=1,3,\ldots,M$, including all multiplicities. This is ordinary addition of spin halves. Its multiplicities for $n=M-2j$ are $\binom Mj-\binom M{j-1}$ by subtracting neighboring weight counts. Every spectral projector is block diagonal, identical across copies. Each component $K:\mathbb C^2\to\mathrm{Sym}^n\mathbb C^2$ of each Kraus operator must satisfy the constraints separately. In $\sum_\nu K_\nu^\dagger K_\nu=I$ the component contributions add with no cross terms.

Let $|k\rangle$ be the normalized symmetric vector with $k$ spins down. Set $D=(n-1)/2$. In the basis pointing along $\psi_1$, the passing vectors have at most $D$ down spins. In the original basis this space consists exactly of vectors with coordinates

$$
x_k=\sqrt{\binom nk}\,a^{(n-k)/2}b^{k/2}\,p(k),\qquad \deg p\le D.
$$

To see this, rotate a symmetric vector with $l\le D$ down spins by sending the up spin to $(\sqrt a,\sqrt b)$ and the down spin to $(-\sqrt b,\sqrt a)$. For a fixed weight-$k$ output string divide out the amplitude of all rotated up spins. The remaining factor, apart from constant normalization, is

$$
\sum_{j=0}^{l}\binom{k}{j}\binom{n-k}{l-j}
(\sqrt{a/b})^j(-\sqrt{b/a})^{l-j},
$$

a polynomial of degree at most $l$. The $D+1$ rotated vectors are independent and the space of these weighted polynomials has dimension $D+1$, proving equality.

For tag $z$ undo its phase on the output. Coordinate $k$ becomes $z^{-k}\sqrt a\,K_{k0}+z^{1-k}\sqrt b\,K_{k1}$. Each of the four resulting vectors must belong to the same pass space. Take the four discrete Fourier combinations over $z$. For each residue $q=0,1,2,3$ we obtain a vector supported on just $k=q$ or $q+1\bmod4$, with the former from column zero and the latter from column one. Conversely these four support requirements suffice by inversion. This is a change of variables on the constraints, with **no covariance assumption** on the channel.

## 2. Which spin sectors survive?

A nonzero pass polynomial has at most $D$ zeros. Its vector needs at least $D+2$ occupied coordinates. If $n=4m+3$, every residue pair supplies only $2m+2$ coordinates and $D+2=2m+3$. No linear map survives.

For $n=4m+1$, at least $2m+2$ coordinates are necessary. Only residues $0,1$ together reach that number. Up to a scalar the unique possible polynomial is

$$
L_m(k)=\prod_{d=0}^{m-1}(k-4d-2)(k-4d-3).
$$

Only $K_{4j,0}$ and $K_{4j+1,1}$ can be nonzero, $0\le j\le m$. Their values, apart from a common scalar, are

$$
a^{2(m-j)} b^{2j}
\left(\sqrt{\binom n{4j}}L_m(4j),\
\sqrt{\binom n{4j+1}}L_m(4j+1)\right).
$$

For $m=0$ this says $K$ is a multiple of the identity. For $m>0$ support alone has failed to exclude a higher spin. Normalization now matters.

## 3. Every higher surviving component favors the same pole

Call the squares of the two parenthesized factors $A_j,B_j$. Reversal $k\mapsto n-k$ gives $B_j=A_{m-j}$. To compare them, put

$$
F_j=\frac1{4j+1}\left[\prod_{d=0}^{j-1}\frac{4d+3}{4d+1}\right]^2 .
$$

Direct cancellation gives $A_j/B_j=F_{m-j}/F_j$. Indeed the roots to the left of $4j$ contribute the product of $(4d+1)(4d+2)$ and those to the right contribute $(4d+2)(4d+3)$ with the appropriate counts $j,m-j$. At $4j+1$ interchange these products. The remaining binomial ratio is $(4j+1)/(4(m-j)+1)$. Finally

$$
F_{j+1}/F_j=\frac{(4j+3)^2}{(4j+1)(4j+5)}>1.
$$

So $A_j>B_j$ for $j<m/2$. The weight $a^{4(m-j)}b^{4j}$ is strictly greater there than at the reflected index because $a>b$. Pairing the terms of the sum proves $\|K|0\rangle\|^2>\|K|1\rangle\|^2$ for every nonzero higher survivor. The two columns are orthogonal. No mixture of these positive contributions can have equal diagonal sums unless **all higher components vanish**.

In the remaining blocks each Kraus operator maps $x$ to $x\otimes t_\nu$ with a fixed multiplicity vector. Trace preservation gives $\tau=\sum_\nu |t_\nu\rangle\langle t_\nu|$ of trace one. This proves the theorem and its converse. Appending singlet pairs provides a simple realization.

## Changing the source

At $h=1$ the four rays coincide. A device sending all spins north passes without examining the input. At $h=0$ the column imbalance vanishes. In the symmetric five-spin sector the following two columns give a trace-preserving isometry in the normalized Dicke basis.

$$
V|0\rangle=\frac{6|0\rangle+\sqrt{20}|4\rangle}{\sqrt{56}},
\qquad V|1\rangle=\frac{\sqrt{20}|1\rangle+6|5\rangle}{\sqrt{56}}.
$$

Here the kets on the right count down spins. The formula for $L_1$ proves all four endpoint checks, including the reversed tests. For input $\psi_1$ compare $v=(1/2,\sqrt3/2,0)$ with $v'=(1/2,0,\sqrt3/2)$. Both have dot product $1/2$ with $u_1$. The positive-projector probabilities are $351/448$ and $27/56$. One direct evaluation uses the following formula. Put $C=\cos(\theta/2), S=\sin(\theta/2)$ for polar angle $\theta$ of the analyzer and let $\phi$ be its azimuth. For Dicke amplitudes $x_k$, form

$$
f(X,Y)=\sum_{k=0}^5 x_k\sqrt{\binom5k}
(CX-SY)^{5-k}[e^{-i\phi}(SX+CY)]^k .
$$

Sum $|[X^{5-l}Y^l]f|^2/\binom5l$ for $l=0,1,2$. Substitute $x=(6,\sqrt{20},0,0,\sqrt{20},6)/\sqrt{112}$ and $(\theta,\phi)=(\pi/2,\pi/3),(\pi/6,0)$ respectively. Thus exact rotations do not imply an axial law at this source. Five is the first possible odd size for this counterexample by the kernel result for $n=1,3$. It uses ordinary quantum probabilities. There is no faster-than-light change in either local marginal.

## Three spins with imperfect checks

At the chosen $h=h_*$, let $e$ be the average of the four conditional matched error probabilities, with weight $1/4$ per tag. Estimate it in four independently randomized blocks. In block $z$ measure the associated left basis and the right axis $u_z$, and retain both tags. Twice the joint error probability with the designated tag gives its conditional error under the fair source. Include measured tag masses in the error budget when they are uncertain. Let $L$ stack the four linear maps $K\mapsto(I-P_{u_z})K\psi_z/2$ in Hilbert–Schmidt coordinates. Then $e=\sum_\nu\|LK_\nu\|^2$. For $M=3$ the null space consists precisely of the spin-half inclusions with arbitrary multiplicity vectors.

The smallest positive eigenvalue of $L^\dagger L$ is at least $\gamma=0.003$. Project each Kraus operator orthogonally onto the null space to obtain $K^0_\nu$. The sum of squared Hilbert–Schmidt remainders is at most $e/\gamma$. For any unit input $x$, the joint environment vector $\bigoplus_\nu K_\nu x$ is therefore within $\sqrt{e/\gamma}$ of $y=\bigoplus_\nu K^0_\nu x$. If $y\ne0$, distance to its span is no greater, and this distance is the pure-state trace distance from the normalized ray of $y$. The latter ray gives the ordinary single-spin majority probabilities. The case $y=0$ gives only the trivial bound. Consequently each majority probability differs from the ideal by at most $\min(1,\sqrt{e/\gamma})$. Two equal-angle settings differ by at most $\min(1,2\sqrt{e/\gamma})$.

**Gap certificate.** In the spin-half block the eigenvalues are $0,2ab,a^2,b^2$. In the symmetric three-spin block the four folded pairs from step 1 form two-by-two blocks with indices $(q,0),(q+1\bmod4,1)$. Put $T$ equal to the failing projector for $\psi_1$ in that symmetric basis. Each block has diagonals $aT_{ii},bT_{jj}$ and squared off-diagonal $ab|T_{ij}|^2$. At rational latitude $h_0=485635/10^6$ the [certificate](majority-gap.csv) verifies positive diagonals and determinant after subtracting $0.0031 I$ using exact fractions. The code sums the projectors of the four failing three-bit strings, with each single-spin pass matrix having diagonal $a,b$ and off-diagonal $\sqrt{ab}$. Norm factors from the symmetrization and the off-diagonal radicals cancel in the squared entries. The [root interval](square-optimum.csv) implies $0<h_*-h_0<10^{-6}$. The polar angle changes by less than $2\times10^{-6}$ radians. The four terms of $L^\dagger L$ are rotated products of an input projector and a three-spin failure projector, each with weight $1/4$. Their rotations have generator norm at most $4/2$, so each unweighted product changes by at most four times the angle in operator norm by the commutator bound. Ordered eigenvalues change by less than $8\times10^{-6}$. The same zero modes persist. This leaves the claimed margin.

**Power of the error is necessary.** Rotate the input about the north axis by $\delta$ before appending a singlet. Direct dot products give $e=r^2\sin^2(\delta/2)$. For tag $1$ and tests at $\pm e_y$, the probability difference is $r\sin\delta$. Its ratio to $\sqrt e$ tends to 2 for positive angles tending to zero. A bound proportional to $e$ is impossible. [Coherent-error control](majority-small.csv). The constant in the upper bound is conservative.

## No bound uniform in receiver size

At fixed $0<h<1$, let the device discard its input and always deliver $M$ north spins. The tag rates remain fair and the right statistics depend only on the right analyzer. For every matching direction each independent vote has chance $a=(1+h)/2$ of A, so

$$
e_M=\sum_{j=0}^{(M-1)/2}\binom Mj a^j(1-a)^{M-j}
\le e^{-Mh^2/2}.
$$

The opposite matched checks have the same error. The directions $v=(-h,0,r)$ and $-v$ are both perpendicular to $u_1=(r,0,h)$. The first has single-vote probability $(1+r)/2$ and the second its complement. The difference between their majority rates is at least $1-2e^{-Mr^2/2}$ and tends to one. At $M=85$ and $h_*$ the exact matched tail is $8.09494\times10^{-7}$. The smaller of the perpendicular probabilities is $5.15204\times10^{-29}$. The [size table](majority-size.csv) retains that tail even when the binary64 contrast rounds to one. The control uses a growing number of degrees of freedom and a fresh polarization supply. It is not a derivation of the spin preparation or its energy cost. Increasing the number of tests **at the same latitude** leaves the construction intact.

## Reproduction and falsification

From the root in the [pinned environment](README.md#reproduction) run

~~~sh
python3 -B Fields/majority.py
python3 -B Fields/majority_plot.py
~~~

* [Solver](majority.py) · [Irreducible blocks](majority-sectors.csv) · [Raw tensor check](majority-full.csv). It first diagonalizes $v\cdot J$ and stacks the failing rows, then independently uses product eigenvectors of individual Pauli matrices in the full space. Singular spectra through seven spins agree within $2\times10^{-15}$. The per-sector table through 13 spin halves includes $h=0.71,0,1$ and $h_*$. The nullity threshold is $10^{-10}$ on singular values. At $h=1$ only one input column is tested and the other is free. The rank argument above is exact. Do not extend a floating cutoff to very large sectors. The sector table's “trace imbalance” is the difference of column norms squared for a unit Hilbert–Schmidt vector, computed before enforcing trace preservation.
* [Five-spin angles](majority-five.csv) compare a 32-component implementation with a six-component calculation. Full tag and receiver marginals, including all right bit patterns, agree to $10^{-10}$ for the two bases and the tested scan. [Figure code](majority_plot.py). The plot's sweeps are numerical settings, not repeated trials.
* [Synthetic counts](majority-counts.csv), seed 262300, have $N=20000$ independent launches at each of four settings. Both signs retained. The largest tag change across analyzers is 0.01015 and the largest right marginal change across bases is 0.0071. Both lie inside the simultaneous 0.06082 band. The primary difference in the joint first-basis + and A rates is 0.1449, compared with the same-device quantum prediction $135/896=0.15067$ and zero under axial symmetry. The [joint radius](majority-test.csv) is 0.03041.
* Simultaneous confidence at least 99% for the 16 cells uses $b_N=\sqrt{\log(3200)/(2N)}+0.001$ including assumed bias. Investigate a marginal difference exceeding $4b_N$ first. Reject equality of the two predeclared joint rates if their absolute difference exceeds $2b_N$. The sufficient precision condition $4b_N<135/896$ gives 3,002 launches per setting. It does not establish exact matched acceptance. A physical test needs independent calibration of the Schmidt coefficients, the two tag bases, all common analyzer rotations, the sign assignment and the channel's isolation from setting information. Count loss, wrong multiplicity, drift and time-window errors on every launch. An uncalibrated receiver size removes the three-spin guarantee. A positive contrast for the equatorial control agrees with quantum mechanics.

**Status.** Conditional channel theorem and two counterexamples to broader claims. The proof gains its force from already importing a quantum source, channels and probability law. It cannot derive them or fix the action scale.
