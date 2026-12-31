# What can one delay tell us about a quantum of light?

[Research plan](../RESEARCH_PLAN.md) · [One pulse from source to detector](../ONE_PULSE.md) · [Previous guide](what-sliding-loses.md) · [Proofs and replay](README.md#research-record)

Imagine a pulse of light containing two colors. Send it into a fork. Give one path a little extra length, then bring the waves back together at two exits. Which color goes where depends on the extra time. One color might line up almost perfectly at the first exit while the other mostly cancels there.

Now suppose both exits have meters that read some unknown quantity. The two readings always add up to the input reading. The meter is stable on weak waves, and it assigns the same value to the same free pulse even if we change our time origin or move along the beam.

**Those requirements fix what the meter measures, up to a choice of scale.** For each color, divide the energy by the angular frequency. Add the results. This is wave action. We have a way of arriving at the square of a wave amplitude in this formula without putting in the square as the rule for the meter.

There is a crucial question left. If a pulse has twice as much action, must it produce twice as many elementary events on average? And does each event remove exactly one fixed amount? Neither statement is part of the result.

## A sorting trick you can picture

Suppose the redder color sends three quarters of its energy to the first exit, and the bluer color sends one quarter there. Repeat the fork at both exits. After many stages, inspect the paths that took the first exit most often. They contain almost all the redder light and almost none of the bluer light. Nobody needs to decide which path an individual photon took.

![A delay gradually separates the output patterns of two colors. For a particular pair the sorting fails completely until we change the delay](onepath.png)

This lets us add the readings for different colors separately. The proof has to control errors across many faint outputs. It also has to handle colors that look exactly alike at a particular delay. Changing the scale of the input wave has the same effect on their relative phase as changing the delay. That is where the observer symmetry enters.

For one narrow color band, varying the relative phase lets us divide the amplitude between the exits in every proportion allowed by ordinary interference. Conservation then forces the reading to grow as the square of amplitude. Rescaling frequencies makes equal **ratios** of frequencies cover equal intervals of the meter's scale. Those two steps give the division by angular frequency. [Proof, assumptions and controls](onepath.md).

**The obvious objection is energy.** It also adds up at the two exits. But a moving observer assigns the same free plane pulse a different total energy. A shift that doubles every frequency doubles this energy. It leaves the total action unchanged. This is a specific symmetry of a proposed ruler for the free wave. A detector with a velocity of its own can [respect relativity and still favor certain colors](scaled.md).

## How precise is “always”?

A rival meter can count a little extra whenever two extremely close colors are present together. We made one that respects the observer symmetry and can pass the fixed-delay conservation test to arbitrarily high precision per unit incident energy. Yet when the right two bands are combined, it reads **40% higher** than the sum of the separate readings.

The ordinary delay hardly separates those two bands. A much longer delay or a [direct comparison of the two colors separately and together](limitsplit.md) exposes the difference. Even that test needs enough time to make such narrow bands. Keep the exact theorem and the limits of the experiment together.

## What about the chance of seeing red?

Suppose the lower band contains 70% of the action. In the standard one-excitation description with those spectral weights, a complete frequency measurement gives 70% lower readings. Can consistency of independent measurements force that answer?

Give two labs different pulses. Have each report a frequency and add the reports. Engineer a spectral pattern on one input, then move the pattern to the other input. Require the histogram of sums to stay the same. Under [precise stability and support conditions](shuttle.md), agreement for every such pattern leaves just one parameter. A common exponential preference can bias both meters. For our example it changes 70% to **82.35%** and still passes every sum comparison. This uses a [known mathematical theorem](balancebias-protocol.md) and its [extension to continuous bands](balancebias.md).

One calibrated equality can settle that parameter. Compare a balanced two-color pulse with a fair lottery of the individual colors. The lottery gives 50% lower readings. If the two preparations must agree in this measurement, the exponential preference vanishes. That equivalence needs a reason. Even requiring that a distant laboratory cannot change our local results by choosing a setting still leaves [a calibration loophole](erasetag.md).

## Is the geometry telling light where to travel?

Draw the **running integral** of the signed wave on the edge of a sheet. Let the rest of the sheet minimize its total squared slope. [That minimum equals the action](../ActionScale/boundary-proof.md). The edge determines the entire surface. This is the useful connection to holography here. There is no evidence in this calculation for a new spacetime dimension.

Deeper in, fine ripples fade faster. Reading the wave along a line inside the sheet and normalizing what remains gives exactly the exponential preference for lower frequencies. The sheet has just helped us picture the bias that the two laboratories could miss.

What would happen if we built a device to produce this deeper waveform in real time?

![The ideal wave transformation responds before an impulse arrives. A delay reduces the inaccessible part](waitslice.png)

* A filter can reproduce the **intensities** across any finite band. In one [worked example](depthfilter.md), the lower color appears in two thirds of successful readings. Almost 64% of the launches have gone missing. The phase changes too.
* For the **complete waveform**, the ideal construction needs future values. Even waiting a finite time cannot make the transformation exact for arbitrary inputs. To keep absolute amplitude error below 1% across the entire frequency axis requires waiting longer than 9.47 times the depth. A [simple causal construction](waitslice.md) succeeds by 31.83 times the depth. In these units both depth and delay are times.
* The best small test here compares an output with a reversed reference pulse. With delay equal to depth, a broad-band apparatus can distinguish a predicted overlap of 0.07229 from an upper bound of 0.00152. On our much narrower test band the bound gives no verdict.

## Where does that leave the project?

| Question | Short conventional account | What the geometry adds |
|---|---|---|
| How does the fork divide light? | Add and subtract the two delayed wave amplitudes and square. | The same operation, with three assumptions about an unknown total, selects one invariant ruler up to scale. |
| What does an ideal frequency meter report? | Integrate the squared normalized one-excitation amplitude over each frequency bin. | The sum comparison narrows alternatives to one parameter. Setting it to zero still requires an extra comparison or symmetry. |
| How much does the receiver retain? | Specify the source, allowed detector energies and coupling, then compute transition probabilities. | Action is continuous here. Even its unit remains a calibration. No individual payment follows. |

The geometric argument uses the same signed wave history and the same optical controls. It unifies two calculations and is longer than conventional optics for predicting the measured outputs. All results here are proofs, numerical checks or proposed experiments. None establishes a difference from quantum mechanics.

**Next test.** Keep every integer count in both arms of the fork. Ask whether the entire distribution can be consistent with the same geometry when signals arrive in groups. A successful explanation of one elementary event has to distinguish that possibility from a genuinely indivisible transfer.
