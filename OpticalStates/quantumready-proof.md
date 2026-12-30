# Entangled receivers and a sharp interval of coincidence bounds

[Reader guide](quantumready.md) · [Literature and frozen comparison](quantumready-protocol.md) · [Integer proof](quantumready_certificate.py) · [Independent tests](quantumready-check.md)

## Assumptions and observable

Let the left and right receivers have a fixed shared state $\rho$ on any tensor product of memory spaces, independent of the inputs and setting. Each receiver uses one fixed effect $0\le E\le I$ on its local probe and memory. There is no communication. The incoming probes are a product with each other and independent of the memory. Arbitrary local private ancillas can be absorbed in these effects. No assumption of classical conditional independence is made.

At a given station let the pure full and half probes have squared overlap $s$. With phases chosen locally use $h=(1,0)$ and $f=(\sqrt{s},\sqrt{1-s})$. The two sides can have different bases. At left define the memory effects $P=\langle h|E_L|h\rangle$, $A=\langle f|E_L|f\rangle$ and at right $Q,B$ respectively. The dimensionless statistics are
$$
 S=\operatorname{tr}\rho(A\otimes I+I\otimes B),\qquad
 C=\operatorname{tr}\rho(P\otimes Q).
$$
The two terms in $S$ are recorded on **different** settings. Summing over both outcomes on the idle side gives identity, whatever its normalized input. A hypothetical full/full pair would have precisely those same marginals, even if it would require a larger source budget. We neither use a measured full/full coincidence nor prepare that pair. An apparatus changing either effect with the setting is outside the proof.

A lower guarantee on $s$ suffices for upper bounds on $S$ at fixed $C$. A pair of pure states with overlap amplitude $\sqrt{s}$ can be mapped to a more similar pair with amplitude $\sqrt{s'}$ by appending tag states of mutual overlap $\sqrt{s/s'}$ to the target pair, forming the isometry with the same Gram matrix as the input pair and ignoring the tags. The $s'=0$ case is trivial. Thus the less similar probes can simulate the more similar ones by a local channel.

## Exact zero for every overlap

Write $K,L$ for the orthogonal projections on $\ker P,\ker Q$. If $C=0$, positivity forces the state to be supported in the kernel of $P\otimes Q$. Equivalently $(I-K)\otimes(I-L)$ has zero probability. This uses the spectral support, with no lower gap assumed. Thus $\langle K\otimes I+I\otimes L\rangle\ge1$.

Since $E_L$ annihilates $h\otimes\ker P$, we have $E_L\le I-|h\rangle\langle h|\otimes K$, hence $A\le I-sK$. Likewise $B\le I-sL$. Consequently $S\le2-s$. Equality is possible with one receiver always on and the other projecting perpendicular to $h$. Swap the roles with one shared bit for equal full rates. When $s=0$ perfectly distinguishable inputs allow $S=2,C=0$. When $s=1$, $A=P,B=Q$ and positivity of $(I-P)\otimes(I-Q)$ gives $S\le1+C$.

## Bounding noncommuting local measurements

Write $U=\sqrt{E_L}(|h\rangle\otimes I)$ and $V=\sqrt{E_L}(|h^\perp\rangle\otimes I)$. Then $U^\dagger U=P$, $UU^\dagger+VV^\dagger\le I$. For $\lambda>0$,
$$
 A\ \le\ g_\lambda(P),\qquad
 g_\lambda(p)=(1+\lambda)\left[1-s+\frac{sp}{p+\lambda}\right].
$$

For any memory vector $x$, take the supremum over $y$ of
$2\operatorname{Re}\langle y,(\sqrt{s}U+\sqrt{1-s}V)x\rangle-\|y\|^2$.
The result is $\langle x,Ax\rangle$. Bound the $V$ term by
$(1-s)(1+\lambda)\|x\|^2+\|V^\dagger y\|^2/(1+\lambda)$
and use $\|V^\dagger y\|^2\le\|y\|^2-\|U^\dagger y\|^2$. Completing the remaining square in $y$ gives the displayed bound since
$U^\dagger(\lambda I+UU^\dagger)^{-1}U=P(\lambda I+P)^{-1}$.

Use the continuous limit in $\lambda$ at zero for each fixed $p$, giving $g_0(0)=1-s$ and $g_0(p)=1$ for $p>0$. Bounded spectral convergence justifies this step. In the left inequality choose $\lambda$ as a bounded nonnegative function of the **right** spectral variable $q$ of $Q$. This follows by integrating the inequality tensored with the right spectral projections. Do the reverse in the right inequality. Both right-hand sides are now functions of the commuting pair $P\otimes I,I\otimes Q$. Hence a sufficient scalar test for $S-kC\le b$ is
$$
 g_{\lambda(q)}(p)+g_{\lambda(p)}(q)-kpq\le b
 \qquad(0\le p,q\le1).
