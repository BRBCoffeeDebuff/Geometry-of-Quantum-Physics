# 27P · How a ruler can force the Born rule, and when it cannot

[Research record](README.md) · [Priority and protocol](narrow-protocol.md) · [Proof](narrow-proof.md) · [Numerical checks and instruments](narrow-test.md)

**A meter cannot make two preparations easier to tell apart than their separation in state space permits.** Suppose we take that sentence as a physical principle. Can it explain the squared wave rule?

For this question take the meter to read a continuous coordinate, such as a component of the electric field. Start with the usual geometry of wavefunctions. Set aside the rule connecting an arbitrary wavefunction to a reading. Calibrate the meter on smooth bell-shaped pulses at every position. The width means the spread of this component, independent of how long the light is in flight.

**If those calibration pulses can be arbitrarily narrow, the distance principle and their specified responses force the Born rule for this coordinate. If the widths have any positive lower limit, they do not.** This is an exact mathematical statement under idealized assumptions.

![The two rules agree on every ordinary displaced pulse, disagree on the first excitation and separate on squeezed inputs](narrow.png)

## The short argument

Give each possible reading an arrow component equal to the square root of its probability. This makes the entire list an arrow of length one. For a continuous reading the components become a function. Two arrows pointing close together mean similar statistics.

A very narrow calibrated pulse tests a very small patch of a wave. The distance principle says that the square root of the reading density in that patch cannot fall below the magnitude of the wave there, in the limit of shrinking patches. The two squared quantities each have total one. There is nowhere to make up for any excess. They must agree everywhere except on sets of zero length.

A proof for meters with exact, definite outcomes on specified inputs is [prior work by Aaron Lax](narrow-protocol.md#question-and-existing-results). Exact position states would need infinitely narrow pulses. Our argument uses normalized pulses at progressively finer scales. It does not require the meter to be a linear function of the state probabilities.

## The trap with ordinary pulses

At a fixed minimum width, smooth calibration shapes can hide a sharp dip. There is a precise version of mirroring an arrow across the collection of permitted shapes. The operation leaves every calibration shape untouched and can only bring other arrows closer. The [proof](narrow-proof.md#an-alternative-for-every-positive-width-floor) constructs a single rule for all inputs. It even respects a shift of the whole experiment.

One excitation has a deep dip at zero. In the band from −0.5 to 0.5 vacuum RMS units the usual rule gives **3.09%** of readings. The alternative gives **32.56%**. Both agree on every ordinary coherent pulse. A pulse squeezed to half the usual width would distinguish these two rules immediately in ideal conditions. Such a pulse still leaves other possible rules.

## Why we reject the alternative

Imagine preparing the same statistical mixture in two different ways. In the example, one uses two ordinary pulses. The other uses the sum and difference of their state vectors. The alternative changes the fraction inside the band by **2.03 percentage points**. If a distant laboratory could choose between those preparations by measuring its half of a pair in the usual way, that difference would show up locally even with every remote result hidden. We reject the alternative under those steering and no-signalling requirements. We keep it as a proof that distance plus ordinary calibration is insufficient.

The result explains one probability law from a metric and a strong calibration premise. It still assumes the input wave geometry, the appropriate notion of distinguishability and the response to a whole family of pulses. It says nothing about a new time direction or why one particular pulse gives one particular reading.
