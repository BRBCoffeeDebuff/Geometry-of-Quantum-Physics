# A sharp large-budget rate for an arbitrary classical record

[Reader](clockrate.md) · [Checks](clockrate-check.md) · [Literature and protocol](clockrate-protocol.md)

Keep the [51N assumptions](edgeclock-proof.md), with a uniform angle $\theta$. Make one fixed measurement. Only afterwards reveal $\theta$ modulo $2\pi/m$, $m\ge2$ fixed, and choose one of the $m$ candidates. Let $e_*(B)$ be the infimum mean error at mean order at most $B$, including any free classical randomness. Put $\alpha=\pi/m$. Then
$$
\lim_{B\to\infty}\frac{-\log e_*(B)}B=2\pi\tan(\alpha/2). \tag{1}
$$

### Converse, including disconnected decisions

For each saved record $y$ the decoder selects one point in every orbit of the $m$ rotations. Its correct set $S_y$ has normalized measure $1/m$. Include any decoder randomness in the record. The input posterior $p_y$ in [51N](edgeclock-proof.md) has average mass $1-e$ in these sets. Retain only opposite-side pairs in that note's boundary integral, and cap the kernel at $M=\csc^2(\alpha/2)$. For $s\in S_y$ and $t\notin S_y$, use the common integration measure
$$
d\rho=\min(K(s-t),M)\,d\mu(s)d\mu(t)d\nu(y).
$$
Set $a=\int p_y(s)d\rho$ and $b=\int p_y(t)d\rho$. Symmetry and the integral log-sum inequality give
$$
4B\ \ge\ (a-b)\log(a/b).
$$
For any $s$, the least possible integrated weight on a wrong set of measure $1-1/m$ occurs on the farthest part of the circle. There the cap changes nothing. Consequently
$$
a\ge a_0=c(1-e),\quad c=\int_{|t|\ge\alpha}K(t)d\mu(t)=\frac{2}{\pi}\cot(\alpha/2),\qquad b\le b_0=Me/m.
$$
Whenever $a_0>b_0$ we have the finite inequality $4B\ge(a_0-b_0)\log(a_0/b_0)$ by monotonicity. This already excludes zero error. It implies $\liminf B/\log(1/e)\ge c/4$ for any sequence with $e\to0$. Only the measure of each correct set was used. This step proves the converse afresh for every $m$.

### Matching construction

For fixed integer $r\ge2$ use the normalized density $h_r(s)\propto(\cos s-\cos\alpha)_+^r$, on $I=(-\alpha,\alpha)$. Mix in a uniform background $\delta$ to get $p=(1-\delta)h_r+\delta$. Use the outer wave of [51N](edgeclock-proof.md) and choose the closest candidate. The error is exactly $\delta(1-1/m)$. For fixed $r$,
$$
\lim_{\delta\downarrow0}\frac{\mathcal C[p]}{\log(1/\delta)}
=\frac14\int_I h_r(s)\underbrace{\int_{I^c} K(s-t)d\mu(t)}_{2\sin\alpha/[\pi(\cos s-\cos\alpha)]}\,d\mu(s). \tag{2}
$$
Indeed the scaled log difference tends to zero within either side and to one from the bright to the dark side. To justify dominated convergence put $u=\sqrt{h_r(s)}\ge v=\sqrt{h_r(t)}$. If $u\ge2v$, the absolute log difference is at most $\log(1/\delta)+O_r(1)$ and $u^2-v^2\le4(u-v)^2$. Otherwise the log difference is at most $2(u-v)/v$ and $u+v\le3v$. Thus for small $\delta$ the scaled integrand is bounded by a fixed multiple of $K(s-t)(u-v)^2$, bounded because $\sqrt{h_r}$ is Lipschitz on the circle. The inner integral in (2) follows by integrating the squared cosecant.

That inner integral is smallest at zero, with value $c$. As $r\to\infty$ the weighted average tends to $c$. For example the ratio of the integrals of powers $r-1$ and $r$ of $(\cos s-\cos\alpha)_+$ tends to $1/(1-\cos\alpha)$ by concentration of the normalized $(r-1)$st power. For any slack choose $r$ large first and then $\log(1/\delta)$ proportional to $B$ with slope just below $4/c$. Equation (2) ensures feasibility for every sufficiently large budget. This proves (1) without assuming uniformity in $r$.

The early-disclosure control uses the uniform superposition of orders $0,\ldots,m-1$, rotated and read in the corresponding Fourier basis. It succeeds exactly at $(m-1)/2$ by the [known alphabet theorem](clockrate-protocol.md). The late result assumes a free phase reference and unconstrained maximum order. It is a rate for probabilities, with no explanation of how one count acquires its action.
