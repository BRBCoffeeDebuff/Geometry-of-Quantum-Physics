# Three tones and one clock

[One pulse](../ONE_PULSE.md) · [Previous guide](one-step-per-exchange.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Play tones 2, 5 and 7, counting from a fixed fundamental frequency. The identity $2+5=7$ poses two different questions.

* If I move my clock, will the changes in phase at tones 2 and 5 add up to the change at tone 7?
* If I prepare each tone separately, will the first two **energies** add up to the third?

The mathematics has a striking overlap. The instruments have different jobs. Answering the first question perfectly still leaves the second open.

## A clock that goes around

Record a pulse at the boundary of a region. Later, another instrument records what might be the same pulse. Suppose their measured magnitudes agree. A common time shift turns the phase of the seventh harmonic seven times as far as the first. We only get to see where each hand ends up.

![A common shift behind wrapped phase readings and the danger of relying on the final tone](wraptime.png)

There is a way to test this without counting complete turns. For each pair of harmonics on the list whose sum also appears, put the two measured turns together. Measure how far the result lies from the turn at their sum, using the straight chord on the unit circle.

[The wrapped phase result](wraptime.md) says that a typical chord error of 0.10 guarantees a single delay with typical fit error below 0.159. Here “typical” means the square root of the mean squared chord, first over allowed ordered pairs and then over individual tones. A few bad tones can remain. The argument pairs tones from opposite ends of the list and uses one Fourier transform. It also explains why trusting just the highest tone can be disastrous.

The shortest conventional prediction is the Fourier time-shift theorem. Each coefficient acquires a phase proportional to its frequency. The additional result goes backwards, from imperfect phase comparisons to the existence of one good time shift. A boundary hologram can supply the complex coefficients if the reference is calibrated. This test cannot decide which route in space produced the record. Nor can it tell whether different launches share an absolute clock.

## A meter that reads joules

Now use the same family of preparations at all three tones. Take a **fresh** energy reading every time. On average over the same triangle of settings, an RMS addition mismatch of 10 millijoules bounds the RMS error from a single energy line through zero by 7.08 millijoules. The error includes fluctuations between launches.

No measurement at zero frequency was needed. The same extra payment on every preparation would appear twice on the input side and once on the reference side. [The three-reading proof](sametone.md) credits the fixed-energy matrix to earlier work by Dou, Fan and Zhou on phase reconstruction. Fluctuations enter by counting how often each tone is used.

A converter that actually merges two pulses could make their total energy reappear exactly in the output while all individual energies fluctuate. Comparing with a fresh reference requires more than that conservation law. Conversely, if an instrument claims to merge all 81 random pairs from two rows of nine tones into just 17 complete physical outputs, [the inverse test](joinpair.md) shows where to look for hidden records. Matching phases can allow one coherent combination per sum through perfectly.

## What this gives the end-to-end model

| Test | Extra inputs | What it constrains | What it leaves free |
|---|---|---|---|
| Wrapped phases | Two calibrated records, all harmonics present | One time shift for their relative phases | Whole periods, paths and amounts |
| Independent energy readings | Repeatable family, independent preparations, finite second moments | One energy per harmonic index with a common slope in the ideal limit | Value of that slope, origin of the preparation |
| Forward and reverse conversion | A specified complete output per sum and the true inverse | Hidden mismatch including effects of failed attempts | Unbounded size of rare payments without a separate cap |

In conventional quantum mechanics one excitation per tone has energy $\hbar\omega$ above vacuum. In classical mechanics a harmonic oscillator at fixed action $J$ has energy $J\omega$. Both pass the ideal tests. The geometry makes a noisy comparison easier to interpret. The complete theory still owes a reason for one fixed preparation, one definite detector record and a link between the phase clock and an independently measured energy.

The next question is whether a single time average of a boundary field can certify the phase geometry, without separately reading every triple.
