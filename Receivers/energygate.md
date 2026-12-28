# 32S · The timing price of one electron

Give two sources the same charge, the same time reference and the same mean energy. Both have two energy steps to spend above the charged ground state. Open a gate for one thirty-second of a period. A launch scores only when there is exactly one density quantum and its time lies in the gate.

* Add one electron without disturbing any initially filled level. **At most 9.375%** of launches can score, no matter how the electron is shaped.
* Prepare a single density wave quantum directly, allowing an initially filled level to become vacant. A specific wave scores **19.52%** of launches.

Both predictions use ordinary quantum mechanics. The second preparation needs control over correlated electronic moves. It spends the same mean energy in the ideal system. The work required to build or operate either source is outside this comparison.

![The timing advantage of different preparations at equal mean energy](energygate.png)

## The short explanation

At harmonic $m$ the single-wave amplitude from the restricted electron is reduced by $\sqrt m$. Meanwhile the energy price grows with $m$. The two effects together give a particularly simple bound. If the electron amplitudes are $\psi_m$, the largest possible wave height squared at any instant obeys

$$
\left|\sum_{m\ge1}\frac{\psi_m e^{-im\theta}}{\sqrt m}\right|^2
\le\underbrace{\sum_{m\ge1}(m+1)|\psi_m|^2}_{\le 2+1}
\underbrace{\sum_{m\ge1}\frac1{m(m+1)}}_{=1}.
$$

The last sum telescopes. No gate can collect more than three times its share of the period. The [full bound](energygate-proof.md) sharpens three to 2.98735 and includes mixed states and other covariant clocks. At a budget of one step the sharp peak is 1.64493. Forbidding the silent level would force the electron onto the first step and give a peak of only one. A small chance of silence permits a better time mark even when every launch counts.

Direct preparation removes the division by $\sqrt m$. Put most of the amplitude in the fundamental and add weak harmonics whose crests coincide in the gate. A very narrow mark can then exceed any fixed multiple of the gate fraction at constant mean energy. The actual success probability still shrinks to zero. The price is large energy fluctuations. As the gate shrinks the example needs access to higher and higher levels. A fixed bandwidth eventually stops this improvement.

## A finite test

Use the [clock and number protocol](arc.md) and independently characterize the charged source. A calibration of the **mean** must include rare high-energy launches and missed trials. A finite observed bandwidth cannot certify a bound on the unmeasured tail without further input. Resolve total number, preserve phase within the one sector, and report all outcomes. Check phase offsets, dark and missed events, detector dead time and multi-quantum misclassification. Allow .01 total upward probability error including uncertainty in energy and input purity. With 4,096 independent launches reject the restricted calibrated model above .13 in-gate singles. The one-sided false rejection bound is .00354. Equality or a lower value does not identify the source.

For a sensitivity check put amplitudes proportional to $1/k$ on harmonics $1+k$ for $k=1,\ldots,16$. Spend one mean step above the fundamental in this tail and fill out the norm at the fundamental. A .9 successful readout gives a rate of .17568 and a miss bound below .000030 including .01 adverse error. The [simulated test](energygate-test.csv) gave 717 successes. This is a changed preparation. An ordinary wave can mimic the timing shape, while a count prediction requires a detector law.

## Which explanation won?

For this experiment the two-line inequality above is simpler than the disk eigenvalue analysis. The disk remains useful for understanding the narrowing gate and proving the sharper direct-wave expansion. Both descriptions take the energy ladder, quantum projection and clock law as inputs. No parameter was fit. The calculation tells us where a timing advantage can come from, without deriving the quantum unit.

[Prior results and test](energygate-protocol.md) · [Proof](energygate-proof.md) · [Exploratory addendum](energygate-extension-protocol.md) · [Code](energygate.py) · [Replay](README.md#replay)

The [48-level constrained search](energygate-search.csv) agrees with the corresponding finite problem to within $10^{-7}$. The holdout at 25 steps exposes a bandwidth ceiling. [Time quadrature and depth](energygate-step.csv) separate finite widths from truncation. [Budget curve](energygate-data.csv), [direct control](energygate-direct.csv) and [refined asymptotics](energygate-extension.csv) are mathematical or simulated. The next concern is whether even very few vacancies could account for a timing excess.
