# Can a passing wave leave a lasting record?

[One pulse](../ONE_PULSE.md) · [The preceding energy question](what-leaves-the-source.md) · [Proofs and replay](README.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine a signal moving along a line of identical sites. A small switch is attached to one link. Crossing that link raises the switch. Crossing back lowers it. The switch can still say “passed” when the wave has gone so far away that there is almost nothing left to see near it.

This gives us a simpler model for **retaining a correlation**. It also lets us ask what a fixed detector payment costs, when a mark can disappear and what we have assumed about outcomes.

![The wave leaves a memory set on a long line while reflections can undo it on a short one](marker.png)

## First try predicting the result

Move the switch six links down the line. Launch at the left endpoint. In the example with equal switch energies, the probability of finding the wave on the two sites beside the switch after 20 time units is about **0.16%**. What is the probability of reading a one?

It is **99.84%** to two decimal places. It counts the wave anywhere beyond the link. The two probabilities happen to add to nearly one in this example. They refer to overlapping events and are not complements. The [calculation and reflecting control](marker.md) explain why. Setting the switch also requires the right interaction. Disconnect it and the wave travels just as well while the switch never moves.

If raising the switch costs energy, the line behind it acts like a shallow well. A standing wave can stay there. The farther away the switch, the wider the well and the smaller the lift needed to trap some of the signal. In units of the hopping energy, the [largest lift allowing eventual reliable reading](step.md) falls from 1 at the first link to 0.05812 at the sixth.

## Three exits and one payment

Now put an identical switch on the first link of each of three passages from a junction. Specify how two input wave components couple to the three exits. If the three receiving lines look the same from the junction, the whole calculation separates into two parts.

1. Project the input onto the three analyzer directions. The squared projection lengths with their calibrated weights give the relative amounts.
2. Solve the single line once. Its departure probability multiplies every output. The rest gives the probability of no mark.

For an input aligned to one of three equally spaced directions, [the calculation](junction.md) gives $2/3,1/6,1/6$ conditional on a mark. A nearest-endpoint rule would give the aligned outcome every time. The model handles two orthogonal directions and one half of a prepared singlet with the same propagation calculation. It keeps the probabilities of misses and of two marks in the accounting. Jointly reading two raised bits has zero probability here because the device starts with one excitation and every path back to the junction must clear its last bit.

![A common no-mark probability multiplies all the prescribed trine outcome weights](junction.png)

This supplies a continuous-time **implementation** of the usual quantum measurement. The hardware includes the allowed bit energies and the directions that define the measurement. The mathematics uses the quantum rule for turning a squared amplitude into the frequency of individual readings. A classical wave array can reproduce the intensity curves while carrying power on several arms at once. We have yet to derive one actual event or a universal unit of action from wave geometry.

## The most informative failed prediction

We expected the first exit to be dark when the input was perpendicular to its direction. We kept the direction fixed and changed just the cost on the second exit. The first exit then carried **9.19%** at the chosen time. A wave can return through the junction and leave it in a different direction.

This failure gives a [test using just one monitored exit](listen.md). Choose the reading time at random with an exponential distribution. The ideal average at the first, nominally dark exit compares the energy spectra of the second and third exits at their contacts. When only the first exit changes, the other two still cancel. When those two differ, the ideal average is strictly positive. A poorly tuned first exit can reduce the effect almost to zero. A [four-direction counterexample](unlit.md) shows why the geometry of the trine matters.

For the simplest proposed apparatus check, start with a wave array and the two calibrated cost settings. Measure the entire first-arm fraction at time 20. The predictions are zero and 0.09186. With binary readout on engineered single excitations, 5,000 independent launches per setting allow a 0.04 rejection threshold under the [calibration assumptions](unlit-protocol.md). For continuous wave intensities estimate the actual measurement uncertainty independently. These are predictions for future tests. No laboratory data were taken.

## Why more copies still leave a problem

* [Two switches can work alone and fail together.](stairs.md) The wave has to supply both lifts. For consecutive identical switches the affordable lift per copy falls roughly as the inverse cube of the number of copies in this model.
* [Infinitely many progressively weaker switches](prefix.md) can use finite total energy. Every fixed group can eventually agree while the probability of finishing the whole infinite array at any finite time remains zero. Preparing, protecting and reading arbitrarily small gaps are additional requirements.
* [A missing record can hide interference.](veil.md) If the local lab keeps the wave but loses a reliable copy of which alternative was present, even the best local experiment can become unable to tell a superposition from a mixture. A complete reversal before readout still distinguishes them. Limited access explains why the difference becomes difficult to see. The model supplies no physical selection of a single branch.

There are constraints even before attaching switches. A single occupied source direction with [all receiving energies at or above its mean](trapped.md) retains at least 25% return on average when delays are absolute differences of two independent uniform times. And when the source does empty permanently, the [total departing spectrum](release.md) remembers the full initial spectrum. A bit can take a fixed amount while the remaining wave carries the spread.

## Is the geometric explanation getting simpler?

| Question | Shortest account that survived | Inputs still needed |
|---|---|---|
| Which relative frequencies? | Ordinary projection geometry | Input state, calibrated output maps and the probability rule |
| Why the same time dependence? | One common line for all outputs | Matched contact spectra, coupling strength and reading time |
| Why is an earlier passage still readable? | The switch records which side contains the wave | A ready two-state memory, reversible gate and negligible return |
| Why that amount? | The chosen bit gap fixes the amount per mark | The gap and the source of its energy |
| Why just this outcome? | Open | A testable selection law or an account of how individual records arise |

The previous swept router used hidden shares, a sweep and a reset. The static junction dispenses with all three for its one-time quantum readout. For ideal statistics alone, conventional quantum mechanics still uses fewer assumptions. The geometric gain is an explicit link between the distance to the switch, the standing waves that can fit before it, and the loss of reliability. There is no measured departure from quantum mechanics.

**Time, distance and holography.** The [time-history geometry](../OpticalStates/distance-and-delay.md) describes distinguishability of wave histories. Distance in this example counts physical links in a model. Neither calculation establishes a shorter path for light in spacetime. A boundary description can encode everything the junction can see about each arm in a single energy response function. This is a limited, checkable example of reconstructing a response from boundary data. A holographic theory would need to say which other observables the boundary encodes. A constant increase of a bit gap and an equal decrease of the energy of the corresponding outgoing line leave the reachable propagation unchanged. The energy split is missing from these boundary data.

**Next question.** What additional intervention would reveal that split? Start with a matched pair of such devices and test a controlled change to a meter while leaving its receiving line untouched. Require an independently calibrated operation. A change that depends only on which side holds the wave may still miss the distinction.
