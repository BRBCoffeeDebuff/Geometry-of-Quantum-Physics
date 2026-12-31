# What must a meter remember about a light pulse?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](one-signal.md) · [Previous guide](when-a-wave-decides.md) · [Replay Notes 47U–48F](README.md#replay)

A light pulse can reach a surface early or late. Suppose it makes the same meter needle move the same distance either way. Did anything else change? To find out, send a coherent combination of the two possibilities and try to put the source wave back together.

**A correct reading can coexist with a completely spoiled source.** The geometry tells us how to look for the missing information. It gives different answers depending on which waves escape, which ones we keep and whether a record can still interfere.

## First ask what can reach us

Imagine two ways of producing exactly the same change at the measuring surface. The intended pulse comes through the signal input. The imitation comes through an unused opening. Find the smallest imitation, measuring size by the sum of squared coherent amplitudes.

That minimum limits the best possible reading. A small imitation is hard to distinguish from the ordinary uncertainty at the opening. Making the original meter more energetic can never overcome this ambiguity. This reasoning assumes the unused input is independent vacuum.

* [A single needle](lostdial.md) loses half its power before the reading. With neighboring positions two divisions apart, the best error approaches 3.51% on a binary choice and 7.50% on an unbounded ruler.
* [A pulse with many colors](lostfield.md) can give the same size on the surface as another pulse and a different minimum imitation cost. One worked instrument with the same preparation budget gives 10.91% versus 4.59% errors. [A nearly transparent edge](edgecost.md) can drive the error arbitrarily low even when there is no perfectly transmitted normalizable wave.

In the [time geometry](what-light-records.md), accumulate the wave over time and draw that curve at the edge of a sheet. Fill the sheet with the least integrated squared slope. For a frequency-selective reader, first weight the colors of the difference pulse by the square root of transmitted power divided by lost power. The optimized reading depends on the resulting cost. This is a useful boundary construction. The filter depends on the instrument. Neither the sheet nor its minimum supplies a physical shortcut for light through spacetime.

## Why we might learn the sign and miss the time

Split a wave, delay one copy by a tick, recombine and keep only one output. At the unused opening a staircase can imitate the signal. A sign change alters the height of the whole final stair. Moving the instant of the step leaves only a short bump in the difference. The longer we observe on both sides, the more expensive the sign imitation becomes. The bump stays cheap.

At shift amplitude .5 an ideal observer can drive the [sign error](earlylate.md) toward zero. Even given the sign, an observer choosing between [neighboring arrival times](losttime.md) must still be wrong at least 18.64% of the time with equal priors. There is no advance message in the early field. Its correlations with the later field are useful.

A [single long wave](onepacket.md) can do the sign test at the least limiting preparation cost, .61685 mean excitations per possible time in that example. Requiring [all additive totals](sumwave.md) with the same spacing raises the price to .82247. The spacing was needed because we demanded exact names for every sum. A meter reporting a range can work with a continuum.

## Now ask what can escape

A source can make a given total in several ways. Measuring the total while keeping every combination of those ways intact is a much stronger task. For the delayed reader, a discarded beam contains traces of the schedule. Every independent timing difference needs protection. At small probability error $\epsilon$ and many times, the required initial excitation per time approaches $A^2/(4\epsilon)$ for a fixed finite ladder with largest shift $A$. [Pair fringes](quietsum.md) give the clue. A [test with a reference](sumchannel.md) proves the price for the entire measurement, even with repairs after loss.

Reuse a single oscillator and the answer changes. With no loss, real pushes simply add. With loss, the uncertain starting point can hide just one pattern in the escaped light. Subtract that pattern as well as possible. For a push moved between two times the remaining squared discrepancy is proportional to $x(1-x)$, where $x$ is the fraction of total leakage between those times. This is the same minimum as dividing a current along the two arcs of a ring. [The longest interval can be the easiest to erase](sumloop.md).

## Finally ask what the correction can keep

Leave one path alone, push in position on a second and push in momentum on a third. Cancel the shifts on the wave we keep. Only the escaping wave carries the mark. Any pair can be restored arbitrarily well with the right partner and readout. Restoring all three together is harder.

![A coherent memory helps restore three histories at a half turn, and a long row of wave peaks amplifies phase drift.](turnmemory.png)

Draw the two shifts as the sides of a rectangle. Measure its area in units of $2\pi\hbar$ for physical canonical coordinates. If it is half a turn, a [common classical result and phase adjustments](turnerase.md) can return at most **two thirds** of starts to the original input. [One coherent qubit](turnmemory.md) lets us approach perfect return. A 17-peak prepared wave gives **96.08%** in the calculation. At a reduced fraction of a turn, the denominator counts how many coherent message states are needed for arbitrarily good recovery.

This is a concrete question for holography. What data must cross a proposed boundary for a later operation to reconstruct a state? Here the boundary is a fully specified communication step. An unlimited classical record and a single unmeasured qubit have different powers. This model has no gravity and assumes no literal extra dimension.

## How far did the geometry get?

| Question | Ordinary quantum calculation | What became simpler | What remains an input |
|---|---|---|---|
| Which signal can we read? | Propagate amplitudes, compare output states and optimize the test | One least-cost imitation at the surface | Vacuum, loss map, calibration and admissible preparations |
| Can the schedule be hidden? | Trace out the escaping modes and optimize the recovery | Remove one common offset for the reused oscillator | Which modes leak and which operators can control the source |
| Can every path be restored at once? | Combine two noncommuting translations with the retained memory | One area and its denominator at rational phases | Quantum commutator, exactly controlled shifts, coherent access and a limiting resource budget |
| Why one detector, one definite amount? | Specify the source, interaction, spectra and a measurement rule | No derivation from these minima | A physical energy exchange, the origin of the action scale and an individual record |

The strongest small experiment in this series is the [same 72-start comparison](turnmemory-check.md) with one known half-turn area, independently calibrated source and a declared boundary on coherent communication. The proposed threshold is 58 returns. A violation would first challenge the model of access and control. These are mathematical results and simulations inside conventional quantum mechanics. No measurements, evidence of a new spacetime geometry or priority claim.

**The next change is physical.** In these calculations a prescribed drive can supply the kick without taking the corresponding energy from the source. Replace the drive by a finite optical store and track both sides of an exchange. Require an explicit comparison with passive two-mode quantum optics. Count any assumed excitation ladder as a premise.
