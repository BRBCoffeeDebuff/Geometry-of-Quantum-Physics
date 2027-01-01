# 77U · Can a burst hide in a flat average?

[Index](README.md) · [Prior work and test design](eightparts-protocol.md) · [Program](eightparts.py) · [Data](eightparts-data.csv) · [Fields](eightparts-mesh.csv) · [Bursts](eightparts-bursts.csv) · [Sampling](eightparts-samples.csv) · [Trials](eightparts-trials.csv) · [Replay](README.md#replay)

**An average pulse can hide every payment.** Draw two times independently and uniformly in eight microseconds. Divide the gate into 80 tenths of a microsecond. Supply one unit uniformly throughout the tenth containing each chosen time. If both fall in one bin, supply two there. A meter can pay as the action arrives, within 100 ns of each mark. The total is exactly two every time. Every bin has the same mean, .025 unit. Even the complete time distribution agrees with two photons in a flat mode. This example allows the wave and meter to share a seed.

A way to catch this trick is to choose randomly between reading the clock and checking the **wave**. Delay eight successive pieces so they overlap. Combine them like eight voices singing a common note. Eight identical pieces add up in one output and cancel in the other seven. A burst confined to one piece puts most of its action in the other outputs. A different burst on each launch cannot hide in a time average if we measure those outputs together on the selected launches.

![Bound on action available between clocks and the predicted success rate for two random alternatives](eightparts.png)

The proposed comparison gives **at most 51.5%** successes for the specified continuous supply and **at least 53.51%** for the specified two-photon input and instrument. Both include conservative error allowances. These are calculations. The most demanding requirement is a trustworthy readout of small amounts of action in all seven residual outputs.

## One bit from a randomly chosen test

Use the same fixed carrier and proposed action unit $J_*$ as in [77S](paymentwindow.md), with energy $\omega J_*$ per unit. The ideal quantum reference sets $J_*=\hbar$. Each scheduled launch supplies a stored eight-microsecond record. After preparation flip an independent fair coin and route the entire input, with calibrated equal transport to the chosen apparatus. Work in microseconds in the following rules.

| Branch | Score one if | Otherwise |
|---|---|---|
| Timing | Exactly two marks in the full record, both in $[.12,7.88]$, gap at most .76 | Zero |
| Interference | Both calibrated action readings are valid, sum output at most 2.15, other seven together at most .06 | Zero |

There is no selection on both outcomes. A valid zero calorimetric reading counts as a reading. Missing or saturated readouts do not pass. Gate assignment, trigger and guards must be independent of the result. A controller told the branch before it prepares the field could win both tests by sending a burst on one and nothing on the other.

## Why the two successes exclude one another for a common input

The timing model requires at least one unit for each mark, paid within .12 of its recorded time, from a store of capacity 1.25 and the incoming wave alone. It may discard arbitrary surplus, start full, pay at any speed, know both future marks and have unrestricted internal memory. A timing success requires at least .75 unit to arrive in the interval from .12 before the first mark to .12 after the second. That interval lies in the record and has length at most one. This is just the necessary part of [77T](spillpair.md).

Write the arbitrary incoming envelope as eight parts $f_j(u)=f(j+u)$ for $0\le u<1$ and $j=0,\ldots,7$. Internal channel indices are allowed if included in the measurement. Squared norm integrated over time gives action in the calibrated units. The normalized Hadamard transform acts on the eight slots at every $u$. Its first row $e$ has entries $1/\sqrt8$. Let $b(u)=e^\dagger f(u)$ in slot notation and $h=f-eb$, orthogonal to $e$ at every $u$. By unitarity the ideal sum and remaining outputs carry
$$
 B=\int\|b\|^2 du,\qquad D=\int\|h\|^2 du.
$$
No assumption fixes the shape of $b$ within its slot.

For any interval $I$ of length at most one, at almost every $u$ at most **one** of $j+u$ can belong to $I$. This also holds when the interval crosses a slot boundary. The coordinate vector for the selected slot has projection lengths $1/\sqrt8$ along $e$ and $\sqrt{7/8}$ perpendicular to it. Cauchy–Schwarz at each $u$ followed by the triangle inequality in the time norm gives
$$
 \boxed{\displaystyle \int_I \|f(t)\|^2\,dt\ \le\ \big(\sqrt{B/8}+\sqrt{7D/8}\big)^2.}
$$
The interval may have been chosen in response to the entire input. For any positive interval length up to one the bound is sharp. Use a common envelope supported on the represented values of $u$ and align the residual with the selected coordinate projected perpendicular to $e$, in phase with the sum component. Scale these two orthogonal parts to actions $B,D$. No band limit is imposed.

Require a good interference pass to imply $B\le2.30$ and $D\le.11$ for the field that would feed the timing branch. This permits one-sided underestimates of .15 and .05 respectively at the cutoffs. Then every such interval carries at most **.71644731**, less than .75. Equality in the length limit is safe. For each prepared field, regardless of the two devices' internal seeds, at most one branch can succeed on its good outcomes. Independence of the coin gives at most $1/2$. Allow probability .015 of a harmful fault conditional on each branch and each past history, giving .515. This argument needs no average brightness, spectral envelope or independent detector seed. It needs the same incident field before routing.

## Two ways this reasoning breaks

1. **An extra sliver of time.** For any small $\delta>0$, concentrate the common envelope at offsets spanning $\delta$ and align the residual with the projection of the equal combination of two adjacent slot coordinates. Two equal bursts one unit apart fit into $1+\delta$. With $B=2,D=.05$ the interval then contains $(\sqrt{2B/8}+\sqrt{6D/8})^2=.81136\ldots$ units, split equally. A full initial store can pay one at each burst and the ideal interference check passes. The marks can be placed .12 inward from the outer edges for $\delta<.12$, requiring gap $.76+\delta$. A wider timing region cannot use the one-slot proof without another assumption. Even tiny alignment errors require margins.
2. **A powered timing receiver.** An identical repeated classical waveform with $B=2,D=0$ passes the check. Electronics with a separate supply can generate two independent uniform times and the same losses. This reproduces the comparison. A difference would concern where the paid action comes from. No claim of a conflict with all classical receivers follows.

## Conventional comparator and decision

A two-photon number state in the normalized flat eight-microsecond mode transforms into two photons in the sum mode. With perfect readout the interference check passes with certainty. Direct detection gives two independent intensity draws before sorting, by the [two-photon expansion](../WaveHistory/wheel-proof.md). For a protected timing success take both true times in $[.13,7.87]$, true gap above the .04 recovery time and at most .74. This survives arbitrary errors of .01 per time. Subtract two triangles in the square of uniform times. The protected fraction is
$$
 \frac{(7.74-.04)^2-(7.74-.74)^2}{8^2}=.16078125 .
$$
With independent efficiency at least .79 on each resolved event and .015 arbitrary damaging faults per branch, the conditional lower probability is
$$
 \tfrac12(1+.79^2\times .16078125)-.015=.5351717890625.
$$
The ideal timing fraction without these imperfections is .175275. A double failure of quantum preparation or calibration must be counted in the appropriate failure budget, not removed from the denominator.

**Reject the specified continuous payment model at 10,519 or more successes in 20,000 launches.** [Binomial tails](eightparts-trials.csv) give .000994 or less sampling risk plus .001 joint calibration risk, and at least .9956 conditional power under the stated alternative. The [conditional comparison](blankchoice.md) allows earlier memory. If also testing 77S and 77T, the three planned error budgets sum to at most .006. No scan over widths enters the decision.

Independently check the supply path, action scale, maximum store, response relative to each mark, preparatory switch isolation, clock drift, losses, recovery, dark triggers, multiple excitations and missing records. For the sorter, inject known amplitudes, delayed and phase-shifted pulses, out-of-band and orthogonal channel probes, especially displaced pairs near one slot apart. Test absolute calorimeter thresholds, both signs of the errors, correlated thermal noise, saturation and guard intervals. Under the continuous model, a pass with excessive actual $B$ or $D$ counts as harmful. Under the quantum comparison a false check failure counts as harmful. A photon counter that can miss an arbitrarily shaped classical burst does not automatically satisfy the first requirement. [Existing demonstrations](eightparts-protocol.md) do not certify these inequalities across the unrestricted input space. An independent characterization of the transfer operators, or a restriction on input modes, is needed. The timing record on its own cannot establish unit payment.

## Reproduction and judgment

Run **python3 LocalExchange/eightparts.py** in the [replay environment](README.md#replay), seed 77021. A staged optical transform agrees with direct matrix multiplication. [400 random complex fields](eightparts-mesh.csv), all grid-aligned windows of one slot and analytic extremizers were checked at 16 through 1,024 samples per slot. A one-sample extension already breaks the bound. [All 6,400 hidden bin pairs](eightparts-bursts.csv) have the correct total and together the exact flat mean. Each has residual action at least 1.5. Numerical integration of time slices agreed within $10^{-9}$ at 46 widths. [524,288 independent synthetic launches](eightparts-samples.csv) gave .16009 protected before loss versus .16078 predicted, standard error about .00051. The example with uniform jitter and without extra faults scored .55074. Separate batches check decision probabilities.

The choice replaces a specified waveform on every launch with two calorimeter checks on a random subset. It leaves the action unit unexplained. The geometry is a projection onto the common direction of eight samples, with seven residual directions and unrestricted coordinates within each sample. Conventional interference uses precisely the same projection. Can we certify the needed concentration bound directly for a perturbed or lossy sorter, without inferring the two ideal actions?
