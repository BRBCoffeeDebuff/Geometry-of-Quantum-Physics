# 39E · A bounded source check

[Reader](bright.md) · [Proof](bright-proof.md) · [Comparison fixed before the calculations](bright-protocol.md)

## One prospective comparison

Use a common source at frequency $E_0/\hbar$ and a receiver with the kinetic scale $E_0$ in [39D](smooth-check.md). Under the quantum specification the input is one photon and the receiver starts in the zero momentum state. Under the competing canonical wave specification permit arbitrary incoming action and phase. Match the frequency, kinetic curvature, coupling and externally delivered program. The two predictions are for a single trial protocol. They are distinct physical state models. All outcomes are local.

Use a loss-characterized switch after preparation. Randomly interleave 132 launches per setting. The receiver arm runs the [39B matched sweep](chirp-check.md) at $g=1/128$ and scores a momentum rise of at least half the reference unit. The monitor arm measures incident mode energy destructively and scores anything above $2.5E_0$, with overflow counted as high. An ideal number-resolving monitor registers three or more quanta there. Record raw data and times in both arms, including saturation flags, missed runs and ambiguous values. The test needs no estimate of an unbounded mean.

Let $\widehat D$ be the receiver fraction minus the monitor fraction. The classical ideal has $D\le0$ by [the pointwise inclusion](bright-proof.md). For the one-photon preparation, conventional quantum mechanics gives receiver probability 0.490982 from [the previous calculation](chirp-data.csv) and monitor probability zero. The contrast is known from that earlier work. This is a design for future measurements with no acquired data.

* Challenge the classical specification if the smallest possible $\widehat D$ exceeds 0.25. Challenge the calibrated one-photon specification if the largest possible $\widehat D$ is at most 0.25. Thus the integer count difference must be at least 34 or at most 33 respectively. Bracket unresolved values in **both** arms against rejection.
* Assume total bias at most 0.04 in the contrast under each specification. For $m$ independent launches per arm the sum of the one-sided error bounds is at most $2\exp(-m\delta^2)$ by Hoeffding applied to $2m$ independent contributions of range $1/m$, with $\delta=\min(0.25,0.490982-0.25)-0.04$. At $m=132$ this is [below 0.0097](bright-test.csv). The separate mean and phase studies are diagnostic. Do not pool the error rates of the different proposed experiments.
* Calibrate the monitor with independent energy standards, including its response to overload. Bound missed bright events, not just the precision near one unit. Use passive range protection with a monitored overflow path or a documented maximum delivered energy. A monitor that silently rolls over at unknown brightness cannot support this inference. Also check switch losses and isolation, identical source statistics, number purity, pulse harmonics, frequency monotonicity, offset, response time, recovery, momentum readout and dark events. Keep their combined propagated effect within the bias allowance, or withhold the decision. The [sensitivity table](bright-cut.csv) illustrates why a change of starting offset to 0.05 would already defeat this argument at the specified cut. Without a bounded monitor miss probability the comparison is conditional.
* A positive contrast could reject the specified continuous canonical mechanism. It would leave many other optical and detector models viable. A small contrast could reject the specified one-photon apparatus at the calibrated sensitivity. Neither would measure an extra direction of time or resolve quantum measurement.

## Reproduction

From the repository root with the [pinned environment](README.md#replay), retain the 39B output for comparison. No random seed is used.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/bright.py
python3 -B OpticalStates/bright_plot.py
~~~

The [code](bright.py) evolves the real and imaginary field components and the torque, dispensing with an angle at zero amplitude. The [level calculation](bright-cut.csv) compares algebraic inversion with a scalar root of the maximum allowed quadrature fall across 150 settings. The largest discrepancy is below $2.5\times10^{-14}$. No formula for an event probability drives the dynamics.

[Trajectories](bright-scan.csv) sample 32 initial phases per action. [Grid refinement](bright-grid.csv) at action 4.5 gives hit fractions 1/4, 1/8, 1/16 and 3/32. The last number is a grid fraction, without a confidence interval. The [summary](bright-data.csv) gives one numerical construction of a phase-selected mixture in the column **rare_rate**, with the rest of the probability assigned to darkness. Zero there means no sampled hit. It cannot rule out missed starting phases. The column **allowed_cost** records only a necessary condition.

[Independent integration](bright-check.csv) checks the phase giving the largest sampled transfer at each of eleven energies. The laboratory equations use the unrotated complex field, angle and momentum. Against the main solution the largest error is about $1.23\times10^{-8}$ or less at relative tolerance $10^{-11}$, outside target, then below $6.9\times10^{-10}$ at $10^{-13}$. The tighter rotating-frame run differs by less than $4.2\times10^{-11}$. All tested classifications agree, even with the coarser run. [Heavy-tail examples](bright-tail.csv) check why a direct sample average can fail. No simulation establishes a physical detector response.
