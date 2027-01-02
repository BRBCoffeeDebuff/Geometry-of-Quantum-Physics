# What can we learn from the part of a wave that leaves?

[One pulse from source to detector](../ONE_PULSE.md) · [Previous guide about fixed payments](what-one-payment-needs.md) · [Proofs, controls and replay](README.md) · [Plan](../RESEARCH_PLAN.md)

Send the same pulse many times into a receiver with a complicated interior. On some launches look early and ask how much of the wave has left the source. On other launches look later and ask which energies the receiver gained access to. The energy here is the total of the receiving system measured with its internal connections intact. Zero is the initial average energy.

**The two readings can disagree with a proposed wave model even when each looks reasonable on its own.** This gives us a way to test the model before we understand every component in the receiver.

## Try to predict the result

Suppose the frequencies present in the initial pulse under the coupled dynamics occupy a band one unit wide. A quarter turn of relative phase between the edges sets the early time. The late time comes after two and five eighths relative turns, or 10.5 times the early delay. All receiving frequencies are at or above the starting mean. Call frequencies at least 0.8 units above it high.

Here are two possible reports. The same contact acts on every launch. We inspect each launch just once.

| Early departure | Late departure | Late arrivals in the high band, per launch |
|---:|---:|---:|
| 9% | 30% | None |
| 9% | 30% | 30% |

<details>
<summary>Which report could the model produce?</summary>

The first works. Even a receiver with a single additional mode can match both departure rates. The second is impossible under the stated conditions.

A late high-band rate of 30% would require over 13.7% to have left at the early time. A reading of 9% is too low. With one percentage point of allowance on each measurement the discrepancy survives.

A simpler test using only the late reading allows up to 36%. It would miss this discrepancy. Conversely, if the late high-band rate were 43%, that simpler test would already exclude the model.

</details>

![Two ceilings on the probability of a high-energy arrival, with two proposed experiments](ceiling.png)

These numbers are examples from calculations and simulations. We have no experimental data for this apparatus. [How to run the comparison](two-times.md#prospective-comparison) and [when one reading suffices](ceiling.md).

## What the geometry explains

Imagine the complete wave as a unit arrow in a space of possible wave configurations. Project it onto the part in the high band. If almost all the wave is there, that part, normalized to unit length, points almost the same way as the original arrow. A bounded energy measurement cannot have very different averages on two such close directions.

The complete wave keeps its starting average energy. The normalized high part has mean at least 0.8 above it. The sine of the angle between the arrows must therefore be at least 0.8. The squared cosine, which gives the high fraction, can be at most $1-0.8^2=0.36$. This is an ordinary [state distance calculation](ceiling.md#a-direct-application-of-state-distance).

The early reading supplies different information. Before phases can wrap around, a wave that stays close to the source limits the strength of its coupling to the receiver. The spectrum of the departing wave gives a lower limit on that same strength. The [short proof](spectrum.md#two-perpendicular-components-suffice) resolves the outgoing wave and its energy-weighted version into parallel and perpendicular parts. It works even for a continuous band of frequencies. A signed average can vanish when high and low frequencies balance, so the squared offsets matter too.

The shortest conventional calculation for two coupled modes is a single sine squared. For the simple example at the 36% limit, the departure probability after phase difference $\phi$ is $0.36\sin^2(\phi/2)$. That formula needs a two-mode model. The geometric inequalities above still apply when an unknown number of modes participate. They predict limits, leaving the exact time history open.

**The key calibration** is the width of the frequencies occupied by the full interacting system. A weak component outside the presumed band can return after an unnoticed whole number of turns and defeat the inference. And a meter that ignores interactions among the receiving modes can assign the wrong energy to the outgoing wave. Both failures are [explicitly reproducible](two-times.md#a-missing-tail-can-invalidate-the-test).

## Does heating select the answer?

Our starting question was whether thermal equilibrium makes a receiver choose the most economical rotation on its own. We found a simpler reason why some models must give one payment whenever their mean is independent of the pulse shape.

* Count each compatible combination of a microscopic starting state and a successful finish, allowing only transitions with exactly balanced bare energy. If that count just matches the number of independent input wave shapes and every input has some chance to succeed, the shapes can expose every allowed payment. A common mean then forces a single amount. [No minimum-distance assumption is needed.](shells.md)
* A temperature determines the weights of states once their energies and multiplicities have been supplied. It leaves their number, the coupling and the time of observation unspecified. A heated register and an empty meter are separate preparations.
* If we allow the interaction to change the energy of the parts, [opposite changes can cancel in the mean](detuned.md). The requirement that different starting waves remain distinguishable forces extra changes [even on failed launches](failed.md).
* The least unwanted transfer can occur [after many turns](late.md). The [weakest coupling](strength.md) can be a limit that no finite duration attains. Minimizing distance, duration, strength and unwanted transfer are different physical proposals.

## End-to-end assessment

The strongest simplification is that one prepared direction and an outgoing energy measurement can replace a detailed description of the receiver for a family of bounds. The one-time test needs a width and a threshold. The two-time version also needs a calibrated early delay, a fixed preparation and a restriction on the uncounted frequencies. Neither fits parameters to the late reading.

The distances are between states. A boundary frequency record could be used if it preserves the required spectral information. Holographic encoding by itself supplies no guarantee of that preservation. No shorter path in spacetime has been established.

Conventional quantum mechanics gives every prediction here. Classical coherent waves give the same normalized intensities. The step from intensity to the frequency of individual readings is still supplied. We have no derivation of an absolute action unit. Our next [planned investigation](../RESEARCH_PLAN.md) asks whether a wave can leave the source and stay away indefinitely without an externally chosen stop, and whether that would suffice for a permanent detector record.
