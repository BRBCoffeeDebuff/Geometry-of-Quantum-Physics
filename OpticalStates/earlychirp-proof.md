# 42D · Sharp power of the time–bandwidth product for one static pole

[Guide](earlychirp.md) · [Protocol](earlychirp-protocol.md) · [Numerics](earlychirp-check.md)

## Claim

Let $\mathcal S$ be the [42C pair class](spread-proof.md), with $\Omega\ge8W$, $\Lambda=DW$. Let $Q_\rho(a,b,t)$ be the probability of simultaneous storage of two particles in one passive resonator with constant pitch and decay, read just once. Take the supremum over probability laws $\mu$ of settings independent of the source, or alternatively allow the best setting for each known state. As $\Lambda\to\infty$,

$$
 c\Lambda^{-3}\ \le
 \sup_\mu \inf_{\rho\in\mathcal S}\int Q_\rho\,d\mu
 \ \le\ \inf_{\rho\in\mathcal S}\sup_{a,b,t} Q_\rho(a,b,t)
 \ \le\ C\Lambda^{-3}.
$$

Here $c,C$ are absolute positive constants. The lower bound follows directly from 42C. We prove the upper bound with a **pure** symmetric input from two elementary wave packets. It also holds if only pure inputs are allowed in both extrema. This theorem concerns double storage itself. It does not upper bound information in other outputs, tracking of a moving resonance during a launch, or multiple linked chambers.

## Two comparison packets

Measure time in units of $D$, giving $D=1,W=\Lambda$ and dimensionless carrier still denoted by $\Omega$. Define

$$
 w(s)=\frac2{\sqrt3}(1+\cos4\pi s)\,1_{|s|\le1/4}.
$$

It has unit squared norm, vanishing value and first derivative at both edges. In the earlier slot $s=t+1/2$ and later slot $s=t-1/2$ use respectively

$$
 f(t)=w(s)e^{-i[(\Omega+\Lambda/2)s+\Lambda s^2/2]},\qquad
 g(t)=w(s)e^{-i(\Omega-\Lambda/2)s}.
$$

These disjoint temporal functions are orthonormal on the full line. Temporarily allow both frequency signs and set $\Phi=(f\otimes g+g\otimes f)/\sqrt2$. For one packet $h$ the storage amplitude is

$$
 B_h(t)=\sqrt{2b}\int_{-\infty}^t e^{-(b+ia)(t-u)}h(u)\,du.
$$

The pair amplitude is $\sqrt2 B_f B_g$. Before time $1/4$ it vanishes. Afterwards the first packet is over and its amplitude has decayed for at least $1/2$. Constants in the following estimates are uniform in all three controls.

## The two pitch regimes

For $a\ge\Omega$, the second packet is detuned by at least $\Lambda/2$. One integration by parts on its possibly incomplete interval bounds its amplitude by $C_1\sqrt b/\Lambda$. The product of $w$ and the backward decay factor has uniformly bounded variation since the latter is monotone between zero and one. Include the upper endpoint term.

For the first packet factor out the decay since the end of its slot. The remaining phase has second derivative $-\Lambda$. The [usual oscillatory bound](earlychirp-protocol.md) gives $|B_f|\le C_2\sqrt b\,e^{-b/2}/\sqrt{\Lambda}$. To see this directly, remove a region of length at most $2/\sqrt{\Lambda}$ where the absolute phase slope is below $\sqrt{\Lambda}$. On either remaining interval integrate by parts against the monotone reciprocal slope. Its maximum and total variation are at most $1/\sqrt{\Lambda}$ on each interval. The bounded amplitude and variation give the claim. Hence the pair amplitude is at most $C_3 b e^{-b/2}\Lambda^{-3/2}$.

For $a<\Omega$ the whole first packet is detuned by at least $\Lambda/4$. Integrate twice, using the two endpoint conditions. With phase derivative $p$ and amplitude $q=w(s)e^{b(s-1/4)}$, the terms after two integrations have absolute integral bounded by

$$
 \int\left(\frac{|q''|}{|p|^2}+\frac{3\Lambda|q'|}{|p|^3}
       +\frac{3\Lambda^2|q|}{|p|^4}\right)ds
 \le C_4(1+b)^2/\Lambda^2.
$$

Thus $|B_f|\le C_5\sqrt b\, e^{-b/2}(1+b)^2/\Lambda^2$, and $|B_g|\le1$ by the unit norm of the exponential row. All products of the displayed powers of $b$ and the waiting factor are bounded on $b>0$. The uncoupled case has zero storage. Squaring gives the uniform $O(\Lambda^{-3})$ bound on the comparison pair.

## Enforcing positive frequency with a controlled error

A nonzero strictly positive-frequency wave cannot have these exact time slots. In frequency, multiply each packet by a real taper $\chi$ that is zero up to $\Omega-8\Lambda$, linear up to one at $\Omega-4\Lambda$, and one above. This leaves only positive frequencies. Denote the new **normalized** pair by $\Phi_+$, obtained by applying $\chi\otimes\chi$ to $\Phi$ and normalizing once. No separate orthogonality assumption is needed after filtering.

For $x\le\Omega-4\Lambda$ the spectral phase slope in magnitude is at least $q=\Omega-\Lambda/2-x\ge3.5\Lambda$. A third integration by parts bounds either packet's Fourier magnitude by $1300/(\sqrt{2\pi}q^3)$. In detail, writing $\alpha=\Lambda/q\le2/7$, the coefficient after extraction of $q^{-3}$ is bounded by

$$
 |w''(-1/4+)|+|w''(1/4-)|+\|w'''\|_1+
 6\alpha\|w''\|_1+15\alpha^2\|w'\|_1+15\alpha^3\|w\|_1<1300 ,
$$

where derivatives are taken inside the slot. This follows by differentiating the twice-integrated expression divided by $p$ once more, retaining its endpoint values. Thus the discarded norm per leg is at most $\delta=1300/[\sqrt{10\pi}(3.5\Lambda)^{5/2}]$. Orthogonality before filtering bounds the error for each single-leg operation on $\Phi$ by $\delta$. By contraction and the triangle inequality the unnormalized pair differs by at most $2\delta$, and $\|\Phi_+-\Phi\|\le4\delta$. Every two-particle row has norm at most one. The amplitude correction is uniformly $O(\Lambda^{-5/2})$.

For $\Lambda\ge32$, the new marginal rms time is bounded by $(3/4+1/(4\Lambda))/(1-2\delta)<1$, since differentiation of the spectral taper contributes at most its Lipschitz constant. The frequency bound is

$$
 \frac{\sqrt{(3\Lambda/4)^2+16\pi^2/3}}{1-2\delta}<\Lambda,
$$

using $\|w'\|^2=16\pi^2/3$ and the largest instantaneous offset. Both claims apply in each leg. Positive-frequency projection therefore preserves the required exponent and the two calibrated moment constraints.

## A setting attaining this order on the example

At $a=\Omega+\Lambda/2$, $b=1/2$, $t=1/2$, the first integral has a nondegenerate stationary point at the slot center. With its decaying envelope, stationary phase gives magnitude $w(0)e^{-1/2}\sqrt{2\pi/\Lambda}+o(\Lambda^{-1/2})$. The later integral ends at its center and has magnitude $w(0)/\Lambda+O(\Lambda^{-2})$ by the endpoint term. The factors $\sqrt{2b}$ are one. Consequently $\Lambda^3 Q\to4\pi w(0)^4/e\approx131.50$. The taper correction vanishes at this scale. This verifies a feasible setting, with no assertion that it maximizes the constant.
