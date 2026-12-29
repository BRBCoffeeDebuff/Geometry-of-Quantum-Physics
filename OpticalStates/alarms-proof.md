# 39Y · Sharp relative cost of a nearly empty output

[Reader](alarms.md) · [Prior work](alarms-protocol.md) · [Gaussian trace screen](alarms-trace.md) · [Reproduction and test](alarms-check.md)

## 1. Keep both preparations

Use [39X](undo-proof.md) throughout. On the accessible oscillator the blank density is $\rho=(1-q)q^{a^\dagger a}$, $q=(1-r)/(1+r)$, $0<r<1$. The full blank $\Omega$ purifies this density. The photon is $X\Omega$, $X=\sqrt r(a+a^\dagger)$. Keep the inaccessible partner untouched. A yes instrument has photon signal probability $p>0$, blank signal probability $d$, and conditional global vacuum probability $F$ on the photon launches. No energy bound is imposed. Extra independent dark events are excluded for the ideal construction.

Set
$$
\beta^2=r(q^{-1}-q)=\frac{4r^2}{1-r^2},\qquad
\kappa_r=\sqrt{\frac{1+r^{-2}}2}-1 .
$$
For **any** such instrument, including a coarse yes flag covering many records,
$$
\boxed{\displaystyle
\sqrt{d/p}\ \ge\
\left[\sqrt{F\kappa_r}-\frac{\sqrt{1-F}}{\beta}\right]_+.}
$$
In particular a ceiling $d/p\le k<\kappa_r$ prevents $F\to1$, even at arbitrarily small success. Conversely for **every** ceiling $k\ge\kappa_r$, including equality, the sharp [39X rate](undo-proof.md) survives. With this ceiling and $1-F\le\epsilon$, the supremum of $p$ times $\log(1/\epsilon)$ tends to $(\pi^2 r/4)\log(1/q)$. The finite inequality need not be tight away from the limit.

## 2. Reduce the blank cost to an inverse norm

Use the same compression of the apparatus as in 39X §3. With $K$ the contraction in the direction of the outgoing vacuum amplitude,
$$
\|K\sqrt\rho\|_{\rm HS}^2\le d,\qquad
\|(K X-\sqrt{pF} I)\sqrt\rho\|_{\rm HS}^2\le p(1-F).
$$
When $F=0$ the bound is immediate. On number polynomials, move the Gaussian weights through the position matrix to get $X\sqrt\rho=\sqrt\rho\,B$ with
$$
B=\sqrt{r/q}\,(a^\dagger+q a)=\beta\,c^\dagger,\qquad
c=\frac{a+q a^\dagger}{\sqrt{1-q^2}} .
$$
The operator $c$ is an annihilator after a unitary coordinate dilation. The corresponding quadratures are $Q_c=Q/\sqrt r$, $P_c=\sqrt r P$ in terms of the original oscillator quadratures. The domain of $B$ is the oscillator form domain. Indeed $\|a^\dagger\xi\|=\|(N+1)^{1/2}\xi\|$ and $\|a\xi\|\le\|a^\dagger\xi\|$ give two-sided norm bounds using $1\pm q$. Finite number vectors are a core. $B$ has closed range and a bounded left inverse $B^+$, zero on the orthogonal complement of the range, with $\|B^+\|=1/\beta$ and $B^+(B^+)^\dagger=(B^\dagger B)^{-1}$.

Put $M=K\sqrt\rho/\sqrt p$ and $E=(K X/\sqrt p-\sqrt F I)\sqrt\rho$. Thus $MB=\sqrt F\sqrt\rho+E$ on the core and consequently on the domain. Right multiply by $B^+$. Since $BB^+$ is a projection,
$$
\sqrt{d/p}\ge\|M\|_{\rm HS}\ge\sqrt F\|\sqrt\rho B^+\|_{\rm HS}-\sqrt{1-F}/\beta .
$$
The same argument with zero error and unit multiplier shows $\sqrt\rho B^+$ is the minimum Hilbert–Schmidt norm solution of $MB=\sqrt\rho$. Its norm squared is
$$
\mathcal K=\mathrm{tr}\,\rho(B^\dagger B)^{-1}
=\frac1{\beta^2}\int_0^1\mathrm{tr}\,\rho\, t^{c^\dagger c}\,dt.
$$
This is a weighted inverse problem. No bounded inverse of $X$ on the full Hilbert space has been assumed.

