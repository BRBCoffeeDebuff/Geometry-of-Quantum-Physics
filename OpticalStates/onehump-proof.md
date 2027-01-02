# Uniqueness of intensity and a global finite-speed certificate

[Reader](onehump.md) · [Checks](onehump-check.md) · [Literature and protocol](onehump-protocol.md)

### Claim

Use the [53L variables](cheaploop-proof.md) throughout. For every feasible $0<p<1$ and finite $B$, the minimum exists in $H^1$. Its redirected intensity $q=1-|x_1|^2$ is unique, even about the pin at zero and nondecreasing from zero to $\pi$. Every minimum uses $P=p$ and $D=B^2$. At $p=B=1/2$,
$$0.0796751155\ \le M(p,B)\ \le 0.0798305718.$$
These claims do not identify a preferred basis in unused paths or a cost of the whole matrix.

### Why intensity is enough

A minimizing sequence is bounded in $H^1$ and equicontinuous by Cauchy–Schwarz. Pass to a uniformly convergent subsequence with weakly converging derivatives. The constraints survive by continuity and lower semicontinuity, and finite Fourier sums give lower semicontinuity of $E$. By contraction as in 53L take $x=(\sqrt{1-q},\sqrt q)=(\cos f,\sin f)$ in the closed first quadrant. Equality in the contraction of $E$ requires equality of every chord by continuity off the diagonal. Thus the first component has the phase at the pin wherever nonzero, and the rest equals $\sqrt q$ times one **fixed** orthogonal unit vector. This is equality in real Cauchy–Schwarz. Constant changes of that direction cost nothing.

Interpolate two profiles linearly in $q$. Each new amplitude is the norm of the pair of old amplitudes weighted by the square roots of the mixing weights. Contraction of that norm gives convexity of both $E$ and $D$. It also handles zeros, where differentiating a square root directly is unsafe. For equal positive means, equality in the $E$ comparison at an interior weight forces the two redirected amplitudes proportional by the chord argument. The mean fixes the proportion at one.

A minimum has positive cost since an anchored constant cannot redirect the required light. If $P>p$, mixing with zero lowers cost. If $D<B^2$, mix slightly with a cheaper finite-speed profile of mean $p$ using [53L](cheaploop-proof.md) and dilution with zero if necessary. Both contradict minimality. Strictness at fixed mean now gives uniqueness. Reflection about the pin gives the symmetry.

Reflect in any diameter avoiding the pin. On the half containing the pin take the lesser of the two reflected angles, and on the other half take the greater. The pin stays at zero. The pieces meet continuously at the diameter, and max and min preserve the sum of derivative squares almost everywhere. They preserve the distribution and $P$. Two interior points on the same half have shorter chord separation than one point and the reflection of the other, so receive larger kernel weight. For $a\le b,\ c\le d$ in the quadrant,
$$W(a-c)+W(b-d)\le W(a-d)+W(b-c),\qquad W(u)=2-2\cos u,$$
by convexity on the difference interval. Grouping each pair with its three reflections proves the cost cannot grow. Uniqueness forces the profile to be sorted already. For any two points at unequal distances from zero use the diameter exchanging them, with the nearer one on the pin's half. This gives the stated monotonicity, allowing plateaus.

### Lower bound over the entire continuum

Set $\lambda=.201651562,\ \nu=.353756012,\ c=-.04679$. Use the even real potential with Fourier coefficients $v_0=0,\ v_{\pm j}$ given by the 24 potential rows of [the witness](onehump-trial.csv) divided by $10^9$, zero beyond. For $t=0$ use arbitrary scalar $H^1$ waves and for $t=1$ impose $w(0)=0$. Prove
$$E(w)+\lambda D(w)-\int(V+t\nu)|w|^2dm\ge c\|w\|_2^2.$$
Summing with $t=0$ for the first component and $1$ for every other, the potential drops out by unit length and zero mean. The bound is $E\ge c+\nu p-\lambda B^2$.

Here are the finite tests including the infinite remainder. Split Fourier coefficients at $N=24$ into low $u$ and high $y$. The low matrix after subtracting $c$ is
$$A_{kl}=(|k|+\lambda k^2-t\nu-c)\delta_{kl}-v_{k-l}.$$
Bound the high block below by $d_j=|j|+\lambda j^2-t\nu-2\sum_{l=1}^N|v_l|>0$, dropping the favorable $-c$ and bounding $V$ pointwise. Write $C_{jk}=v_{j-k}$, zero beyond $|j|=2N$. The cross term is **negative**, $-2\Re(y^*Cu)$. Completing squares leaves
$$u^*(A-C^*d^{-1}C)u+\|\sqrt d(y-d^{-1}Cu)\|^2.$$
For the pinned wave, the sum of the shifted high coefficients is $-b^T u$ with $b_k=1+\sum_j C_{jk}/d_j$. Fourier series converge absolutely here. Cauchy–Schwarz therefore contributes at least $|b^Tu|^2/T$ with
$$T=2\left(\sum_{j=N+1}^{10000}\frac{\lceil10^{14}/d_j\rceil}{10^{14}}+\frac{1}{10000\lambda}\right)\ge\sum_{|j|>N}1/d_j.$$
Beyond the cutoff $d_j\ge\lambda j^2$. This proves sufficiency of positivity of $A-C^*d^{-1}C+tbb^T/T$.

[Independent verifier](onehump_exact.py) forms these matrices exactly as fractions. Scale by $10^{12}$, floor entrywise and subtract the matrix dimension on the diagonal. The discarded symmetric fractional matrix has operator norm at most the dimension by row sums. Positive definiteness of each rounded lower matrix follows by all 49 leading minors via fraction-free elimination, checking every exact division. All Fourier tails have already been allowed for.

### Upper bound using a finite control with infinite output spectrum

Use the 2,048 angle coefficients from the witness, divided by $10^9$, reflected evenly and with constant term cancelling their sum. This makes $f(0)=0$ exact. The actual wave is $(\cos f,\sin f)$, so $D=\sum k^2|f_k|^2$ exactly. To enclose its cost and transfer, form the degree-16 Taylor expansion of $e^{if}$ with rounded real Fourier coefficients at each product. Real and imaginary components of this even function give the two path spectra separately. Let $A=\sum|f_k|$ and $m=2048$. For step $j$ the rounded term approximates $f^j/j!$ with $L^2$ error bounded recursively by
$$u_0=0,\qquad u_j=\frac{A}{j}u_{j-1}+\frac{1+\lfloor\sqrt{2mj+1}\rfloor}{2\cdot10^9}.$$
This follows by multiplication by $f/j$ and Parseval for the coefficient rounding. Integer convolution is checked for overflow using the product of a maximum and a sum of absolute values. For the assembled pair $Y$ use $u=\sum_{j=1}^{16}u_j+A^{17}/17!$ by the real-variable integral remainder on the imaginary axis. Hence
$$P\ge\|Y_2\|_2^2-(2+u)u,\qquad E(x)\le E(Y)+(\sqrt{D(x)}+\sqrt{D(Y)})u.$$
The second inequality moves the Fourier multiplier $|k|$ to the sum of the waves and uses Cauchy–Schwarz. The verifier checks $D(Y)\le1$, $D(x)\le1/4$ and $P\ge1/2$, giving the upper bound with $1.5u$ allowance. Only reporting decimals use floating point in the verifier. No regularity of the unknown minimizing angle beyond $H^1$ is used.
