# 32R · How much of one quantum fits in a time window?

Put a mark on a clock and open a gate for one sixteenth of a turn. Supply [one extra electron with no vacancies](orbital.md). Count a success only when exactly one quantum of the resulting density wave is present and the clock places it in the gate. Include every launch, even those that give nothing or several quanta.

* Putting the electron one step above the new ground state guarantees one quantum. Its time is uniform, so **6.25%** of launches succeed.
* Spread the electron over levels with carefully chosen phases. That can favor the gate. Now some launches produce several quanta. Optimizing the joint chance gives **about 17.74%**, with a separate rigorous ceiling of **19.4%**.
* Supply a single wave quantum directly in a superposition of sixteen equal harmonics. The chance rises to **77.43%**. Changing the source matters. This last packet cannot be prepared on every launch by the specified electron alone.

![Probability of a single quantum within a time gate and a check of the short-gate law](arc.png)

## Why timing has a price

Draw a clock face with a different wave going around it once, twice, three times and so on. Aligning the crests makes a sharper time mark. But at the fourth harmonic only one in four of the electronic moves that constitute that single wave avoids making an extra vacancy. The allowed electron therefore contributes only half as much amplitude there as it would at the first harmonic.

There is a useful boundary picture. Continue each wave smoothly inward, damping a harmonic of order $m$ by the radius raised to $m$. The electron's normalization now limits the cost of stretching the disk. The best short mark is the largest signal a small arc can hold for that cost. This gives a logarithmic formula. As a gate shrinks, the best **fraction of all launches** goes to zero roughly as the gate fraction times its natural log reciprocal. This statement allows the source energy to change with the gate.

The conventional calculation is a weighted matrix of overlaps in the gate. It is shorter for predicting one apparatus. The disk gives the short-gate law without diagonalizing an ever larger matrix. Both use the same orbital coordinates, the same charge preparation, a one-quantum projection and a time measurement. No shorter transit time, new dimension of physical space or path chosen by the electron is implied.

## What a clock can and cannot change

The [proof](arc-proof.md) allows a clock that shifts its reports when the input is shifted in time. It can lose events and still obey the ceiling. A clock that always stamps the middle of the gate could trivially beat it. So could a detector that reports several quanta as one. Test these failure modes independently. For a finite set of harmonics an ideal canonical time measurement can be implemented in a simulator by choosing a random offset within one grid spacing, rotating the phases accordingly, measuring in the discrete Fourier basis and recording the grid time with its offset. Integrating over the offset gives the continuous time rule. This is a relational time measurement on the state, with an external reference. A raw arrival sensor requires its own calibration.

## An experiment that could reject this source model

Prepare independent copies, with a new phase reference check on each block. Swap the density modes into matched radiation modes or measure the equivalent occupation and time observables in a simulator. First resolve the **total** number while preserving coherence within the one sector. Use a Fourier analyzer there. Record missed, zero, multiple, single outside and single inside separately. Independently verify the input sea and absence of holes, scan the timing origin, calibrate losses and leakage of multiple quanta into the single category, and check resolution, dark reports and recovery. Outside-band losses can counterfeit singles. Without a bound on that contamination there is no exclusion.

For one fixed gate of width 1/16, the [frozen rule](arc-protocol.md) rejects the joint model above 25.4% of 2,048 launches with total upward bias bounded by .02. The Hoeffding false alarm bound is .00143. Even a direct sixteen-harmonic single with .8 successful reporting and .02 adverse bias would cross that threshold with miss risk below $10^{-210}$ under independence. The [synthetic control](arc-test.csv) gave 1,302 successes. This checks sensitivity to changing the preparation. Standard quantum mechanics with the **same** electron restriction predicts the same ceiling. An ordinary wave can focus in time. Calling a launch a single requires additional detection physics.

## Independent checks

[Code](arc.py) uses a frequency matrix and a time integral. The [frequency cutoff](arc-spectrum.csv) controls the omitted operator norm by $1/(N+1)$, separate from floating point eigenvalue error. In the [time calculation](arc-time.csv) the singular log is integrated over each pair of cells by the second difference of $x^2(3/4-\log|x|/2)$. The imaginary jump has an exact cell average. Only a smooth correction needs Gaussian quadrature. Time cells increased from 16 to 1,024 independently of 32 to 8,192 harmonics. At 1/16 the finest values differ by $3.5\times10^{-8}$, on the held-out .037 gate by $1.2\times10^{-8}$ or less. The analytical ceiling is independent of these approximate solves.

The right panel magnifies a small [asymptotic term](arc-asymptotic.csv). $L=\log(1/(2\pi a))$ for gate fraction $a$. Dropping the imaginary part changes the limiting coefficient from .85749 to .03502. Some widths here are mathematical stress tests far beyond physical reach. [Alternative clocks](arc-readout.csv) tested as random Gram matrices did not improve the optimum. [Plot data](arc-data.csv) · [Reproduction](README.md#replay).

**Decision.** The timing limit is meaningful for the stipulated source and clock. The bound depends on a preparation restriction. The next question is how much of the logarithmic advantage can survive a fixed budget of source energy.
