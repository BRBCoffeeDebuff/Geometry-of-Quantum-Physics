# 38A · A least-cost completion and a simultaneously fastest causal receiver

[Reader version](earliest.md) · [Prior results](earliest-protocol.md) · [Checks](earliest-check.md)

## 1. Precise setting

Use the [33I coordinate](../ActionScale/blind-proof.md) $x=q$ in the real space $H=L^2(\mathbb R,dt)$. The measured field $v=f'$ maps to $q$ by $\widehat q=(i\omega)^{-1/2}\widehat v$. Its squared norm is the [least surface action](../ActionScale/boundary-proof.md). The inverse is a causal half derivative on the finite-energy domain. $J$ has multiplier $-i\,\mathrm{sgn}\,\omega$ and $J^*=-J$, $J^2=-I$. Thus $\langle x,Jy\rangle$ is minus the signed area of the corresponding primitives. Write $P$ for times before a deadline, $Q=I-P$ for later times, also on the output. Values right at a single time do not affect the formula.

Assume a causal real isometry $W$ into channels with squared norm integrated over time. $K$ is an instantaneous real skew contraction on those channels, possibly time varying. Require a common calibration
$$
\langle Wx,K Wy\rangle=c\langle x,Jy\rangle \quad\text{for every real }x,y,\qquad 0\le c<1. \tag{1}
$$
Orientation reversal allows negative scores by changing the sign of $K$. The output channels can have arbitrary Hilbert dimension. The input and output clocks agree. A comparison gain above one, a band restriction, an average over an ensemble or a score on selected tones alone are different premises.

For $u=Px$, the sharp bound is
$$
\boxed{\ \|PWx\|^2\le E_c(u):=\min_{a,b\in QH}
\{\|u+a\|^2+\|b\|^2-2c\langle u+a,Jb\rangle\}
=\|P F_\eta x\|^2,\quad \eta=\operatorname{atanh}(c)/\pi.\ } \tag{2}
$$
Here $F_\eta$ is the output pair of [37Z](spiral-proof.md) applied to the original signed field, expressed on $q$ as a single complex coordinate. This **one** receiver attains (2) for all deadlines and all inputs. This is the [minimum-phase principle](earliest-protocol.md) applied to a real area comparison with a free second waveform.

## 2. Every trial pair gives a bound

Take $y=u+a$. Causality gives $PWy=PWx$ and $PWb=0$. Therefore
$$
2\langle Wy,K Wb\rangle
\le 2\|QWy\|\|Wb\|
\le \|Wy\|^2-\|PWx\|^2+\|Wb\|^2 .
$$
Apply (1) and norm preservation. This proves the inequality with **any** trial $a,b$. Even without assuming (1) for all waveforms, the right side computed using the measured comparison and the two full norms is a bound. This argument only needs a receiver with the same outputs for equal pasts, zero response to zero input, and a norm-contractive comparison that cannot move future data into the past. In particular, linearity of the receiver itself is unnecessary for the inequality if the stated norm and pairing identities hold.

With $b=0$ the minimum over $a$ is simply $\|u\|^2$, independent of $c$. The two real trial signals are essential. Combining them into $z=u+a+i b$ is a bookkeeping device. With complex inner product conjugate linear first, the cost is $\langle z,(I+i cJ)z\rangle$. The eigenvalues of the multiplier are $1\pm c$. The minimum is the standard shorted quadratic form and is coercive for $|c|<1$.

## 3. Why a past-only operation attains the minimum

In the complexification of $H$, use the full complex-linear filter with transfer
$$
F_\eta(s)=\frac{\Gamma(1/2+i\eta)}{\sqrt\pi}\,(\tau s)^{-i\eta},
\qquad \Re s>0.
$$
On real inputs its two real components are exactly (1) of 37Z, since $v$ was half-integrated to form $q$. The boundary values at $s=i\omega$ satisfy
$$
F_\eta^*F_\eta=I+i cJ,\qquad
F_\eta F_{-\eta}=\mathrm{sech}(\pi\eta) I .
$$
The second equality is gamma reflection. The powers use the right-half-plane branch of the logarithm. Both filters are bounded analytic there, since $|\arg s|\le\pi/2$. By [Paley–Wiener](earliest-protocol.md) multiplying a future-supported transform by either preserves future support, and translation gives this at every cut. Thus the filter and its inverse are causal and bounded. As $c\to1$ the inverse norm $(1-c)^{-1/2}$ diverges.

