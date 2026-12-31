# 65T · One pulse can reveal a shared phase relation

[Index](README.md) · [Prior work and test design](oneexchange-protocol.md) · [Program](oneexchange.py) · [Data](oneexchange-data.csv) · [Extra level](oneexchange-leak.csv) · [Mixtures](oneexchange-check.csv) · [Trials](oneexchange-trials.csv) · [Replay](README.md#replay)

Imagine the supply and its small reference swapping one unit of energy. Reverse the direction of rotation at random. Does the reference end up excited more often for one sign? This difference can reveal a relation between the two systems before either paid for a record.

One fixed pulse and independent energy readings suffice for the example in [65S](supplytable.md). No path, bit writer, discarded supply or recovery is required. The predicted difference in excitation probabilities is **.49216**. For this energy table any mixture of product states gives at most **.46320**. This bound is sufficient. We have not optimized it.

![Only the diamond is a certified limit at the designated duration. Leaking a fraction of one percent can break an analysis that ignores the additional level.](oneexchange.png)

The right panel is a warning. We prepared a product in the simulation and let **0.45%** of the supply reach one extra level. Giving out-of-range events zero weight in the energy table made the apparent excess .01672, enough to exceed our proposed .015 threshold. Counting them at their assigned weight gave $-.01928$. Discarding inconvenient launches could turn shared phase into spurious evidence for entanglement.

## Direct measurement

Use the harmonic supply with physical levels $l=0,1,\ldots$ and reference $r=0,1$ at equal spacing $\epsilon=\hbar\omega$. Use the actual supply level including the two initially reserved levels in 65S. Define
$$
 H_0=\epsilon(a^\dagger a+|1\rangle\langle1|),\qquad
 H_s=i\hbar\gamma s(a\sigma_+-a^\dagger\sigma_-),
 \qquad \sigma_+=|1\rangle\langle0|.
$$
The raising and lowering operators act on distinct systems. The interaction is Hermitian, commutes with $H_0$ and assumes a resonant exchange with calibrated angular rate $\gamma>0$. Draw $s=\pm1$ uniformly and independently. Fix $\gamma\tau=\pi/8$ so the pair with four total excitations undergoes equal mixing. Reversing the phase of the coupling by $\pi$ changes the sign. The controls and reset are external. There is no claim of free switching.

Read $Z=+1$ for an excited reference and $-1$ for ground. In the ordered sector $(|n,0\rangle,|n-1,1\rangle)$ the interaction rotates real amplitudes by $s\gamma\tau\sqrt n$. Averaging $sZ$ cancels the two initial populations, including the vacuum. The result, also the excited probability at positive sign minus that at negative sign, is
$$
 S=\mathbb E[sZ]=2\sum_{n\ge1} w_n\operatorname{Re}\rho_{n,0\,;\,n-1,1},
 \qquad w_n=\sin(\pi\sqrt n/4). \tag{1}
$$
Different total energies cannot interfere in this readout. The result holds even for a source that has coherences between those sectors. Ordinary quantum evolution gives (1) directly. A classical rotation of paired mode amplitudes gives identical intensity contrasts. The quantum interpretation of separability depends on the two physical factors.

On other randomly assigned preparations measure the initial joint energy table $P_{lr}$. Assign the following weight $D$ to every such launch.

| Supply level | Reference 0 | Reference 1 |
|---|---:|---:|
| 2 | .392 | .392 |
| 3 | 2.440 | .058 |
| 4 | .058 | 2.440 |
| 5 | .392 | .392 |
| All others | 8 | 8 |

Three distinct scores inside the table and one outside suffice. No upper cutoff or prior lower support condition enters. We require the same source ensemble for both settings.

## Bound on a separable source

For any convex mixture of products, including the closure in trace norm,
$$
 \boxed{|S|\le\sum_{lr}D_{lr}P_{lr}.} \tag{2}
$$
Take a product with supply amplitudes of moduli $a_l$ and reference probabilities $1-t,t$. Write $h=\sqrt{t(1-t)}\le1/2$. The absolute signal costs at most $2h\sum_{n\ge1}|w_n|a_{n-1}a_n$. We must therefore prove positivity of the tridiagonal quadratic form with diagonal $(1-t)D_{l0}+tD_{l1}$ and adjacent entries $-h|w_n|$.

**First remove the two outside regions.** Within each exterior region the diagonal is 8 and each edge costs at most $h(a_{n-1}^2+a_n^2)$. The site touching the four rows has at most one exterior neighbor and retains at least $7.5$ on its diagonal. Every other exterior site retains at least 7. Completing the square across each boundary edge subtracts at most $h^2w_n^2/7.5$ from the corresponding outer row of the four, for $n=2,6$. These two edges have $|w_n|<.94$.

**Then remove the two outside rows of the remaining four.** Their diagonal values are now at least $.392-.94^2/30$. For $n=3,5$ one has $w_n^2<.967$. Since
$$
 .392-.94^2/30>.374\times .967,
$$
eliminating either row costs the neighboring row at most $h^2/.374$. To check the elementary sine bounds, the distances of the angles from $\pi/2$ exceed .352 for 2 and 6, and .185 for 3 and 5. Use $\sin x\ge x-x^3/6$ at the latter lower bounds and monotonicity up to $\pi/2$.

**Two rows remain.** The middle coupling has $w_4=1$. Use the two by two calculation of [65S](supplytable.md) with $r=.374$, $b=2.44$, $c=.058$. The trace is bounded below by $b+c-1/(2r)>0$. For the matrix using the worst allowed diagonal subtractions the determinant is at least
$$
 bc-\tfrac14\big[r((b-c)^2-1)-(b+c)\big]^2
 >.00091.
$$
This is the global minimum of the determinant polynomial in $h^2$ over the real line. Additional nonnegative diagonal terms preserve positivity. All inequalities apply to finite truncations with the same constants. Bounded weights and absolute convergence extend them to the full ladder. Convexity and continuity give (2).

## What is learned and what is lost

For the skew .60 state the three nonzero real coherences at $n=3,4,5$ are $.10,.05,.10$. Thus $S=.2w_3+.1+.2w_5=.49215978$ while the weighted table costs .4632. The separable state attaining the **unweighted** maximum in 65S gives .44660841. Its table is identical. Dephasing either state gives zero. [The prior work](oneexchange-protocol.md) already uses population changes to see correlations. Our calculation tests all separable mixtures with the measured table, including for a specified example with positive partial transpose.

The pulse cannot universally replace the earlier interference test. Keep the worked diagonal. Put a single real coherence of .04 on edge 3 or on edge 4. Both are positive preparations with the same value of $g$ but different $S$. Conversely a coherence of $.04w_3$ on edge 4 matches the first signal while changing $g$. More dramatically, $w_{16}=0$. A positive equal superposition on the pair with 16 total excitations and its fully dephased mixture have identical populations and exchange signals, while $g$ differs by $1/2$. This failure is exact and persists at unlimited sampling precision for this setting.

## Reproduction and experimental limits

Run **python3 -B oneexchange.py**, seed 65020. It exponentiates the full coupling matrix up to one extra oscillator level, sufficient by excitation conservation for any tested input. The program checks energy commutation, norm, signs and the analytic response to $10^{-10}$, uses rational arithmetic for the bound, tests [200 random mixtures](oneexchange-check.csv), and varies [duration](oneexchange-data.csv) and [leakage](oneexchange-leak.csv). Leakage here extends the positive supply amplitudes of the first product in the 65S mixture into level 6 with probability $e$, multiplying the original amplitudes by $\sqrt{1-e}$. The comparison remains separable throughout. Only the specified pulse duration enters the decision.

Use [the threshold fixed before simulated trials](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a6fa03bd763958fdf73877691ce30462539ba1df). Take two million independent launches per setting. Reject separability only when the measured mean signed inversion minus mean energy weight exceeds .015. Predefine zero score for invalid pulses and weight 8 for unresolved energies. Keep all attempts. Independently bound overall adverse bias by .003 including wrong energy bins, losses, phase and duration drift, sign errors, reference readout, state changes between settings and additional modes. In particular a high level wrongly assigned an interior weight is dangerous. Check the rotations on prepared sector inputs, using a known relative phase for the quadrature, and interleave dephasing and sign controls. Probabilities on pure energy inputs alone cannot calibrate that phase.

For the ideal means, the two observed range lengths are at most 2 and 8. The one-sided sampling bound is
$$
 \exp\big[-2(2\,000\,000)(.015-.003)^2/(4+64)\big]<.000210.
$$
At the specified target gap .02895978 the corresponding missed rejection bound is below .000855. Both need the independent calibration guarantees. The [simulated excess](oneexchange-trials.csv) was .030159 for the target. The separable example, extra level, dephasing, quarter-turn phase error, stuck sign and invisible pair all failed to reject. The scans and controls are diagnostic only.

This is a shorter test of one preparation. It assumes a known exchange interaction, energy spectrum, tensor factors and binary measurement. It cannot tell us which detector fired, why an energy gap exists, or why a record remains after the interaction is over.
