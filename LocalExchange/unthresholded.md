# 84N · Three launches with one setting

[Index](README.md) · [Prior work and test design](unthresholded-protocol.md) · [Program](unthresholded.py) · [Data](unthresholded-data.csv) · [Repaired sampling](unthresholded-mixed.csv) · [Reduced integral](unthresholded-profile.csv) · [Fourth port](unthresholded-trials.csv) · [Replay](README.md#replay)

**Launch three separate pulses.** In one experiment reprogram the pitches before every pulse. In the other, hold the pitches fixed for all three pulses, restoring the same initial wave conditions each time. The individual meter rates are identical in these protocols. The probability of three different labels can be hundreds of times smaller in the second.

This statement about labels requires an extra readout law. Use a single excitation per pulse through a prescribed linear network, so that each output probability equals the corresponding wave fraction. In three independent preparations with the **same** prescribed network the chance of labels 1, 2 and 3 in some order is $6q_1q_2q_3$. With three fresh random networks it averages to $6(Eq_1)(Eq_2)(Eq_3)$. In the original classical model one can simply multiply the calibrated continuous readings. No single wave has been turned into three clicks.

![Fresh labels have a nonzero limiting chance of all being different. With a common configuration this chance falls sharply. A fourth meter stays small for sufficiently large separation even when the first three tie.](unthresholded.png)

The central question for the proof is whether an enormous number of very small products can outweigh the rare large ones. The fixed cut in [84L](threemeters.md) cannot decide this. We need to control every spacing separately.

## Result

Keep [84L](threemeters.md) with fixed $m\ge3$, positive $p$, $2\le k\le m$, the same $B_{m,k,n}$ and $\epsilon=T^{-n/(n+1)}$. With $z_1=0$, let
$$
 W_{k,n}=\int_{0\le z_2\le\ldots\le z_k}\ \prod_{j=1}^k Q_j(z)\,dz_2\cdots dz_k
$$
for the limiting populations in [84L, Eq. (2)](threemeters.md). For a specified set $S$ of $k$ distinct ports,
$$
 E\prod_{i\in S}q_i
 \ \sim\ k!\,B_{m,k,n}\, W_{k,n}
 \left(\prod_{i\in S}p_i\right)\epsilon^{k-1}.
$$
For $k$ conditionally independent labels on a shared setting, multiply once more by $k!$ to allow all observed orders. The first factorial came from the **hidden** orders. For $k=2$, $W_{2,n}$ is the integral in [84M](metervariance.md). In both experiments the center remains an allowed outcome, counted as failure of the specified port event.

## Ordered tail estimate

Index leaves by increasing $d$ for this proof and let $D_j=d_{(j)}-d_{(1)}$. The following is a bound on populations of frequency-ordered leaves, **without** assuming measured populations are sorted in that order:
$$
 q_0+\sum_{i=j}^m q_{(i)}\le C(1+D_j/\epsilon)^{-2(n+1)/n},
 \qquad 2\le j\le m.
$$
When $D=D_j$ is at most $\epsilon$, increase $C$ and use conservation. Otherwise pick a spacing among the first $j$ at least $D/(j-1)$, separating $h<j$ lower leaves. Stop the outer tracking at $u_*=cD^{1/n}$, with $c>0$ sufficiently small for the final low-block frame of [84K](sharingpair.md). There the ground-state amplitude error is at most $C T^{-1}D^{-1-1/n}$. For the remaining segment the low block $K$ is within $C c^n D$ of the leaf diagonal, so the $h$-dimensional group stays separated by at least a fixed multiple of $D$ and the high center branch by a constant.

Write $\Pi$ for the **full** projection onto this group, $P$ for its low-frame representation and $s$ for sweep coordinate. The low block derivatives satisfy $\|K'\|\le C u^{n-1}$ and $\|K''\|\le C u^{n-2}$. Differentiating $[K,P]=0$ and $P^2=P$ once and twice gives
$$
 \|P'\|\le C u^{n-1}/D,\quad
 \|P''\|\le C(u^{n-2}/D+u^{2n-2}/D^2).
$$
Use the spectral basis only at the point of evaluation. Off-block entries follow by division by gaps, and within-block entries follow from idempotence. The frame and its first two derivatives are bounded.

Use the standard [commutator integration by parts](unthresholded-protocol.md). Solve $[h_{\rm full},X]=\Pi'$ with only entries between the group and its complement. Such a solution exists since $\Pi'$ is off-block. In the moving frame its right-hand side $Y$ is $P'\oplus0$ plus the commutator of the frame velocity with $P\oplus0$. In particular
$$
 \|Y\|\le C(1+u^{n-1}/D),\qquad
 \|Y'\|\le C(1+u^{n-1}/D+u^{n-2}/D+u^{2n-2}/D^2).
$$
The low-low solution has norm at most $C\|Y\|/D$. Differentiating the low commutator bounds its cross entries in norm by $C(\|Y'\|+\|K'\|\|X\|)/D$, and the diagonal blocks by $C\|P'\|\|X\|$ from their vanishing in the moving projection. For entries touching the high mode use the bounded inverse of the high eigenvalue minus $K$ and its bounded derivative. Returning to the original frame adds $C\|X\|$ to the derivative estimate. Since $u^n\le c^n D$, this gives
$$
 \|X\|\le C(D^{-1}+u^{n-1}D^{-2}),\quad
 \|X'\|\le C(D^{-1}+u^{n-2}D^{-2}).
$$

For the exact propagator $U$, the derivative of $U^\dagger X U$ is $U^\dagger(X'+iT\Pi')U$. Consequently the change of $U^\dagger\Pi U$ over the segment has norm at most $(2\sup\|X\|+\int\|X'\|ds)/T\le C T^{-1}D^{-1-1/n}$. Combine with the outer amplitude bound and square. At the endpoint none of the leaves $j,\dots,m$ or the center are in the chosen group. This proves the estimate independent of all smaller spacings. Merely integrating $\|\Pi'\|$ as in 84L would not give this rate.

## Integrability and counting

For any specified $k$ labels their sorted ranks $r_1,\ldots,r_k$ satisfy $r_j\ge j$. Apply the tail bound to each factor from the second onward. For fixed gains the frequency difference $D_j$ is comparable to the corresponding score difference $v_j$ on the full simplex. Use the score variables of [84L, Part 4](threemeters.md), scaled as $v_j=\epsilon H_k(a)z_j$, or $a=1$ in the scale for $k=m$. After taking out $\epsilon^{k-1}$, the density is bounded and the product is dominated by a constant times
$$
 \prod_{j=2}^k (1+z_j)^{-2(n+1)/n}.
$$
This is integrable even on the whole positive orthant. The pointwise limiting response is the one in 84L because the frequency law has derivative $(1+a)^{-2}$ at the tie. Only orders with the requested first $k$ labels contribute. Dominated convergence proves the formula and finiteness. Positivity follows at equal spacings by continuity around $z=0$. The product decays with the same power as the large-deposit event, with a different coefficient.

## Numerical tests and a failed sampler

For $k=m=3,n=4$ the reduced [volume estimates](unthresholded-profile.csv) rise from .10306 at radius 4 to .11179 at 8 and .11181 at 12 at the same spacing. The fine calculation at 8 gives .111798. It uses the rotated-ray program from [84L](threemeters.py) with separate grid and step refinement. This gives a coefficient about 8.02 for three distinct recorded labels at 60/30/10. It is a numerical estimate. [Four-leaf probes](unthresholded-trials.csv) independently vary the last frequency while keeping the first three very close. The small tail need not be monotone.

The [first attempt](unthresholded-data.csv) focused directly on the common point using a rational change of radius. Its weights integrated the constant 1 to **1.4495** on one coarse scramble. At 2048 its two finest estimates of the two-shot score were .01727 and .00228 against roughly .0105 in 84M. Even close agreement on the triple statistic was insufficient to trust this sampling as a general integration rule.

For the [replacement calculation](unthresholded-mixed.csv), in each order $(a,b,c)$ use $v=t_b-t_a$, $z=t_c-t_b$. Then $0\le v\le U=1/(p_b+p_c)$ and $0\le z\le L=(1-v/U)/p_c$. The weight in these coordinates is $2p_1p_2p_3$. Use three proposals with equal numbers of points. First sample uniformly in this triangle. Then concentrate $v$ alone near zero, and finally both gaps, using normalized density $\lambda(1+\lambda/A)/(\lambda+x)^2$ on $[0,A]$ with $\lambda=4b_3(1)\epsilon$. Divide the integrand by the **sum** of the three densities and sum the three separate sample means. The densities cancel in the exact integral. There is no division by an estimated total. With 512 points per order per proposal all total weights are within .00071 of one.

| Duration | Shared, two scrambles | Fresh, two scrambles | Leading shared |
|---|---:|---:|---:|
| 128 | .003383, .003391 | .11072, .11049 | .003409 |
| 512 | .0003572, .0003569 | .10826, .10810 | .0003710 |
| 2048 | .00003947, .00003944 | .10803, .10808 | .00004037 |

These use the whole simplex and the [star solver](sharingpair.py). The orange line is the fresh limiting value $6p_1p_2p_3=.108$. At 2048 the repaired two-shot estimates are .01057 and .01062. The finite curves include both physical and integration errors. Scramble differences are diagnostic, not uncertainty intervals. [Replay](README.md#replay) after the two imported programs. Seeds 84141–2 and 84151–2, plus 10 and 20 for the extra proposals. Norm errors below $10^{-12}$.

**Assessment.** The same law describes moments of a continuous wave and probabilities from repeated single-excitation experiments **if** each excitation samples the same programmed transfer with independent readout. Both interpretations are conventional. The original random hidden wave has no demonstrated memory or reinitialization law. An observation of correlations alone cannot supply it. The next step includes missed records, losses, recovery and dark counts for a finite two-launch test.