## 3. Evaluate it using two variances

The state $\rho$ has $c$-quadrature covariance $\mathrm{diag}(r^{-2},1)$, since its original covariances were both $1/r$. In the same coordinates $(1-t)t^{c^\dagger c}$ is a thermal state of covariance $[(1+t)/(1-t)]I$. For two centered one-mode Gaussians of covariances $V_1,V_2$ in this convention, integrating the product of their Wigner densities gives overlap $2/\sqrt{\det(V_1+V_2)}$. The factor is fixed by the unit overlap of two vacuum states. Thus the [known generating function](alarms-trace.md) here reduces to
$$
\mathrm{tr}\,\rho\,t^{c^\dagger c}
=\sqrt{\frac{2}{1+t+(1-t)/r^2}}.
$$
The spectral integral has nonnegative terms. It gives $\mathcal K=2/\{\beta^2[1+\sqrt{(1+r^{-2})/2}]\}=\kappa_r$. This proves the finite inequality. The boundary $\kappa_r=1$ is $r=1/\sqrt7$. For $r\to1$ the cost goes to zero and for $r\downarrow0$ it diverges. The formula at fixed $r$ cannot be used to exchange the angle and accuracy limits.

## 4. Choose the free column to minimize blank response

Restrict the inverse equations to $L X|j\rangle=|j\rangle$ for $0\le j<n$. Let $L$ vanish on columns above $n$ and take values in levels below $n$. Solve the recursion with column zero fixed to the zero vector,
$$
W_0=0,\quad W_{j+1}=\frac{|j\rangle}{\sqrt{r(j+1)}}-\sqrt{\frac{j}{j+1}}W_{j-1}.
$$
Use zero for a term with negative index. Let $z_0=1,z_1=0$ and $z_{j+1}=-\sqrt{j/(j+1)}z_{j-1}$. All solutions have columns $L_j=W_j+z_j y$ for one vector $y$. The old inverse chose $y$ by unweighted projection. Minimize $D_n=\sum_{j=0}^n\lambda_j\|L_j\|^2$, $\lambda_j=(1-q)q^j$, instead. This gives
$$
y_n=-\frac{\sum_{j=0}^n\lambda_j z_j W_j}{\sum_{j=0}^n\lambda_j z_j^2}.
$$
In particular $y_n$ has only odd components. The inverse reverses parity. The recurrence gives $\|W_j\|^2=(1-z_j^2)/r$ by induction, since $W_{j-1}$ has no component at level $j$. The denominator is at least $1-q$, so $\|y_n\|$ is bounded at fixed $r$.

To relate the finite optimum to §2, for any columns satisfying the infinite recurrence let $M|j\rangle=\sqrt{\lambda_j} L_j$. Their weighted cost is exactly $\|M\|_{\rm HS}^2$ and the equations read $MB=\sqrt\rho$ on the core. Conversely the minimum-norm solution of §2 supplies such columns by division by each positive $\sqrt{\lambda_j}$. Projection of its first $n+1$ columns onto the first $n$ output levels preserves the finite equations. Extending the finite solution by recurrence with the same $y_n$ in the full space gives the opposite comparison,
$$
D_n\le\kappa_r\le D_n+q^{n+1}(1/\sqrt r+\|y_n\|)^2 .
$$
A simpler filter always sets $y=0$. Its limiting cost is $(1-\sqrt r)/r$ since $z_{2j}^2=\binom{2j}{j}/4^j$, $z_{2j+1}=0$ and $\sum\lambda_j z_j^2=\sqrt r$. This nearly coincides with the optimum for the cubic, but the distinction is measurable in the mathematics.

