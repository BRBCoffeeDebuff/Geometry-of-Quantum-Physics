# 38S · Distinguish a live rotor and a pure phase imprint

[Reader](moving.md) · [Proof](moving-proof.md) · [Plan](moving-protocol.md) · [Full table](moving-data.csv)

## Prospective test

Prepare the uniform rotor ground mode and one independently verified excitation in a control mode. Apply the moving potential for two revolutions at $g=1/8$, $v=1$, $T=4\pi$ in the [specified units](moving-proof.md). Read the **signed** final momentum, counting $+1$ over every launch. For an engineered ring subject to a programmed field, a calibrated drive amplitude can stand in for the fixed input. That easier experiment does not test a microscopic number coupling. The physical conditional device would require the interaction energy $-2g E_0 G\cos(\theta-t)$, with $G$ the number operator of the control mode. Its number commutes with the Hamiltonian. The drive supplies the work.

The live prediction for $+1$ is 0.99233254. The frozen kinetic prediction is zero. The [fixed decision](moving-test.csv) places the threshold at 0.49616627. Among 11 independent launches, six or more successes challenge the frozen description. Five or fewer challenge the calibrated live model. Require the same answer with all unresolved events counted both ways. With 0.02 adverse bias on each prediction, the one-sided Hoeffding bound on either risk is less than 0.01. Such a small sample only distinguishes these widely separated benchmarks. It cannot establish 99% transfer or distinguish 99.23% from 100%.

Calibrate the rotor spacing, phase speed, pulse time, envelope, initial number, mode purity and sign discrimination separately. For example allocate 0.008 to control error, 0.006 to preparation and 0.006 to readout and drift. A sufficient worst-case control bound at $n=1$ is an integrated supremum potential error below 0.004 by the norm estimate and a conservative factor of two for probabilities. Calibrate any residual free dispersion in the frozen comparator separately. Use a weak probe or mode sorting on separate preparations to check recovery, aperture losses and background. Without bounds on preparation, kinetic control, missed releases and correlations the risk calculation is conditional. None of the precision requirements has been demonstrated here.

Reversal, detuning and higher inputs are diagnostic checks. Input two in particular defeats interpreting a positive test on input one as a universal empty test. An independent mean-work check needs the full signed and squared momentum distributions, an actuator monitor and tail control. It cannot be inferred from the binary counts alone.

## Numerical checks

Use the [pinned environment](README.md#replay) from the repository root.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/moving.py
python3 -B OpticalStates/moving_plot.py
~~~

The [solver](moving.py) and [figure](moving_plot.py) are deterministic. The [time traces](moving-trace.csv) use 300 output times. These are neither independent trials nor steps of the primary solver.

* The first method diagonalizes the tridiagonal rotating-frame operator on $-M,\ldots,M+1$ and restores the lab phase. This preserves the reflection at resonance. The [cutoff study](moving-grid.csv) increases $M$ separately for each input. At $M=0$ the calculation gives probability one of reaching $+1$ on input one and probability one of remaining blank on input two, both erroneous. By $M=8$ the first-input probabilities agree with a large reference within $10^{-12}$.
* An independent bound follows by expanding the interaction-picture evolution in hops. Terms through order $M$ agree exactly, as a path needs at least $M+1$ hops to cross a cut. With $a=2ngT=\pi n$, the tail of the exponential series bounds each state error relative to the common partial sum. For each outcome use the probability bound $4\sum_{j>M}a^j/j!$, capped at one and evaluated by a geometric majorant when $M+2>a$. This gives about $1.3\times10^{-20}$ for $n=1,M=32$. It controls mathematical truncation, not rounding or unbounded kinetic observables. The main scan uses $M=72$, with separate high-number checks through $M=192$ against $M=224$.
* The [second algorithm](moving-rk.csv) integrates amplitudes by fixed-step Runge–Kutta in the interaction picture of the free lab Hamiltonian, retaining the time-dependent drive explicitly. It integrates torque alongside the amplitudes. At input two, $M=8$, 128 steps miss the final probability by $3.10\times10^{-7}$ and the impulse by $4.33\times10^{-7}$. At 8,192 steps the state and impulse agree with the first algorithm to within $10^{-11}$. Norm and rotating-frame conservation are checked independently.
* The [controls](moving-controls.csv) include reversal, no drive, a static profile, detuning and area errors. Increasing speed by 10% gives only 84.06% at $+1$ with the nominal time unchanged. Holding the speed fixed and increasing amplitude by 5% gives 98.66%. At $g=1/128$ input two returns to zero with probability 0.999756. Off-grid inputs in strength and higher occupations are in the [main table](moving-data.csv). The fixed-$n$ approximation fails badly for $n=8$ at $g=1/8$. There is no uniform parity approximation on an unrestricted ladder.

## Decision

The time-dependent torque and bounded one-input work are ordinary quantum dynamics. Keeping just the two resonant states explains why the second pulse strength turns back and gives a shorter calculation than full evolution. It cannot prove exact transfer. The external drive, generation of a number-dependent potential, action scale and final projection are inputs. A more useful successor would register one positive unit on *every* occupied input in a controlled limit, with work and duration specified.
