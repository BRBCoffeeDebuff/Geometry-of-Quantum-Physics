# Can a meter undo a turn of light?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](two-rulers.md) · [Record and replay](README.md)

Imagine a clock hand that light can turn. Let the light run a little longer on one path. A higher frequency advances farther around the clock. Now ask an energy meter how far to turn the hand back.

For an angular frequency $k$ and delay $t$, the first turn is $kt$. A reading $y$ predicts a turn of $yt/J_0$, where $J_0$ is the proposed conversion between frequency and energy. Multiply a frequency by a time and you get an angle. Divide an energy by an action and you get a frequency. That is where the two measurements meet.

**Try two colors.** Let one turn three times as fast as the other. Pick a delay when the slower one has moved a quarter turn. Where is the faster one? Three quarters around. The two hands point in opposite directions. Returning by the wrong angle leaves the pointer pointing exactly backward.

Double the delay. The two answers now differ by a whole turn. Even a meter that always swaps the colors looks perfect.

![At half a relative turn the wrong reading is exposed. At a full turn it can pass.](delaycheck.png)

In the [controlled-delay comparison](delaycheck.md), a reference with two coherent states plays the role of the hand. On a definite frequency the chance of a failed return is

$$
\sin^2\!\left[\frac{t}{2}\left(k-\frac{y}{J_0}\right)\right]
$$

for the reported value $y$. Two paths give this result by taking half the difference of their phase factors and squaring its length. With a superposition of colors the joint amplitudes must be combined before squaring. In the two-color, two-label example the half-turn still exposes every wrong assignment in the average over the reference levels, for any relative phase. This is ordinary quantum interference. [The antecedents](delaycheck-protocol.md) include phase recovery from a measurement record.

## What the geometry saves

When the hand directions are opposite, the path stores an independent answer to the binary question. On an equal superposition, count how often this answer disagrees with the meter. The same comparison can be made by preparing one known color at a time and saving its label. Both versions can test a meter even for future inputs entangled with another system. The [error bound](binerror.md) explains why a one-percent failure frequency on two known colors can still hide a ten-percentage-point error on a superposition.

| What we can supply | What to try first | What this costs |
|---|---|---|
| Known labels on separate reference pulses | Compare the labels directly | Trust the source labels and test for leakage of that information to the meter |
| An equal coherent superposition of two levels | Check the half-turn | Control the relative delay, protect the reference and calibrate the bins |
| Unknown occupations with a stationary mixture of known coverage | Use the [three filter settings](quietoperator.md) | Verify the conditional filter and its success probability. The subtraction can be statistically expensive |
| Several colors and continuous energy readings | Scan delays and record the unrounded readings | Exact cancellation on an interval is decisive in the ideal model. Arbitrarily close readings still require resolution estimates |

At an illustrative accuracy target, zero errors in 400 independent binary trials suffices for the first two designs. The registered conservative design for the filtered comparison uses 64 million. The powers and calibrations differ. These are simulated design checks. No laboratory data were taken.

## Why we discarded several simpler answers

1. **Weigh the vacuum.** A background that stays fixed during the trial disappears from a [work difference](workzero.md). Coupling it to one path can reveal it but that interaction must be built. [Pressure](nullstress.md) also rules out identifying a spatially filtered radiation background with a cosmological term. A response to the mean alone can miss fluctuations.
2. **Compare two pushes.** Under a specified model of a fluctuating action scale, a linear push and a change in stiffness weight the runs differently. Holding [phase strengths](twokicks.md) fixed and holding [physical work controls](workdrive.md) fixed are different experiments. In the latter, two equally likely scales .5 and 1.5 give arithmetic and harmonic means 1 and .75. A controller that changes with the scale can spoil the inference. The oscillator calculation needs a physical model for those controls.
3. **Check brightness.** [Four launches and one energy meter](onecalorimeter.md) can reveal changing signal distributions. Source drift can mimic a change in payment. Matching the meter to a [quiet port](balancedquiet.md) removes one brightness problem, yet one arrival always gives a straight line in that splitter test.
4. **Check parts of a pulse.** Two wrong payments of .10 and 1.90 add to the correct two. [Retaining random parts](subsets.md) exposes the error. But the same comparison on a coherent input with a phase-sensitive meter can give [zero or a negative score](quietoperator.md). The meter that passed with exactly zero in that example failed on 45 of 400 simulated half-turn trials.

## Where this leaves time, geometry and holography

The earlier [expanding boundary](fronttrace.md) asks how a wave reaches a surface. Here the path delay is prescribed and the squared chord measures a disagreement between two phase changes. There is no minimization over physical routes. The phase can agree after a longer wait simply because it wraps. A boundary representation that preserves the same times, reference and readings would predict the same comparison. It must explain how the apparatus acquires the reference and the action scale to reduce the assumptions.

The geometry explains the timing choice and the blind spot. The two-amplitude derivation already gives the prediction just as quickly. Both rely on coherent control, the preparation, an independent clock, energy calibration and a probability rule. Neither produces the value of the action unit, an irreversible outcome, a physical extra time direction or a deviation from quantum mechanics.

**Next question.** Can a finite range of delays bound errors in the raw energy reading, without hiding small discrepancies inside bins? First compare a coherent input and the same input with relative phases randomized, over independently known frequency gaps.
