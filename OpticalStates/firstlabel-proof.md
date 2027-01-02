# 59L · A maximal guarantee after declaration and two limits before it

[Reader](firstlabel.md) · [Checks](firstlabel-check.md) · [Literature and protocol](firstlabel-protocol.md)

### Definitions and timing

At ticks $0,\ldots,n$ let $X_t$ be the vector of conditional path probabilities given the full registered history $\mathcal F_t$. Require a bounded martingale with $X_0=p=\mathbf1/m$. Ordinary diagonal nondemolition probes have this property even with feedback. The first declared path time $\tau$ is a stopping time, with label $J$ measurable at $\tau$. Keep $\tau=\infty$ for no declaration. An interruption is chosen without changing the histories that would have preceded it. The continuation law used in the proof is the law **without** a destructive test.

Write $e_A=E[1_{\tau\le n}(1-X_{\tau,J})]$, the first-path verification error per launch. At tick $t$ let $e_U(t)$ be the joint probability of no declaration through that tick and a miss on the original equal wave, measured on separately interrupted runs. Let $s_t=\Pr(\tau>t)$. Verification uses [59K](labelaudit-proof.md), with no access to $X$ required by the auditor.

### After the first declaration

For $0<d\le1$,
$$
\Pr\{\tau\le n,\ \max_{\tau\le v\le n}(1-X_{v,J})\ge d\}\le e_A/d .
$$
Stop the nonnegative martingale $1-X_{v,J}$ at the first crossing after the declaration or at the horizon. Conditional on $\mathcal F_\tau$ its stopped mean is $1-X_{\tau,J}$. The crossing event contributes at least $d$ there. Integrate over finite declarations. This is the [usual maximal inequality](firstlabel-protocol.md) applied at the report time.

For sharpness, announce a uniformly random path with posterior $1-e$ on it and spread $e$ equally elsewhere. At the next step give that path probability $1-d$ with chance $e/d$, otherwise 1, preserving the relative proportions of other paths. The mean is unchanged. Both steps are diagonal probes. For example $e=0.001$ and $d=0.1$ give probability 0.01. Removing nondemolition allows a unitary swap after an initially perfect declaration on every launch. No result about a permanent memory follows from the bound.

### What a cumulative clock can test

For the subprobability vector $H_i(t)=\Pr(\tau\le t,J=i)$,
$$
\frac12\sum_i|H_i(t)-p_i(1-s_t)|\le e_A+\sqrt{s_t e_U(t)} .
$$
Indeed replace the announced vertex by $X_t$ on declared runs. Its mean total variation cost is at most $e_A$ by the stopping-time martingale property. Since $E X_t=p$, the remaining discrepancy is bounded by $E[1_{\tau>t}\operatorname{TV}(X_t,p)]$. Apply the [intact projection inequality](labelaudit-proof.md) and Cauchy–Schwarz. If exact at every tick with zero errors, taking differences gives a path law $p$ independent of the declaration tick on finite declarations. The waiting law itself remains free.

A random time audit with mean error $\bar e_U=\sum_t e_U(t)/n$ for $1\le t\le n$ bounds the mean fraction of ticks before declaration with total variation at least $\delta$ by $\bar e_U/\delta^2$. It cannot exclude a single early deviation. Draw a hidden-to-the-decoder but recorded full path revelation uniformly among $n$ ticks with total probability $q$ and delay the public label one tick. Allow that last label at $n+1$. Then $e_A=0$ and $e_U(t)=q(1-1/m)/n$, while a pre-declaration pole occurs with probability $q$. This example uses a decoder that ignores part of the record for one tick.

### A counterexample visible in the clock alone

Take $n$ divisible by $m$, total announcement probability $0<q<1$, and address path $j=1+((t-1)\bmod m)$ on tick $t$. On that definite input reveal with conditional probability
$$
h_t=\frac{m q/n}{1-\lfloor(t-1)/m\rfloor m q/n}.
$$
All other paths have zero revelation probability on that tick. The continuing amplitudes are multiplied by the square roots of the complementary probabilities. A revelation absorbs. By induction each tick removes exactly $q/n$ of unconditional mass from its addressed path. Labels are uniform overall. Each cycle restores equality on survivors. The surviving masses $b_i$ always differ by at most $q/n$ and are bounded below by $(1-q)/m$. The intact test gives
$$
e_U(t)=\sum b_i-(\sum\sqrt{b_i})^2/m
=\frac1m\sum_{i<j}(\sqrt{b_i}-\sqrt{b_j})^2
\le \frac{m^2 q^2}{n^2(1-q)} .
$$
Thus every cumulative discrepancy goes to zero. Yet the total variation between the joint time-label law and the law with the same times and independent uniform labels is $q(1-1/m)$, including the identical no-event mass. It becomes zero on grouping full cycles. The controller addresses paths ever faster as $n$ grows. A bandwidth constraint has not been imposed.

This clock is neither the minimum residual adjustment nor the duration of an adiabatic sweep. The classical equivalent draws an initial path with probabilities $p$, assigns it a permitted tick uniformly with probability $q$, and otherwise has no event. With square-root amplitude updates it gives the same pre-declaration fringes.
