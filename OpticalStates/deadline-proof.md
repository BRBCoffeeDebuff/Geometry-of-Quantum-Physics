# 37W · Causality, orientation and escape of the action to late times

[Plain account](deadline.md) · [Screen](deadline-protocol.md) · [Independent checks](deadline-check.md)

## 1. A bound for just two inputs

Use the [33H causal coordinate](../ActionScale/credit-proof.md) of a real power-normalized field $v=f'$,
$$
\hat q(\omega)=(i\omega)^{-1/2}\hat v(\omega),\qquad
\mathcal A=\|q\|^2,\qquad \widehat{Jq}=-i\,\mathrm{sgn}(\omega)\hat q .
$$
Take the real $L^2(dt)$ completion, including long tails. $q$ has units of square root of energy. The causal half derivative recovers $v$ on its finite-energy domain and preserves future support by [33I](../ActionScale/blind-proof.md). The two causal descriptions agree there. The bounded comparisons below extend by continuity. Preparing $Jq$ is a second experiment. No causal generator of $J$ is assumed.

Let $W$ be any real linear isometry into time signals with Hilbert-space-valued channels. Let $P$ project onto times before $T$ on either space. Require $PW=PWP$. Let $K$ be a contraction acting at each time on the output channels, possibly varying with time. It commutes with $P$. Define for unit inputs
$$
S_T(x)=\|PWx\|^2,\qquad
c(g)=\langle WJg,KWg\rangle .
$$

The target is $c=1$. This agrees with [37V](mixer-proof.md) for its optimal skew mixer. No assumption of stationarity, skewness, rate continuum or particular kernel is needed for the upper bound.

If $Pg=0$ then $PKWg=0$ and
$$
|c(g)|\le\|(1-P)WJg\|\,\|KWg\|\le\sqrt{1-S_T(Jg)}.
\quad\Longrightarrow\quad
\boxed{S_T(Jg)\le 1-c(g)^2.} \tag{1}
$$
It is a bound on an individual **pair**, with no worst-case approximation premise. The projection argument also works for any causal linear contraction $K$ that maps future outputs to future outputs. The comparison uses both entire outputs, whereas the constrained quantity uses just the prefix. The fraction for the unturned $g$ is exactly zero.

If $r\ge S_T(g)$ is a certified leakage bound (in particular $r=\|Pg\|^2$ works), $c(g)\ge c_0\ge0$ and $r<c_0^2$, then
$$
S_T(Jg)\le\big(c_0\sqrt r+\sqrt{(1-c_0^2)(1-r)}\big)^2. \tag{2}
$$
For simultaneous mixing, put $s=S_T(Jg)$, $p=S_T(g)$. Cauchy–Schwarz on both parts gives $c\le\sqrt{sp}+\sqrt{(1-s)(1-p)}$. Write $s,p$ as squared sines in the first quadrant and bound the angle difference by $\arccos c_0$. The upper bound becomes 1 if $r\ge c_0^2$. These arguments apply also to a measured unit companion $h$ in place of $Jg$ and the actual overlap $\langle Wh,KWg\rangle$. It takes a separate calibration to identify this overlap with the intended phase.

## 2. The fixed-deadline limit

Suppose a sequence $(W_j,K_j)$ has $|c_j(g)|\to1$ for each unit $g$ (it suffices to test a dense set of future directions for each cut). Then for every fixed $T$ and every fixed input $x$,
$$
\lim_{j\to\infty}\|P W_jx\|=0. \tag{3}
$$

Indeed (1) gives the claim on all $PJg$ for future $g$, by homogeneity and causality. As shown in [33I](../ActionScale/blind-proof.md), the map from future to past across the cutoff, in positive distances from the cut and unitary log coordinates, is multiplication in Fourier variables by $-\mathrm{sech}(\pi\xi)$. It comes from $-1/[\pi(x+y)]$. Its range is dense since the multiplier never vanishes. Alternatively, approximate a past by restricting its log spectrum to a finite interval, then divide by the multiplier there. For any future $g\ne0$ the quantitative form is
$$
\|PW_jx\|\le\|Px-PJg\|+\|g\|\sqrt{1-c_j(g/\|g\|)^2}.
$$
First choose one approximation to $Px$. Then increase $j$. The input cost $\|g\|$ can be enormous. We have pointwise convergence with the cut fixed, without a uniform rate over the input ball.

Consequently a **single** causal isometry achieving unit score on every input cannot exist. Its output would vanish up to every integer deadline and hence almost everywhere. For a sequence approaching the ideal, the time containing any fixed positive fraction of a fixed nonzero input must tend to positive infinity. Increasing the final integration time first always recovers the full action. The limits do not commute.

