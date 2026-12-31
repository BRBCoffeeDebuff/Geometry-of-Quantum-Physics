# 26P · One dephasing curve, many stopping laws

[Reader account](deadline.md) · [Originality and frozen comparisons](deadline-protocol.md) · [Previous conditional theorem](watch-proof.md)

## 1. Experiment and a sharp counterexample

Use time in units of the nominal off-diagonal decay time. The system is an arbitrary two-path qubit. A classical controller draws a nonnegative rate schedule $g(t)$ independently of the system and records the setting. The observer interpreting a record has the setting. Someone examining just the unread channel has no access to the draw. The schedule continues unchanged when a fresh state replaces the system. No feedback from the observed current, coherent phase noise or hidden quantum memory is assumed. The instantaneous measurement is the efficient Gaussian monitor of [26O §5](watch-proof.md#5-realization-and-failed-alternatives). Conditional on the schedule, over an interval $[s,t]$ it has
$$
A(s,t)=\int_s^t g(v)\,dv,\qquad Z(s,t)=e^{-A(s,t)} .
$$
The populations are unchanged and the off-diagonal entry is multiplied by $Z$. Independent fresh probes compose these factors. Half the log odds move in the Brownian clock $2A$. Infinite integrated rate means the continuous limit from the left, extended at the endpoint by the resulting sharp path measurement. This is an ideal limit of instruments, not a bounded Hamiltonian implementation.

Fix $\alpha>0$. Draw $D$ with density $d^\alpha e^{-d}/\Gamma(1+\alpha)$ on $d>0$. Set
$$
g_D(t)=\begin{cases}\alpha/(D-t)&0\le t<D,\\0&t\ge D.\end{cases}
$$
The integrated strength is $-\alpha\log(1-t/D)$ before $D$, diverges at $D$, and remains infinite when counted from launch. Thus $Z(0,t)=(1-t/D)_+^\alpha$. For the unread channel,
$$
\mathbb E Z(0,t)
=\frac{1}{\Gamma(1+\alpha)}\int_t^\infty(d-t)^\alpha e^{-d}\,dd=e^{-t}.
$$
This is the [known survival mixture](deadline-protocol.md#prior-work-before-calculation). It gives the **same complete channel** as constant monitoring for every launch state and time, including a spectator reference entangled with the system. Equality follows by linearity on all four matrix units. It does not assert equality of the probes or of multitime experiments.

For every prior in the interior, the conditional posterior stays interior up to $D$ and converges almost surely to an endpoint as $t\uparrow D$. This follows by the infinite-clock representation of Note 26O. Extending continuously gives exact certainty at the finite time $D$ with probability one and mean time $1+\alpha$. A realized record can have a unique limiting sign under the imported probability measure. This does not explain physically why any particular record occurs. The cost of this conclusion is infinite integrated strength per completed run. In fact $\mathbb E g_D(t)=\infty$ for each fixed $t>0$, by integrating near $d=t$ from above. The ordinary mean interference has a perfectly finite derivative. Differentiating a mean coherence is a poor substitute for bounding the hardware.

**Sharp extremum for certainty from a single launch experiment.** If a record sometimes identifies either path with zero error, then that event has disjoint likelihoods for the two inputs. On the remaining event Cauchy–Schwarz bounds the record affinity by $\sqrt{r_A r_B}$ for unresolved probabilities $r_i$. For an equal prior the unresolved fraction obeys $|\lambda|\le\sqrt{r_A r_B}\le(r_A+r_B)/2$, with $\lambda$ the unread channel multiplier. This is the familiar unambiguous discrimination limit. In the schedule model the certainty time is independent of the input and the same conclusion for any interior prior follows directly from $Z\le1$ and $Z=0$ upon certainty. Consequently
$$
\Pr(\text{certain by }t)\le1-e^{-t}.
$$
A Poisson projective jump reaches this curve exactly. The continuous family above approaches it at every fixed $t$ as $\alpha\downarrow0$, since $D$ converges in law to a unit exponential. For $\alpha=1$, the fraction is $1-e^{-t}(1+t)$. Constant finite monitoring gives zero. A confidence threshold has a different distribution.

## 2. Restarting the system alone

At age $s$, prepare the equal coherent superposition and read its constructive port after duration $h$. Retain all runs, including those whose deadline already passed before the new input. For a fixed draw $d$ the conditional coherence factor is
$$
Z(s,s+h)=
\begin{cases}
1 & d\le s,\\
0 & s<d\le s+h,\\
(1-h/(d-s))^\alpha & d>s+h .
\end{cases}
$$
This is the consequence of switching the monitor off at its deadline. Dividing a pair of unconditional decay curves would give the wrong prediction. At $\alpha=1$ integrate the last case against $d e^{-d}$. Writing $v=d-s$, its integrand becomes $e^{-s-v}(v-h+s-sh/v)$. Thus
$$
C(s,h)=\mathbb E Z(s,s+h)=1-(1+s)e^{-s}
+e^{-s}\left[(1+s)e^{-h}-shE_1(h)\right],\quad
E_1(h)=\int_h^\infty e^{-v}\frac{dv}{v}.
$$
For $s=0$ this is $e^{-h}$. For fixed $h>0$ it tends to 1 at large $s$. The measured constructive port rate for an ideal balanced recombiner is $(1+C)/2$. At $s=h=1$ the predicted change relative to a freshly initialized monitor is $0.04316270$. The sign need not be positive at other ages.

**Smooth alternative.** Sample either sign with probability one half. Set $Z_\pm(0,t)=e^{-t}(1\pm c(t))$ with $c(t)=0.8(1-e^{-t})$. These are generated by smooth nonnegative rates $1\mp c'(t)/(1\pm c(t))$ between 0.2 and 1.8. The mean matches the exponential exactly for every $t$. The restart coherence is
$$
e^{-h}\frac{1-c(s)c(s+h)}{1-c(s)^2}.
$$
At $s=h=1$ this gives a port difference of $-0.02325036$. A bounded random apparatus can have memory without ever creating finite-time certainty. A constant rate or a continuing memoryless Poisson jump gives zero difference if the restart is independent of the past.

## 3. Limiting the strength

Replace $g_D$ by $\min(g_D,L)$ before $D$, keeping the switch-off. Now each path has finite total evidence forever and exact certainty has probability zero. For $0<\alpha\le1$ the launch error is uniformly bounded,
$$
0\le \mathbb E Z_L(0,t)-e^{-t}\le
\frac{e^{-\alpha}}{\Gamma(1+\alpha)}
\left(\frac{\alpha}{L}\right)^\alpha.
$$
Indeed, for any $d$ the difference starts at zero, increases during clipping and stays constant after the deadline. During clipping $Z_L$ decreases at rate $L Z_L$, itself decreasing. The magnitude $\alpha d^{-\alpha}(d-t)^{\alpha-1}$ of the ideal derivative is nondecreasing and at least the initial clipped derivative. At $d\ge\alpha/L$ the residual is exactly $e^{-\alpha}(\alpha/(Ld))^\alpha$. For smaller $d$ the residual $e^{-Ld}$ is at most this bound by maximizing $x^\alpha e^{-x}$ at $x=\alpha$. Integrate over $d$. At fixed $s,h$, bounded convergence also gives convergence of the restart signal. At $\alpha=1,L=256$ the uniform launch error is below 0.001438 in amplitude, yet the port gap is still 0.04459.

The small-power and large-cap limits are not uniform in each other. The mathematical near-saturation by extremely small $\alpha$ concentrates the required measurement into a very short interval. A finite cap eliminates the claimed exact decision regardless of how well mean interference matches.

## 4. What a collection of restart experiments can identify

**All scales.** Within the stated independent-rate model, suppose $C(s,h)=e^{-h}$ on every subinterval of $[0,T]$. It suffices to check all dyadic cells, including the whole interval. Then $g=1$ almost everywhere, almost surely. No a priori integrability of the random total rate is necessary.

For partitions into $n=2^k$ equal cells $I_j$ of width $\Delta$, let
$$
L_n=\sum_j\left(1-e^{-\int_{I_j}g}\right),\qquad
\mathbb E L_n=n(1-e^{-\Delta})\to T.
$$
For any fixed truncation $g_m=\min(g,m)$, use monotonicity and $1-e^{-x}\ge x(1-e^{-m\Delta})/(m\Delta)$ on $[0,m\Delta]$. It follows that $\mathbb E\int_0^T g_m\le T$ on passing to the fine-grid limit. Monotone convergence yields $\mathbb E A(0,T)\le T$. Jensen and the exact whole-interval coherence give the reverse inequality, with equality only for constant total $A(0,T)=T$ almost surely. Repeat on every dyadic cell and intersect the countably many probability-one events. The integral agrees with length on a generating family, so the rate equals one almost everywhere. This proves the assertion even for a candidate with a singular deadline. It does not apply to a point process of jumps, to complex phase factors or to a schedule that reacts to the preparation.

**Any one finite grid fails.** Fix all permitted intervention times in advance. Independently draw a new local deadline at the left edge of each grid cell in its own elapsed time. A deadline beyond the cell is abandoned when that cell ends. Every interval starting from launch, including those ending inside a cell, has mean factor $e^{-t}$. For interventions restricted to grid points the complete unread quantum process at these times agrees with the constant-rate model. At each new cell the hidden draw is independent of all preceding instruments and any ancillary systems. The conditional average system channel is therefore the same. Induct over cells, even for adaptive actions chosen using earlier system outcomes. Earlier probe records and the controller are **not** provided to that test.

For an uninterrupted preparation and $n$ equal cells over $[0,T]$, the probability of certainty by $T$ is
$$
1-\Pr(D>T/n)^n.
$$
The same formula uses a product of survival terms for an unequal grid. At fixed grid it tends to $1-e^{-T}$ as $\alpha\downarrow0$. At fixed positive $\alpha$ it tends to zero as the mesh tends to zero, since $\Pr(D\le\Delta)=O(\Delta^{1+\alpha})$. For 64 cells on one decay time it is 0.007702 at $\alpha=1$ and 0.631951 at $\alpha=0.0001$. These are different apparatus constructions for different grids. A single fixed device cannot pass every refinement with this behavior. Hidden grid resets are an adversarial counterexample to identification, not a realistic account of a detector. Independent draws of the smooth alternative also defeat identification on any fixed grid, with no exact decisions.

**A finite precision statement with a physical cap.** If $0\le g\le L$, $k=L\Delta>0$, the measured cell means are within $\delta$ of $e^{-\Delta}$ and the full coherence within $\delta_0$ of $e^{-T}$, then
$$
\mathbb E A(0,T)\le B=\frac{k}{1-e^{-k}}\,n(1-e^{-\Delta}+\delta).
$$
The convex nonnegative function $f(v)=v+e^{-v}-1$ obeys $f(-d)\ge f(d)$ for $d>0$. Thus
$$
\Pr\{|A(0,T)-T|\ge d\}\le
\min\left(1,\frac{B-T+e^T\delta_0}{d+e^{-d}-1}\right)
$$
by Markov's inequality and $\mathbb E e^{T-A}\le1+e^T\delta_0$. These bounds require simultaneous calibration tolerances. At $T=1$, $L=4$, $n=1024$, $d=0.5$ the exact-grid bound is about 1.38%. Allowing $10^{-5}$ per cell and overall raises it to 11.04%. Finer partitions at fixed error can weaken the inference. [Sensitivity table](deadline-calibration.csv).

## 5. Numerical audit and an experimental test

[Simulation](deadline.py) · [Plot](deadline_plot.py) · [Full control and precision table](deadline-controls.csv) · [Finite grids](deadline-grid.csv) · [Finite tolerances](deadline-calibration.csv) · [Trial counts](deadline-rates.csv) · [Decision](deadline-test.csv)

Numerical integration splits intervals at the physical deadline and at the points where the cap begins to bind. Tightening absolute and relative quadrature targets from $10^{-8}$ to $10^{-12}$ changed no reported restart amplitude by more than $4.0\times10^{-11}$. All available closed-form checks pass to $10^{-9}$, including the held-out times. A separate calculation gives the constructive port probability by assigning two normalized probe vectors of overlap $Z$, tracing the probe from the resulting two-path state and applying the real balanced splitter. This verifies the interference readout. The counted experiment samples the primary deadline as a sum of two independent unit exponentials. It uses the squared outgoing amplitudes to sample a binary port, without using the integrated probability as input. It does not simulate an actual divergence or resolve an infinite history.

**Proposed instrument.** A programmable path simulator can draw the schedule, store a path qubit and expose it to weak probes. For a bounded version calibrate the probe strength independently at each setting and verify the cap, the coherence quadratures and the timing of switch-off. For the primary ideal probability table one can instead encode the net overlap directly with one ancilla. This latter procedure emulates only the final interference test. It cannot test continuous trajectories. Initialize or reprepare the same superposition without leaking the arm or restarting the controller. Freeze the readout phase on calibration runs. Independently measure background, dropped trials, excitation leakage and the transient induced by the reset. Randomize the two ages and interleave ordinary constant-rate controls. Score a yes only for the prescribed constructive result in the fixed gate, with every launch in the denominator. An unexplained missed fraction contributes up to that fraction of rate bias.

The predeclared one-sided comparison tests $P_{\rm aged}-P_{\rm fresh}>0$ for $s=h=1$. For $N$ independent trials at each age subtract $2(\sqrt{\log(400)/(2N)}+0.002)$ from the observed difference. Reject equality only if this lower bound exceeds zero. This uses simultaneous two-sided 99% Hoeffding bands and the independent bias allowance. At the ideal gap 0.04316270, 38,767 trials per group suffice for at least 99% power by putting twice the radius on each rate. The seed-261600 simulation with 100,000 per setting gives 72,617 versus 68,432 yes outcomes, difference 0.04185 and radius 0.01495. The other powers, caps and holdouts are diagnostics. A measured change rejects age independence of this apparatus under its calibration. Drift, a reset disturbance or a smooth change of the apparatus can imitate a memory effect. A null result at sufficient resolution excludes this particular signature. No test here identifies the origin of a single outcome.

Reproduce in the [pinned environment](README.md#reproduction)

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/deadline.py
python3 -B Fields/deadline_plot.py
~~~
