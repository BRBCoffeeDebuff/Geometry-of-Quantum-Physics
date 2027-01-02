# 65G · A clock can lose phase without losing mean energy

[Index](README.md) · [Prior work and test design](clockreuse-protocol.md) · [Program](clockreuse.py) · [Data](clockreuse-data.csv) · [Steps](clockreuse-steps.csv) · [Direct search](clockreuse-solve.csv) · [Memory tests](clockreuse-memory.csv) · [Draws](clockreuse-trials.csv) · [Replay](README.md#replay)

A clock with two energy levels is used to read sixteen consecutive pulses. Stop the run after any chosen pulse and measure its energy. Half the time it is on the upper level, just as it was before the first pulse.

**Is it still as good a clock?** No. Reading as strongly as possible each time gives about 55.31% correct signs on average. Planning ahead gives 61.15%. A fresh clock on every trial would give 75%. The energy histograms agree in all three cases.

![The best planned interactions start gently. The clock's upper-level probability stays constant while its coherence declines.](clockreuse.png)

## What the receiver is allowed to keep

Use the [65E](tworeceipts.md) matched bands with independent, equiprobable relative signs $S_j$ and a two-level clock. Start each **block** with the pure, positive equal-amplitude clock. Each pulse is absorbed into a new meter with one of the two allowed energy gains. The meter and answer $Y_j=\pm1$ are settled before the next arrival. The only energetic memory still available is the clock with levels 0 and 1 in gap units. Keep any additional finite, energy-degenerate memory, including past reports, and allow adaptive energy-conserving isometries. All accessible controls are counted. The actual signs are disclosed only after all answers have been fixed.

Within a slot the matched continuous offset causes no extra transitions. Each emitted meter record carries the entire offset $x$. When that meter is set aside, distinct offsets are orthogonal. The pulse sign average deletes the cross term between colors. Upcoming pulses are independent of this entire history. Switching in a phase supply, reusing a meter, postponing answers or exposing the source key would change the problem. A sequence of invariant operations is assumed available. A microscopic timer for that sequence remains to be supplied.

## Exact value

Let $V_j=\mathbb E[S_jY_j]$. Initialize $F_0=0$ and compute from the end of the block,
$$
 F_m=\max_{0\le\theta\le\pi/2}\{\sin(2\theta)+F_{m-1}\cos\theta\},
 \qquad
 \sin\theta_m=\frac4{\sqrt{F_{m-1}^2+32}+F_{m-1}} .
$$
Then
$$
 \boxed{\max\sum_{j=1}^n V_j=\tfrac12 F_n\ \sim\ \sqrt n .}
$$
The single-use visibility and the general phenomenon of reference degradation are [established](clockreuse-protocol.md). The question here is the cumulative reward from an absorbing receiver with a hard two-level limit. A whole string must be correct in [30B](../Absorption/sequence-proof.md), which uses a different objective and fixed payments.

### Why even a receiver with memory obeys the bound

Write $X=\rho_{1,0}$ for the off-diagonal block of the current clock and accessible memory, averaging over source signs already used. Put $C=\|X\|_1$, the sum of its singular values. Orthogonal classical history registers are included in this matrix. By positivity $C\le\sqrt{p_0p_1}\le1/2$ where $p_k$ are the level probabilities. For instance factor the blocks through $\sqrt\rho$ and apply the Hilbert–Schmidt inequality.

Expand $X=\sum_\nu c_\nu |a_\nu\rangle\langle b_\nu|$ in singular vectors in levels 1 and 0, respectively. Fix one summand. Of the four incident columns only low with $a_\nu$ and high with $b_\nu$ have the same total. On these two middle columns call the amplitudes in the other receipt band $\sin\alpha,\sin\beta$ respectively. By amplitudes here we mean norms in the whole band, including all outcome, offset and memory directions. The complementary norms are the cosines. Both angles belong to $[0,\pi/2]$.

* **Current reading.** Sign averaging with the score $S_jY_j$ retains only the interference term. Within the two possible receipt bands Cauchy–Schwarz gives at most $c_\nu(\cos\alpha\sin\beta+\sin\alpha\cos\beta)$ in magnitude. No population term can contribute.
* **Future use.** Without the secret sign, the two incoming colors form an equal mixture. For low input the bottom clock column must stay on level 0 and give a low receipt. Only the low-receipt part of the middle column can keep its coherence with that edge. It has norm $\cos\alpha$. For high input the top clock column similarly forces a high receipt and the surviving norm is $\cos\beta$. Initial diagonal blocks create no new level coherence since changing the level would change the receipt. Thus the contribution to $C'$ after the slot is at most $c_\nu(\cos\alpha+\cos\beta)/2$. Tracing spent systems cannot increase the trace norm of a rank-one cross term beyond the product of vector norms. This follows by duality against a contraction on the remaining space. Any observed history can be copied to a degenerate register before this trace.

For $\theta=(\alpha+\beta)/2$ the surviving factor is at most $\cos\theta$. Apply the triangle inequality over singular vectors. For every $F\ge0$ this gives
$$
 |V_j|+F C'\le C\,\max_\theta\{\sin(2\theta)+F\cos\theta\}.
$$
Starting with $F=0$ on the last step proves the bound by induction, including adaptive devices. It does not assume that forgetting earlier reports is optimal.

### A receiver that attains it

With $m$ slots left, set $\alpha=\beta=\theta_m$. Use the [symmetric and antisymmetric pointer convention](tworeceipts.md) on the two incident colors at all levels, including the edges. Use positive receipt amplitudes and keep no extra memory. The current score is $C\sin(2\theta_m)$ for positive real coherence. Tracing the settled pointer and meter leaves coherence $C\cos\theta_m$ and preserves equal level probabilities. Both inequalities are equalities. The schedule needs no knowledge of earlier signs or answers. Measure clock populations on separate stopped blocks because reading them after every pulse would itself erase phase.

Differentiation gives $4\sin^2\theta+F\sin\theta=2$ at the maximum. The recurrence increases without bound because for any finite $F$ a small positive angle strictly improves on zero. As $F$ grows the maximizing sine is $2/F+O(F^{-3})$. The new value is $F+2/F+O(F^{-3})$. Successive squared values therefore differ by a quantity tending to four. Summing proves the asymptote.

The same proof also gives a simple check without choosing a schedule. Each summand has $\sin(2\theta)\le2\sin\theta$. Applying the triangle inequality to the two components $V_j/2,C'$ yields $V_j^2/4+(C')^2\le C^2$. Consequently $\sum V_j^2\le1$. This is weaker at finite lengths but already excludes a sustained positive contrast. Mean energy conservation alone cannot give that conclusion.

## Predictions and checks

At 16 pulses the first middle-column exchange probability is .06434. It increases to .5 on the last pulse. A receiver always choosing .5 gets $V_j=2^{-(j-1)/2}/2$. Its total contrast tends to only 1.70711. The planned sum is 3.56823 at 16 slots and 255.977 at 65,536.

| Receiver | Expected contrast per pulse | Simulated mean | Estimated standard error |
|---|---:|---:|---:|
| Planned | .22301 | .22274 | .00220 |
| Strongest immediate reading | .10628 | .11004 | .00288 |
| Inspect the energy after every strong reading | .03125 | .03013 | .00176 |
| Replace the clock every time | .50000 | .50019 | .00152 |

Run **python3 -B clockreuse.py**, seed 65007. The conditional simulation samples both receipt and pointer, then propagates the resulting normalized clock state. An independent density-matrix sum discards the outputs. Direct numerical optimization with separate angles on the two columns at each slot reproduces the recurrence through eight slots in the tested cases to $2\times10^{-14}$. Another 128 random instruments with memory dimensions up to six check the one-step trace-norm bound. The proof covers other finite dimensions. The ordinary quantum calculation propagates four outcome branches per pulse. The same normalized mode intensities describe a linear optical representation of a whole branch tree. That representation alone supplies no rule that feeds a single branch forward.

Use 20,000 independent **blocks** of sixteen. Average the sixteen signed answers within each block. Keep all sixteen places even after a failure. Assign invalid answers zero, retain the failure flags and charge any later disturbance to the systematic budget. Check energy, mode purity, sign isolation, fresh independent blocks, meter separation, electronics, extra drive fields, recovery and timing. Bound combined bias by .015. Reject above .298014231 per slot. The block average has range length two regardless of correlations. The one-sided sampling bound is $\exp[-2(20000)(.06)^2/4]=e^{-36}$ plus calibration risk. Even with adverse bias the reset control misses rejection with probability below $e^{-349}$. A rejection would test the closed, bounded receiver and secrecy of the signs. It would not imply a failure of quantum mechanics.

This prices phase **relative to the original clock**. What if we only ask whether the sign changed between two successive pulses?