This conclusion is consistent with [33I–J](../ActionScale/ceiling-proof.md). Their hypothesis concerns scalar invariance at a deadline. Here a full-record orientation test supplies a direct single-pair inequality and implies a limit even without uniform control of the score defect.

## 3. A family approaching the limit

Cascade $n$ stages as in [37V](mixer-proof.md), $(\partial_t+k)P_1=v$, $(\partial_t+k)P_j=kP_{j-1}$. Retain only the last stage at each rate. Set
$$
M_n=\frac{\Gamma(n-1/2)}{\sqrt\pi\Gamma(n)}=\frac{\binom{2n-2}{n-1}}{4^{n-1}},\qquad a_n^2=\frac2{\pi M_n}.
$$
Use $W_n q=a_n P_n$. The integral of $r^{2n-2}/(1+r^2)^n$ over $r>0$ is $\pi M_n/2$ by the beta integral. Thus each map is an isometry. Causality follows from the stage equations and the causal half derivative. For future-supported $q$, approximate it by smooth functions compactly supported in the open future, then pass to the limit by isometry.

The log-rate rotation of 37V remains optimal by the same translation argument. The unit tone density after the log-rate Fourier transform is
$$
\rho_n(\xi)=M_n\,e^{\pi\xi}\mathrm{sech}(\pi\xi)
\left|\frac{\Gamma(n-1/2-i\xi)}{\Gamma(n-1/2)}\right|^2 .
$$
This follows directly from the Mellin integral in 37V §4. Its larger side is still the positive one. Hence the score is independent of the waveform and
$$
1-c_n=2\int_0^\infty \rho_n(-\xi)d\xi
\sim\frac{2\log 2}{\pi\sqrt{\pi n}}.
$$
The gamma quotient in modulus is at most one by its defining integral and tends to one in modulus at fixed $\xi$ by Stirling's formula. Apply dominated convergence after dividing by $M_n$, using $\int_0^\infty e^{-\pi\xi}\mathrm{sech}(\pi\xi)d\xi=\log 2/\pi$ and $M_n\sim1/\sqrt{\pi n}$. This proves existence of near-perfect designs in the ideal continuum model.

## 4. An explicit cost on a different pulse

Take the unit tent of [37U](cut.md) and deadline one. During its first lobe $v=1$. The stage response is $P_n(t,k)=F_n(kt)/k$, with $F_n$ the unit-rate gamma CDF of shape $n$, by convolving exponentials. Substitution $x=kt$ and integration in time give
$$
S_1^{(n)}=\frac{1}{\pi M_n}\int_0^\infty\frac{F_n(x)^2}{x^2}\,dx
=\begin{cases}
2\log 2/\pi,&n=1,\\
(1-M_n)/[\pi M_n(n-1)],&n\ge2 .
\end{cases}
$$
Here $S_1^{(n)}$ is the amount before normalization to unit total. For $n=1$ integrate by parts and use the exponential difference integral. For $n\ge2$ integrate by parts to get $2\Pr(Y_n<X_{n-1})/(n-1)$ for the integral, with independent unit-rate gamma variables of the indicated shapes. Merge two unit-rate Poisson streams. Among the first $2n-2$ arrivals the first stream must have at least $n$ for its $n$th to precede the other's $(n-1)$st. Symmetry gives probability $(1-M_n)/2$.

Thus $S_1^{(n)}\sim1/\sqrt{\pi n}$ and $S_1^{(n)}/(1-c_n)\to\pi/(2\log2)$ in these pulse units. Divide by $4\log2/\pi$ for the fraction. Equation (1) constrains a **different** test pulse. Applying $1-c_n^2$ indiscriminately to the tent would be a mistake.

## 5. Removing premises

* With future access, $Wq=(q,Jq)/\sqrt2$ and $K(a,b)=(b,-a)$ realize $WJq=KWq$. The early fraction need not vanish.
* Removing contractivity permits gain $1/c_n$ on the skew mixer, restoring the integrated oriented term. It does not turn the two output vectors into equal unit vectors.
* For periodic signals of known frequency $\omega_0$, using mean squared norm over a period, $J$ is delay by $\pi/(2\omega_0)$ on that two-dimensional space. The same two-component construction then uses only the past. There are no nonzero future-supported tests in that space. A sharp start changes the class. No claim that a bounded exact predictor exists on a general finite band follows.
* A receiver that only totals action can take $Wq=q$ and $K=0$. It retains the sharp [33H](../ActionScale/credit-proof.md) prefix and has zero oriented score. A distinct irreversible display, nonlinear response or a preparation with additional known information would require its own analysis.
