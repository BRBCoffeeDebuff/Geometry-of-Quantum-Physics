# 33I · Causality and the common broadband phase

[Physical picture](blind.md) · [Sources, decisions and tests](blind-protocol.md) · [Action coordinate](credit-proof.md)

## Claim and domain

At one position on a line let the **one real** signed wave $v$ have Fourier convention $e^{-i\omega t}$. As in 33H write $\hat q=(i\omega)^{-1/2}\hat v$ with the causal branch. Total action is $\|q\|^2$ in real $L^2(\mathbb R,dt)$. Set the deadline to zero by translating time. Let $P_-,P_+$ project onto negative and positive times. The broadband quarter turn $J$ has multiplier $-i\,\mathrm{sgn}\,\omega$. It commutes with this filter, is orthogonal and satisfies $J^*=-J$ and $J^2=-I$. No DC mode of nonzero norm occurs.

Allow the action completion $L^2$ or restrict to the dense, rotation-stable finite field energy domain

$$
D=\left\{q\in L^2:\int |\omega|\,|\hat q(\omega)|^2\,d\omega/(2\pi)<\infty\right\}.
$$

On $D$ the displayed integral equals $\|v\|^2$. Arbitrarily long tails in both time directions are allowed. This changes the hard starting condition of 33H. In either domain optionally restrict to an open or closed ball $\|q\|\le R$ centered at zero, with $R>0$ measured in square-root action.