## 5. Check the operator norm before calling it a measurement

Write $W$ for the zero-column matrix and $\sigma_n$ for the smallest singular value of the rectangular position map in [39X §2](undo-proof.md#2-the-least-response-to-multiplication-by-position). We claim $\|W\|=1/\sigma_n$. The block taking odd columns to even rows inverts the restriction of $X$ from the even levels below $n$ to the odd levels through $n$. It is square and has exactly this norm by the even minimum proof. The other block, after omitting column zero, has at most this norm. Here are details to keep the constant sharp.

Index each block from zero. Their nonzero entries, after removing alternating signs by row and column sign changes, are
$$
T^{(a)}_{ij}=\frac1{\sqrt{r(2i+a)}}\prod_{k=i+1}^{j}
  \sqrt{\frac{2k+a-1}{2k+a}},\quad i\le j,
$$
with $a=1$ for the first and $a=2$ for the second. The latter has dimension $\lfloor n/2\rfloor$ instead of $\lceil n/2\rceil$. The squared entry ratio of second to first is at most
$$
\frac{2i+1}{2i+2}
\exp\left(\sum_{k=i+1}^\infty\frac1{4k(k+1)}\right)
\le \exp[-1/(4(i+1))]<1 .
$$
Entrywise domination of nonnegative matrices bounds the norm by applying them to the absolute value of each argument. This proves the claim.

For $L=W+y_n z^t$, Stirling's formula gives $\sum_{j\le n} z_j^2=O(\sqrt n)$. Hence
$$
1/\sigma_n\le\|L\|\le1/\sigma_n+O_r(n^{1/4}).
$$
The lower bound follows from the inverse condition. As $1/\sigma_n$ grows as $\sqrt n$, normalizing the new inverse costs no leading factor. Set $s=1/\|L\|^2$. The yes operator $\sqrt s L$ and its positive complementary Kraus operator form a bounded instrument for each $n$. These normalizations are essential.

## 6. Reach even the boundary of the allowed ratio

Put $b_j=\|L_j\|^2$, $g=(1-q)r[n b_{n-1}+q(n+1)b_n]$, $w=1-q^n$, $Z=w+q^n g$. As in [39X §4](undo-proof.md#4-a-matching-filter-with-a-computable-error),
$$
p=s Z,\qquad d=s D_n,\qquad 1-F=\frac{q^n(w+g)}{Z}.
$$
Since $z_j\to0$ and $y_n$ is bounded, both $b_{n-1}$ and $b_n$ tend to $1/r$. Thus $g/n\to1-q^2>0$. Eventually $g\ge1$, giving $Z\ge1$ and $d/p\le D_n\le\kappa_r$. The ratio tends to $\kappa_r$ and the error is $O_r(nq^n)$. This handles the exact ceiling without taking a limit from looser ceilings. Choose $n=\lceil(1+\delta)\log(1/\epsilon)/\log(1/q)\rceil$ then send $\delta$ to zero. The rate matches the universal upper bound from 39X.

For comparison, the **unweighted** choice has unbounded $d/p$ in this limit. Its column $y=-\sum z_jW_j/\sum z_j^2$ has component at level $2l-1$ of magnitude
$$
\frac{\sum_{m=l}^{\lfloor n/2\rfloor} z_{2m}^2}
{\sqrt{2lr}\,|z_{2l}|\sum_{j=0}^n z_j^2}.
$$
This follows by following the recurrence from the first nonzero entry at column $2l$. For $n/8\le l\le n/4$ the fraction of weight in the numerator stays bounded below, while $\sqrt{2lr}|z_{2l}|=O_r(n^{1/4})$. Summing squared components gives $\|y\|^2\gtrsim_r\sqrt n$. Its contribution at column zero alone forces the weighted cost to diverge, with $Z\to1$ by 39X. The failure is real, but it belongs to this choice of inverse.

All statements concern conditional probabilities on a measured canonical plane. The construction does not supply a Hamiltonian for the filter, a bound on its implementation energy or a detector deposit.
