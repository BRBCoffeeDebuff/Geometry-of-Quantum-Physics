# Three late phases after a reversible count interaction

[Reader](lateword.md) · [Checks](lateword-check.md) · [Literature and protocol](lateword-protocol.md)

## A coherent benchmark and an elementary obstruction

Label slots $j=0,1,2$. Generate uniform independent $b,h\in\mathbb Z_3$. Use the representative $s_j\in\{-1,0,1\}$ congruent to $b+jh$ and phase $\alpha s_j$, $\alpha=2\pi/3$. Guess $h$. Draw this word after reversal, independently of the input, apparatus, assignment and all previous events. No timing or extra channel may carry $b,h$ or the individual settings. Each single symbol is uniform even given $h$. A message depending on only one preselected slot and arbitrary independent information gives success at most $1/3$. This part is an application of [single-particle communication games](lateword-protocol.md).

Prepare the equal coherent signal $\sum_j|j\rangle/\sqrt3$. For a local meter initialize $(|0\rangle+|1\rangle)/\sqrt2$ and on occupation reverse the sign of its second component. The count branch measures all active meters in the plus/minus basis, giving one minus. In the other branch do not measure. Invert the controlled signs, apply the three phases, and use the Fourier analyzer with entries $e^{-i\alpha kj}/\sqrt3$. The amplitude at exit $k$ is $e^{i\alpha b}\mathbf1_{k=h}$. This assumes orthogonal occupied arms and the quantum occupation coupling. It is a comparator, not a derivation of those assumptions.

Undoing only a fraction $u$ of the controlled angle leaves conditional meter overlaps $\sin^2(\pi u/2)$ between distinct arms. Indeed two meters differ and the overlaps are complex conjugates. The correct probability is $(1+2\sin^2(\pi u/2))/3$. Any orthogonal unreversed copy gives zero off-diagonal terms. Ordinary identical classical complex amplitudes on the three arms give the same ideal Fourier **intensities**. This calculation does not turn intensities into clicks.

## The joint test with definite fractions

The alternative is [55J](equalsteps-proof.md) with a nonnegative classical division $x_j$ summing to one, fixed before the delayed branch choice. The writing and its exact inverse leave this division unchanged and restore a shared detector state independent of the division. The branch cannot reroute the signal. On a uniformly assigned triple of at least four sites, let $p$ be the count failure probability, $B$ the writing meter's mean absolute order and $L$ the share at the unique report, zero on failure. Then

$$
R=p+\sqrt{6p(1-p)},\quad
D=\min\{2/3,\sqrt{2B-1+2R}\},\qquad E(1-\max_j x_j)\le D .
$$

This follows from $L\le\max_j x_j$ and 55J. A negative radicand already excludes the model. Use the same distribution in the other branch by independent random choice. No joint physical measurement of count and return is assumed.

Allow the reader all assignment and fraction data, all shared quantum memory and an arbitrary joint decoding operation. The largest arm $J$ may even reveal $s_J$ exactly. The other two sites may encode their settings by local rotations $\exp(i\alpha x_js_j H_j)$ acting on the restored state. Here the subscript denotes the physical site in slot $j$. These generous extra encoders need an independent calibration unless they are the writing generators themselves. An amount-dependent scalar phase on a definite branch is invisible. An independent propagating wave carrying all settings is outside the alternative.

Let $V$ bound half the spectral width of each such $H_j$. Alternatively let $A$ be the mean, over a uniform site, of $\operatorname{tr}(\rho_l|H_l|)$ on the original local state, using the chosen generator origin. This $A$ is dimensionless. The correct probability $S$ satisfies, for whichever budgets apply,

$$
\boxed{S\le \tfrac13+\min\!\left\{\frac{4\pi}9 V D,\quad
\sqrt{\frac{8\pi}9\,0.725\,A D}\right\}.}
$$

Cap the right side at one. For identical writing and phase generators $A=B$. The statement concerns this coupling of the phase control to the fraction, not arbitrary devices with a quantum input. The coherent benchmark's phase is applied to a superposition of occupations, with no preselected $J$.

**Proof.** Delete the two small-arm controls. Conditional on the fractions and assignment there is only the largest symbol, so the baseline success is at most $1/3$. Purify the restored state. The change in any success probability is bounded by the trace distance between the two output states. The common operation on the largest arm cancels. For the spectral-width version subtract the center of each spectrum, which changes only global phase. Vector displacement is bounded by $\alpha V\sum_{j\ne J}|s_j| x_j$ by integrating the generator. Average using $E|s_j|=2/3$.

For the absolute-order version the squared trace distance is at most twice one minus twice the real overlap. The other two controls commute. In their joint spectral distribution apply $1-\cos t\le0.725|t|$ from [55J](equalsteps-proof.md). Thus the squared distance is at most $2(0.725)\alpha\sum_{j\ne J}|s_j| x_j\operatorname{tr}\rho_j|H_j|$. Conditional on the ordered amounts each slot is uniformly assigned and independent of the memory. Taking expectations and then the square root proves the result. The proof remains valid with a spectator system and arbitrary setting-independent postprocessing. A bound on the writing meter alone cannot pay for a different encoder.

## Why a tiny share cannot be disregarded

For $n\ge10$ take $(1-2/n,1/n,1/n)$ and write with [55J's two-input optimum](equalsteps-proof.md) at gap $1-3/n$, giving $p=0$ and $B=1/(1-\cos(\pi(1-3/n)))\to1/2$. After unwriting, let each site have an independent equal superposition of tag orders $-n,0,n$. On a small arm the three possible tag states become mutually orthogonal by the three-point Fourier identity. The symbols at any two distinct slots determine $h$ when their slots are known. The two small arms suffice even when the large one is inaccessible. The tag cost grows as $2n/3$ and its half-width is $n$. Likewise leaking the random start $b$ and the second slot symbol makes the game trivial. Neither is a contradiction of the calibrated bound.
