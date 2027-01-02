# One step per exchange

[One pulse](../ONE_PULSE.md) · [Previous guide](what-fixes-the-slope.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Give two instruments a row of equally spaced tones each. They share a coupling that allows just one move. Raise the first tone one step while lowering the second one step, or do the reverse. No controller picks the final pair.

If every exchange conserves energy, moving from tone 2 to 3 on the first instrument must cost exactly what moving from 6 to 5 on the second releases. Apply that argument to every pair of steps and both rows have the same price per step. **This is the shortest argument for the common slope.** It leaves the price itself free.

Remove the link between two tones on the first instrument. The whole upper part of that row can now have an extra energy cost without any allowed transition detecting it. The physical access assumption does real work.

## How long should we look?

Picture the possible pairs with a fixed sum as stations on a line. Energy differences between stations are what we want to test. A wave beginning at one station spreads in both directions, reflects at the ends and sometimes comes back to where it started. Reading a two-station system exactly at its return can make it look as if nothing happened.

Start at a random pair. Choose a readout time at random from a fixed window, independently of the pair. Measure the energy change of both instruments together. For this ideal coupling, letting the window grow in proportion to the row length keeps the test sensitive to **every** departure from two straight lines with one slope.

![Worst measured sensitivity for short and long waits, and approach to the infinite time average](walksplit.png)

Here is a worked example with 65 tones per instrument.

| Maximum wait in inverse link units | Smallest mean squared imbalance per unit of summed mean squared fit error |
|---|---:|
| 1 | 0.00258 |
| 528 | 1.30952 |
| Infinite time average | 1.30916 |

The weakest case at a short wait can be more than 500 times harder to detect in squared imbalance. The [proof](walksplit.md) guarantees a coefficient of at least one third in the middle row, including when we increase the number of tones and increase the wait proportionally. These numbers describe an ideal wave model. They are not measurements of light.

## A clock result needed checking

An earlier argument about waves on chains seemed to provide the time estimate directly. Two steps in its public proof fail. [The separate check](laterow.md) shows why the starting site matters.

* **Start at the end.** The slow modes of the chain have very small amplitudes there. The stated inverse-time guarantee survives. This is how the earlier computing clock was initialized.
* **Start in the middle.** Many slow contributions can reinforce one another at particularly late times. A single reading, the average of a cosine across the output positions, exposes the problem. The worst coefficient grows logarithmically with chain length.
* **Ask only for a useful energy test.** A wait proportional to length is enough. The proof directly bounds the portion of an energy error that can remain hidden in slow modes.

A low error at a few convenient times does not settle a claim about every later time. Conversely, a bad late-time coefficient may concern a signal too small to measure in practice.

## What is simpler now?

Previously we had to compare a pair with another deliberately chosen pair of the same total. One nearby-step interaction and a clock can replace that choice. We still assume two calibrated rows, equal coupling strengths, independent input choices and a rule turning wave amplitudes into measured probabilities. A conventional wave calculation gives the same spreading. Quantum mechanics immediately gives the same energy per angular frequency for one excitation of each kind. If we assume two classical oscillators at one common action, they also pass the energy test.

The geometry of allowed changes explains the equality of slopes under these assumptions. The geometry of the wave explains why a finite observation can be informative. Neither explains a unique excitation, a permanent click or the value of the action scale. A time-history minimum or a boundary encoding has yet to supply those missing steps.

The next question is whether **changing the number of signals** does more. If two independently prepared signals can merge into one at their summed frequency, do energy offsets or variations in the amount carried by each survive? A credible answer has to include every unsuccessful attempt and every other system that can carry away the difference.