$$
We never diagonalized $A$ together with $P$. The proof requires no access to the memory during the experiment.

## Sharp part of the curve at squared overlap 3/4

The symbol $a$ here parametrizes a family of supporting lines. It has no units and is unrelated to the action scale in [45P](halfway-proof.md). Put
$$
 \begin{aligned}
 .76\le a\le .79,\quad v&=1-a^2,\quad w=2-a,\quad d=a^2(1+2a-2a^2),\\
 u&=w/v,\quad D=d/v^2,\quad \lambda(q)=u q/(1+Dq),\\
 k&=a u,\qquad b=3/4+1/(2a).
 \end{aligned}
$$
**Result.** For each such $a$, $S-kC\le b$ for all the receivers above, with equality attainable by classical coordination. This is a conditional computer-assisted proof. It covers $k$ from about 2.231 to 2.543. It does not establish the complete curve outside this interval.

Here is the reduction to an integer polynomial. Set $t=p+q,c=pq$. Let
$$
 \begin{aligned}
 M&=w v^3 t^2+d^2 c^2+ctd(w+v)v+c(w-v)^2v^2,\\
 R&=-2dc^2+ct(d-wv-v^2)+2c(w-v)v+v^2t^2,\\
 H&=v^4+dv^2t+d^2c,\\
 F&=[(2-5a)v+4a^2wc]MH-aw v^2(v^2t+2dc)M+3aw v^2RH .
 \end{aligned}
$$
For $t>0$ the slack $b+kc-g_{\lambda(q)}(p)-g_{\lambda(p)}(q)$ equals $F/(4avMH)$. To check the factors use $g_\lambda(p)=1+\lambda/4-3\lambda(1-p)/(4(p+\lambda))$, $H/v^4=(1+Dp)(1+Dq)$ and $M/v^4=(p+uq+Dc)(q+up+Dc)$. All denominators are positive. At $p=q=0$ the left sum is only $1/2$.

### Exact certificate and equality

The [checker](quantumready_certificate.py) proves $F\ge0$ throughout the larger rectangle $0\le t\le2,\ 0\le c\le1$. The point of contact is
$$
 V_0=a^2-a+1,\quad
 t_*=\frac{4a^3-2a^2-a+2}{4aV_0},\qquad
 c_*=\frac{v^2}{4a^2V_0}.
$$

1. Substitution and clearing denominators give $F=F_t=F_c=0$ identically there. The exact polynomial checks put the contact strictly in $[.72,.76]\times[.06,.10]$ and the two roots of $p^2-t_*p+c_*=0$ strictly between 0 and .75. The last checks use positive discriminant, positive sum and product, sum below 1.5 and positive quadratic at .75.
2. On that central rectangle the Hessian in $(t,c)$ is positive definite. Outside, the other eight rectangles from the same cuts have nonnegative $F$. The [90 terminal boxes](quantumready-cells.csv) include both kinds of checks. Each covers an interval in every variable, including $a$. They are not evaluations on a grid.
3. For reproducibility the checker uses tensor Bernstein coefficients of degrees $(19,3,4)$ for both $F$ and each Hessian entry. Transform each interval to $[0,1]$ and use $x^j=\sum_{i=j}^n \binom{i}{j}\binom{n}{j}^{-1} B_{i,n}(x)$, where $B_{i,n}=\binom ni x^i(1-x)^{n-i}$. Their weights are nonnegative and sum to one. Thus nonnegative coefficients suffice, as do positive definite coefficient matrices for the Hessian, checked by first minor and determinant. The code clears common positive denominators, subdivides uncertain boxes at midpoints by de Casteljau averaging and uses only Python integers. An unresolved box terminates the proof with an error.
4. For the two roots $p,q$, reduction modulo the quadratic verifies $(p+\lambda(q))^2=3p(1-p)$ and its swap. Consequently $g_{\lambda(q)}(p)=(\sqrt{3p}/2+\sqrt{1-p}/2)^2$. This value is attained by projecting onto $(\sqrt p,\sqrt{1-p})$ in the probe basis. Use the analogous right projection and one shared coin to exchange the roles. The balanced doubles are $c_*$ and each full rate is $(b+kc_*)/2$. This proves sharpness even in the larger memory class.

For $S=1.6$, take the unique root of $12a^3-17a^2+32a-20=0$ in the interval (opposite endpoint signs and positive derivative). Then $S=b+kc_*$ and the sharp minimum is $c_*\simeq .08625088607$. For $k=2.4$, solve $7a^2+10a-12=0$ there. The upper bound $b\simeq1.393346105$ implies the planned, rounded $1.4$ line. The argument is silent on whether entanglement can help at every other slope or overlap. The [failed extrapolation](quantumready-check.md) concerns this scalar bound, not an actual advantage.
