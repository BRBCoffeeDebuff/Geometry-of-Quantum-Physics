# 29B · Testing the answer against the wave that gave it

[Research plan](../RESEARCH_PLAN.md) · [Prior work and protocol](clock-protocol.md) · [Implementation](clock.py) · [Numerical comparison](clock-data.csv)

A faulty meter can be remarkably persuasive. Suppose the source has mean occupation one. The meter ignores every pulse and samples a fresh answer from the known source distribution. It gets **every histogram bin exactly right**. It gives the wrong label on about 69% of trials.

A small reference clock can expose this. It has two branches, so it can show a relative phase. Let only one branch turn with the wave for a randomly chosen fraction of a cycle. Keep the reference while the meter reads the wave. Turn the reference back by the amount the meter's answer predicts. If it returns to its starting state the test is quiet. The orthogonal output is an alarm.

![Correct and independent reports have the same histograms but different joint patterns. The probability of an alarm is one half at every wrong integer.](clock.png)

**On a phase-randomized input, twice the alarm rate is exactly the fraction of wrong integer assignments**, under the trusted rotation and independence assumptions below. The procedure works even when the meter absorbs the wave. A single quiet result can be wrong. An ensemble of results estimates an error rate.

## Three examples at the same mean energy

Prepare an oscillator as in [29A](loop.md) and independently randomize its initial phase through a full turn without passing the angle to the detector. On each fresh run use a second, independent random probe angle between zero and π. Report integer labels relative to the candidate spacing $E_*$ fixed in advance.

| Device rule | Wrong integer | Alarm |
|---|---:|---:|
| Reports the clock level | 0 | 0 |
| Half the time says zero, otherwise doubles the level | 63.21% | 31.61% |
| Draws a fresh sample with exactly the correct histogram | 69.15% | 34.57% |
| Always reports one | 63.21% | 31.61% |

The last two 31.61% results arise in different ways. This binary check gives an error rate, with no identification of the entire mechanism. The [sample simulation](clock-sample.csv) gave 34,531 alarms in 100,000 independent trials for the fresh redraw. Its expected sampling standard deviation is .1504 percentage points in the rate. The fitted model uses no alarm data.

## What the apparatus must supply

Measure in a rotating frame where the reference level contributes zero phase. A controlled delay or calibrated dispersive interaction must implement the relative angle $n\theta$ on level n, with identical spectator evolution on both branches. A literal laboratory delay may also change the waveform, loss or detector timing. Calibrate those differences. Keep the probe isolated until after the independent device has returned its label. A blank or saturated reading is a failure if it cannot be assigned in the declared range. Use a fresh fair alarm bit for such a failure to preserve the factor of two. Log and report those failures separately. A genuine zero reading is retained as zero.

This clock requires its own calibration. For example, a 1% excess rotation rate gives about .0082 false-alarm probability on level 10 with perfect labels. At level 100 that probability is **.5**. A clock of limited bandwidth must be tested on its supported levels. An unannounced extra oscillator or a detector that learns the random angle can invalidate the conclusion.

### A practical finite test

For a calibration with levels and assigned labels confined to 0 through 7, choose among $\pi/8,3\pi/8,5\pi/8,7\pi/8$ with equal probability. This gives the exact integer result in range. If the unobserved probability beyond the calibrated input range is at most b, the change in an alarm rate from that tail alone is at most b. For the stated Poisson source the tail above 7 is .00001025. Real sources need an independent upper bound. A device can be forced to report only those eight labels or an explicit failure. A meter that may silently report arbitrarily high labels defeats any fixed finite grid.

A single proposed test distinguishes a mismatch probability at most 1% from one at least 10%. Require externally bounded absolute error .005 in the alarm probability, including the clock, angle selection, preparation, tail, gate leakage, probe readout and missed records. For 290 independently reset trials reject the low-error claim at **eight or more alarms**. Under the null the per-run alarm chance is at most .010, under the stated alternative at least .045. The binomial tails give size at most .009501 and power at least .95110. Other device examples and brightness values are checks, not additional significance tests. The calibration burden is extra. If the error budget cannot be met, no such conclusion follows.

### Keep the analog energy as well

Rounding a report to the nearest integer can conceal a systematic quarter-step error. On another set of runs feed the actual ratio $y=E/E_*$ back into the probe. For real error $d=n-y$, the average alarm probability is

