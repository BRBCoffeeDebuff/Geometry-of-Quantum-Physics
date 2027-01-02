# What paid for the shift?

[One pulse](../ONE_PULSE.md) · [Previous guide](a-triangle-during-the-wait.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose a phase experiment says a wave's energy always goes up by a whole number of steps. Then a second instrument measures the incoming and outgoing energies and reports a half step on most launches. **Both instruments can be working correctly.** The first energy reading has changed the wave.

## Try it with three tones

1. Prepare three equally strong tones with fixed relative phases. Set a converter to send their combined wave into one output level. Route the two independent wave patterns perpendicular to that combination into another level half a step higher.
2. Compare two paths. On one path wait before conversion and on the other wait afterwards. At the original starting phase the whole interference curve is exactly the one expected from a random choice of zero, one or two steps. Even a perfect scan of both quadratures gives this answer.
3. On a separate ensemble read the energy first. That destroys the three-tone phase relation. Each separate tone now reaches the higher band with probability two thirds. The energy increases include half steps on **two thirds** of launches.

![A whole-step phase scan and the half steps that appear after measuring the input](delaywork.png)

[The calculation](delaywork.md) includes a simple diagnostic. Randomly wait zero, one third or two thirds of a cycle **before both paths**. This cancels the cross terms between the three input tones. The whole delayed curve now reproduces the statistics from the successive energy measurements. A change in the start time is doing a different job from a change in the time between operations.

The shortest standard derivation is to add amplitudes for indistinguishable paths and probabilities for paths distinguished by a recorded energy. The geometry identifies the directions left untested by the chosen starting states. We did not observe an energy change in an unmeasured intermediate state.

## Now include the supply

A device that raises energy needs a source. Insist that every increase of signal energy comes from an equal decrease of supply energy. This rules out some explanations and leaves others.

| Initial supply | What the phase scan can hide |
|---|---|
| Independent, with no coherence between energies | Nothing of this kind. The phase and sequential histograms agree. |
| Independent, prepared with known relative phases | A discrepancy can survive exact energy balance. Four coherent levels can hide 25 out of 64 sequential changes in the two-tone test. |
| Correlated with the signal before the test | Even individually stationary systems can carry relative phase jointly. Checking either one alone can miss it. |

[The finite-supply result](supplygrid.md) explains the size of the effect. Imagine being told the total energy. If that tells you exactly which tone came in, alternatives cannot interfere inside that total. If several different tones and supply levels give exactly the same total, the converter can mix them. This is also why a broad supply with deep gaps may be a poor reference.

## Where this leaves the geometry program

[The three-zero study](threedark.md) shows how a two-state probe can test both gaps between three assumed whole steps. The simple constant drive that succeeded with two zeros loses its optimality. The probe can stay small if the control changes during the wait. That result concerns a fixed scalar shift on each launch. The converter example shows why a phase scan alone cannot establish that premise.

The experiments would use calibrated modes, controlled delays and separate energy readings. They are mathematical predictions and simulations. Ordinary quantum mechanics explains them, and classical waves give the same interference intensities. Encoding the waves on a boundary can retain the phases. It still needs a rule connecting those phases to the energy transferred by each component.

We have so far used the same factor to convert angular frequency into energy for the signal and its supply. The next test removes that assumption and asks which observed exchanges, if any, could force a common factor. A successful argument would still need to explain why there are discrete transitions and why a detector makes a lasting record.