The cost in (2) is $\|F_\eta z\|^2$. For $Pz=u$ its past is fixed. Among these complex extensions choose
$$
z_*=F_\eta^{-1}P F_\eta x.
$$
It has $Pz_*=u$ by causality of both maps, and $QF_\eta z_*=0$. This proves the minimum, its uniqueness, and the claimed value. Split $Qz_*$ into its real and imaginary parts for the two real test inputs. These are admissible in the action completion. Exact optimal trials need not have finite field energy, a bounded duration or a modest norm. Smooth approximations of the future parts in $L^2$ suffice for limiting upper bounds. A laboratory witness must account separately for the physical energy, duration and accuracy of preparation.

On real $x$ the complex output represents two real channels. Their squared norm is exactly $\|x\|^2$, since $\langle x,Jx\rangle=0$. The simultaneous turn $Kz=-iz$ gives (1) by taking the imaginary part of the complex pairing. Thus the bound is realized by an allowed receiver without feeding it $z_*$ or using a future setting. It is increasing with the deadline and converges to the total at infinite time.

## 4. Independent elimination in log distance from the cut

Place the cut at zero. On each half-line use positive distance $r$ and transform $h(r)$ into $e^{s/2}h(e^s)$, $s=\log r$ in fixed time units, then take a unitary Fourier transform in $s$. From [33I–J](../ActionScale/ceiling-proof.md), with the past first,
$$
J(\xi)=
\begin{pmatrix} i t&-m\\ m&-i t \end{pmatrix},
\qquad t=\tanh(\pi\xi),\quad m=\mathrm{sech}(\pi\xi).
$$
The diagonal signs interchange under time reflection and $t^2+m^2=1$. For $I+i cJ$, eliminating the future gives the scalar Schur complement
$$
1-ct-\frac{c^2m^2}{1+ct}=\frac{1-c^2}{1+ct}.
$$
For real past $u$ its log spectrum $U$ has even squared magnitude. Averaging opposite signs gives
$$
E_c(u)=\int_{\mathbb R}\frac{|U(\xi)|^2}{1+[c^2/(1-c^2)]\,\mathrm{sech}^2(\pi\xi)}\,d\xi . \tag{3}
$$
This proves strict decrease with $|c|$ on every nonzero past. It lies between $(1-c^2)\|u\|^2$ and $\|u\|^2$. Dominated convergence gives zero as $c\uparrow1$. There is no uniform convergence on all unit pasts since arbitrarily high log frequencies retain their weight. At $c=1$ the infimum is zero, seen by using the trial minimizers for $c<1$ in the unit-score form, since their fitted cross term is nonnegative by the sign choice of $b$. A causal norm-preserving receiver would then vanish through every finite time, an impossibility. At $c=0$ the bound agrees with [33H](../ActionScale/credit-proof.md). Its physical real-continuation nonattainment result concerns finite field energy. Equation (2) is posed in the action completion.

## 5. Controls and failures

A common orthogonal time-dependent rotation of both output components commuting with $K$ leaves their entire profile and all pairings unchanged. The maximizing receiver is not unique. A common delay preserves the full comparisons but reduces the early record on suitable inputs. Advancing the outputs also preserves whole comparisons while violating causality. Allowing gain, take a smaller $c'>0$ and multiply the mixer by $c/c'>1$ to exceed the bound for $c$.

A restricted calibration can miss failure. At a designated cut route the earlier input to a scalar identity channel. Route the future to a separate rotating memory initialized at the cut. Set $K$ to zero on the first channel and the usual turn on the others. This is causal and preserves norm. All pairs supported after the cut pass (1), yet the earlier record is $\|u\|^2>E_c(u)$ for any nonzero past and $c>0$. The missing cross comparisons are an observable premise. No universal delay or spacetime propagation law follows from the inequality.