$$
K(d)=\tfrac12\left(1-\frac{\sin(\pi d)}{\pi d}\right),\qquad K(0)=0.
$$

At half a step it is .181690. For every $|d|\ge1/2$, the sinc term is at most $2/\pi$ by bounding the numerator by one. Thus at most $2p/(1-2/\pi)$ of readings are off by at least half a step if the alarm rate is p. This coefficient is attained by mixing exact matches and half-step errors. A quarter-step excess on every nonvacuum trial gives about 3.15% alarms even though every rounded label is correct. Distinguish uncertainty in the independent spacing calibration from errors in the apparatus. If the relative spacing error is bounded by r, a perfectly sharp n-step output can be displaced by $nr$ in this comparison.

## Proof and assumptions

Let N be the dimensionless clock generator after removal of a common phase, with nonnegative integer spectral projections $\Pi_n$. Degeneracies and hidden states are allowed. The preparation satisfies $\rho=\sum_n\rho_n$ with $\rho_n=\Pi_n\rho\Pi_n$. For an arbitrary energy measurement let $F(dy)$ be its positive effects summing to identity. There is no assumption that those effects are projectors or commute with N. The device acts on the system only, has a fixed response independent of the angle and has no access to the retained reference. The test uses the actual statistical law

$$
w(n,dy)=\operatorname{Tr}(F(dy)\rho_n).
$$

It is the distribution obtained by measuring the clock level and then the device on the dephased state. It does not require that a coherent input always possessed one such label.

The trusted joint gate is $|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes e^{-i\theta N}$. Start the probe in the equal superposition. Within each n sector the state remains a product with probe vector $(1,e^{-in\theta})/\sqrt2$. The reduced system state is exactly the original mixture. Measuring the system, tracing out the apparatus and correcting the second probe branch by $e^{iy\theta}$ therefore gives

$$
p=\sum_n\int w(n,dy)\int_0^\pi \sin^2\big((n-y)\theta/2\big)\frac{d\theta}{\pi}.
$$

This derivation uses only the effects, since the system is discarded. The integrand is bounded and nonnegative. The inner integral is K. For integer y this is zero at equality and exactly half everywhere else. No photon distribution or Hilbert-space cutoff entered the identity. A classical lottery of n and a classical rotating pointer sampled by the same cosine analyzer reproduce the result. The conditional photon likelihood and [feedback idea](clock-protocol.md) are established methods.

**Why half a turn?** To give exactly half for every wrong integer requires all positive integer cosine moments of the clock-angle law to vanish. Reflect the law evenly to the circle. All its nonconstant Fourier coefficients vanish, which identifies the uniform probability by density of trigonometric polynomials. Confined to $[0,\pi]$, the law must itself be uniform. No shorter interval starting at zero works in this protocol.

**Finite version.** L equal-weight midpoints $\theta_j=(j+1/2)\pi/L$ give zero mean cosine for integers 1 through $2L-1$ by the finite geometric sum. At $2L$ the alarm is certain and at $4L$ it vanishes. L settings are minimal for exact integration through $2L-1$. With fewer nodes, the square of the polynomial $\prod_j(x-\cos\theta_j)$ has degree at most $2L-2$ and positive integral under the continuous distribution, but zero on all the nodes. The Chebyshev polynomials $\cos(k\theta)$ in $x=\cos\theta$ span those degrees. This is ordinary Gaussian quadrature. See [grid controls](clock-grid.csv) and [rate errors](clock-rate.csv).

**Two invalid extensions.** If an informed dishonest device knows both n and the chosen angle, the report $y=n+2\pi/\theta$ passes the unrounded test yet differs by at least two. If the device responds to coherent superpositions and the input was never dephased, the two branches can change the experiment. The [three-level control](clock.py) gives an alarm probability $2/3$, impossible under the simple factor of two. This is the next question.

## Decision

The controlled clock is additional hardware. It tests a meter against clock labels without requiring the meter to be sharp. A correct assignment may still be an electronic tag, consume energy from a bias source or vanish on reset. The test establishes neither where the energy went nor why a single outcome occurred. It gives the same prediction as conventional quantum measurement theory. A phase-randomized test is substantially easier to interpret than a coherent one.
