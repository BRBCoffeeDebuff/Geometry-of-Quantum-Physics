# What can two meters tell us?

[End-to-end plan](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us) · [One pulse](../ONE_PULSE.md) · [Research record and replay](README.md#research-record) · [Previous guide](borrowing-energy.md)

Two meters give the same three readings equally often. Should they give the same answer if you apply them one after the other?

The histograms alone leave the question open. A different experiment can fix the answer. Imagine putting a label on the wave before the first irreversible record. Send the wave along two paths. On each path use a different labelling operation. Recombine and look at the exit that would be dark if both paths did exactly the same thing.

![The predicted transition probabilities for a three-label reflection, and a phase error that spoofs the first reading](reflectedbins.png)

**The strongest geometric result in this group** is a conditional prediction for two measurements in sequence. With three labels and [positive square-root operations](reflectedbins.md), the largest possible fraction in that exit is two thirds. Reaching the maximum forces three equally probable first readings. Each repeats only one time in nine. The other two readings each occur four times in nine. This result needs no supplied histogram or input dimension.

The reason is a reflection. Take three perpendicular unit directions and keep their average fixed. Reverse everything perpendicular to that average. Each new direction has a component of $-1/3$ along the original and $2/3$ along each other direction. Squaring gives the table. The inverse argument in [76K](reflectedbins.md) shows why this shape is forced on the part of the system reached by the wave.

**The most informative failure** is even simpler. Use the same sharp meter on both paths. Introduce an extra relative phase with cosine $-1/3$. The minus exit still gets two thirds. The sequential readings now repeat every time. The two arrangements together test a claim about the apparatus that neither experiment could settle alone. In the [simulated comparison](reflectedbins-trials.csv) all 20,000 such imitations failed the two-stage test. A [separate calculation](samebins.md) gives the whole range of possible interference when just the two histograms and reference tags are known.

## What happened to the energy question?

An energy measurement of a conserved quantity and a clock reading that commute could never reach this three-label maximum. The reflection is a result about incompatible tests. Use a different comparison for the proposed common relation between energy and angular frequency.

* **One cumulative meter.** [A single train](launchlog.md) can contradict every conversion factor if the meter has limited storage. A delay of one pulse can hide indefinitely. The basic interval idea already appears in [64N](twobatches.md).
* **Two separate meters.** [After the source has committed the train](latefork.md), randomly send each entire pulse left or right. Compare the fraction of total energy delivered left with its share of total angular frequency. In simulations with 128 pulses this caught 75.34% of one-pulse delays before the switch and none of the separate local delays after it. A source informed of the routes defeated the test.
* **A passive splitter.** [A known frequency sum](missinghalf.md) lets the second arm report the frequency missing from the first. Two contributions with opposite errors can pass together and fail separately. The calculation assumes additive excitations and a vacuum input at a calibrated mixer. A continuously divided wave and a pair forced to travel together both defeat this check.

## What to try first

For an energy test with controlled classical pulses, use the whole-pulse switch and two independently calibrated totals. Include losses, switching work, all missed pulses and the full energy range that can hide in each receiver. A small difference is compatible with a freely drifting common action per train. This experiment cannot establish quantization.

For the geometric prediction use three controlled modes, shared label states, an independent phase reference and fresh trials for the sequence. Calibrate the operations on superpositions. Start with the phase imitation as a positive control. The [protocol](reflectedbins-protocol.md) and [rejection calculation](reflectedbins.md#checks-and-a-disproof-design) specify the required precision. No physical observations have been collected.

The geometry helped us turn one extremum into a new prediction for the same apparatus. Conventional quantum mechanics gives the same answer with the same assumptions. We still assume a rule for converting squared lengths into probabilities, a particular physical update and a source. The [time-history and boundary geometry](light-on-an-expanding-sphere.md) concerns how a wave propagates. None of these results makes light travel a shorter route through spacetime, derives a universal unit of action or explains why one irreversible record occurs.