Suppose a real report $F$ is **causal**, meaning $F(q)=F(q')$ if $P_-q=P_-q'$, and **invariant**, meaning $F(Jq)=F(q)$. Then

1. Continuity in the action norm implies $F$ is constant.
2. Without continuity, $0\le F(q)\le b\|q\|^2$ for fixed $b<\infty$ implies $F=0$. A two-sided bound on $|F|$ works as well.
3. On the unrestricted domain, replace invariance by $|F(Jq)-F(q)|\le\epsilon$ at **all** amplitudes. Then $|F(q)-F(0)|\le\epsilon$ in either case.

For an instrument taking $v$ as input, equal $q$ pasts imply equal $v$ pasts. To see this, use the half derivative with multiplier $i\omega(\eta+i\omega)^{-1/2}$ and send $\eta\downarrow0$. The derivative of the damped causal convolution preserves future support in distributions, and the multipliers converge on $D$ in output $L^2$ by domination by $\sqrt{|\omega|}$. The converse follows from the damped integral in 33H. Thus the causality condition agrees with the one on signed field histories. No claim is made for fixed finite starts under a turn taking the input outside that class. Exact band limitation is another material change. Analytic continuation then fixes the whole waveform from any open interval, with serious instability.

## Why the rotated futures suffice

Write $U=P_+L^2$. For $h\in U$ the Hilbert transform on the opposite half-line is

$$
(Jh)(-x)=-\frac1\pi\int_0^\infty\frac{h(y)}{x+y}\,dy,\qquad x>0.
$$

In units of a reference time, the change of variables $x=e^u$ maps either reflected half-line isometrically to $\mathbb R$ by $h\mapsto e^{u/2}h(e^u)$. The resulting convolution kernel and multiplier are

$$
-\frac1{2\pi\cosh(u/2)},\qquad
-m(k)=-\operatorname{sech}(\pi k).
$$

For example, putting $r=e^u$ in the Fourier integral gives $-\pi^{-1}\int_0^\infty r^{-1/2-ik}/(1+r)\,dr$ and the beta integral gives the result. This is the classical [Carleman diagonalization](blind-protocol.md). Its adjoint has trivial kernel because $m$ never vanishes. The range is dense. The inverse is unbounded because $m$ tends to zero. The reverse block has the opposite sign and is also injective.

Consequently $U+JU$ is dense in all real $L^2$. One first matches a desired past to arbitrary accuracy by $Jh$, then fills in the desired future by subtraction. Even sums $u+Jh$ with $u,h$ smooth and compactly supported strictly in the future are dense by continuity of $J$. Those sums are in $D$.

For any fixed $q$ write $q=r_n+u_n+Jh_n$ with $\|r_n\|\to0$ using these smooth sums. With no budget, causality, one inverse turn and causality again give

$$
F(q)=F(r_n+Jh_n),\quad
|F(r_n+Jh_n)-F(-Jr_n+h_n)|\le\epsilon,\quad
F(-Jr_n+h_n)=F(-Jr_n).
$$

Only continuity at zero or the action bound is needed. This proves the three assertions for unrestricted amplitudes.

## Exact symmetry on a bounded ball

Translation by a future vector preserves the value between any allowed endpoints. Translation by $Jh$ also does, by turning both endpoints back, using causality and turning forward. Orthogonality keeps the turned endpoints inside the ball.

For an interior $q$ choose $r_n$ interior. Travel from $r_n$ to $q$ in $M$ pairs of steps $u_n/M,Jh_n/M$. Every completed pair lies on the straight segment. Every other vertex is at distance at most $\|u_n\|/M$ from that segment. For sufficiently large $M$ all points stay inside. Hence $F(q)=F(r_n)$ and the limit proves the result. If $q$ is on a closed boundary, either $q$ or $-Jq$ has a nonzero future component by injectivity of the reverse block. A small subtraction of a smooth future vector positively correlated with that component moves the point to the interior without changing the answer. This also handles a closed ball on $D$.

The number of comparisons can diverge. With an absolute symmetry error $\epsilon$, each translation by $Jh$ can cost $2\epsilon$. There is no corresponding uniform one-comparison proof for a bounded source. A constructive failure of stability is given below.

## Removing assumptions

* Drop all regularity and the small-signal bound. The indicator of $q\notin U+JU$ is causal and invariant since the subspace is $J$-stable. It is nonconstant even on $D$. The past of $Jh$ is real analytic strictly before zero by the kernel above, whereas a nonzero smooth bump of compact past support is not. Such an indicator is discontinuous.
* Drop causality. The total action and $(\|P_-q\|^2+\|P_-Jq\|^2)/2$ are invariant. Both can respond to a purely future input. Drop invariance. The sharp running credit of 33H is causal.
* Provide two real channels and rotate them by a pointwise real orthogonal matrix. The sum of their past squared norms is then causal and invariant. Two independently accessible histories are a different input. A passive change of the overall phase of a quantum ray also leaves all measurements unchanged by definition. Our $J$ transforms an actual **real field**.

For the approximate question take a real unit vector $g$ supported in the past. Put $a=P_-Jg$ and $\delta=\|P_+Jg\|$. Compare
$$
B(q)=\langle g,q\rangle^2+\langle a,q\rangle^2,\qquad
H(q)=\langle g,q\rangle^2+\langle Jg,q\rangle^2.
$$
$H$ is invariant. $B$ is causal and at most $\|q\|^2$ by orthogonality, with $B(g)=1$. On the unit ball $|B-H|\le2\delta$ by difference of squares, so the rotation defect is at most $4\delta$. Choose $g$ increasingly oscillatory in log time as below. Plancherel and $m(k)\to0$ give $\delta\to0$ since the two Gaussian frequency peaks escape every compact interval. These smooth time profiles, flat at zero with rapid decay at infinity, belong to $D$. Thus even a sequence of detectors with arbitrarily small absolute defect on the entire unit ball can each respond fully to **some** pulse. The target changes with the detector. This does not prove the same for one prescribed pulse.

## Quantum scope

For comparison choose a positive calibration $A_*$ and use the complex structure to label normalized coherent states by the real vector $q/\sqrt{A_*}$ in single-particle space. The squared overlap is $\exp(-\|q-q'\|^2/A_*)$. For any bounded effect $0\le E\le I$, the change in its probability is at most the square root of one minus this overlap by the pure-state trace distance. Thus the continuity hypothesis is automatic. If both operational hypotheses hold on the coherent family, the probability is constant there. On the full space this implies a scalar effect by expanding the coherent diagonal of $E-F(0)I$ on every finite set of modes in powers of the complex coordinates and their conjugates. All coefficients vanish and finite-mode vectors span densely. The turn multiplies every mode amplitude by a common phase. It does not multiply the entire coherent ket by an unobservable scalar. Neither causality relative to these inputs nor an exact number symmetry of a real detector was derived.

## Computing the cost

Use log-time unit pasts
$$
g_k(u)=\frac{e^{-u^2/8}\cos(ku)}{\sqrt{\sqrt\pi(1+e^{-4k^2})}}.
$$
Here $k$ is dimensionless. To achieve that past exactly as $P_-Jh$, divide its Fourier transform by $-m$. The unique future profile in log coordinates is $-\operatorname{Re}g_k(u+i\pi)$ since the average of the two imaginary translations multiplies by $\cosh(\pi k')$ at Fourier argument $k'$. This inversion is specific to a target with sufficient Fourier decay. The dimensionless cost is the future action divided by target action. Its reciprocal is the fraction for a unit input constrained to reproduce **exactly the same shape**. It is not the maximum overlap with that shape.

[Solver](blind.py) compares independent frequency quadrature with the time-grid cost and applies the kernel by linear convolution. [Mesh and window](blind-grid.csv) show the finite-window error separately. A delayed unit bipolar field provides an unrelated test. Since $-i\,\mathrm{sgn}(\omega)(i\omega)^{-1/2}=-(-i\omega)^{-1/2}$, $Jq$ is minus the right half integral of $v$. Reflection of the bipolar field reverses its sign. The rotated past fraction for delay $D_0>0$ is therefore $1-C(2+D_0)/\mathcal A$ from 33H. Direct integration of the Hilbert kernel checks the profile at five times and the right integral checks this fraction. No grid element represents an experimental trial.
