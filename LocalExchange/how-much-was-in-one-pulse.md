# How much was in one pulse?

[One pulse](../ONE_PULSE.md) · [Previous guide](send-the-pulse-back.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A source sends one photon every time. A second source sends nothing half the time and two photons on the remaining launches. Assume the same optical mode. Both deliver one photon **on average**. Both can give exactly the same mean power at every point in a passive interferometer, including every phase and every delay.

Even a phase-sensitive holographic reconstruction of this first-order information cannot settle which source we used. A conventional way to tell is to split the input and count coincidences. Under ideal conditions the first source never lights both outputs. The second lights both on one launch in four.

![Equal mean optical history with one or several photons and a way to compare the underlying statistics](checktherate.png)

## Could the speed of the wave tell us instead?

There is one case where it can. We have to know independently how quickly the **whole system** can move, including all excitations and any apparatus coupled to them. Then a fast transfer of a pair as a unit has little room for the two particles to occupy different modes halfway. Recombining the modes tests just that possibility. A single excitation can leave a very different interference pattern.

| Test | What we found under that rate limit |
|---|---|
| [Halfway interference](fringecost.md) | Multiple occupations alone can produce up to 91.86% contrast. With exact full arrival at the earliest time, they give zero. |
| [Allow a little missing energy at the end](almostfull.md) | The unwanted contrast can shrink as slowly as the fourth root of the missing fraction. A square-root estimate fails. |
| [One tilted output halfway](midfront.md) | The maxima for singles and multiples differ by 13.91 percentage points. No final measurement is needed. |
| [Best stop and linear readout](beststop.md) | The gap reaches 14.38 points at 45.73% of the earliest full-transfer time. The halfway experiment is nearly as good. |

![How changing the stop and mixer affects a conditional source test](beststop.png)

## The reason to set this test aside for ordinary light

Sending a pair through the same passive device can double the range of frequencies in the full quantum state while leaving all mean power traces unchanged. Larger pulses give an arbitrarily large discrepancy. The [calibration counterexample](checktherate.md) therefore breaks a tempting argument. Measuring the wave's optical bandwidth cannot by itself certify the speed assumption used to interpret the interference.

For a source benchmark with ordinary apparatus, the established two-counter approach needs fewer assumptions about internal dynamics. Keep every gate. Use a common trigger, a verified vacuum input at the unused port and independently calibrated loss, timing and detector response. If a second photon can enter the spare input, the two photons may leave together and falsely suggest an excellent single source. The [worked simulation](checktherate-records.csv) includes that failure.

## What has been explained?

Phase geometry gives useful statements about fastest motion and what a given instrument can infer. The [two-way test](send-the-pulse-back.md) is an example where one very early reading predicts a second observable. The single-occupation comparison is also sharp, but takes the quantum number ladder as an input. A local detector that draws energy from its own supply remains a different physical hypothesis.

The end-to-end explanation remains open. We still need a mechanism for a lasting individual record and a fixed amount of action, or a precise reason that a proposed mechanism cannot work. No new measurement has been made. None of these results distinguishes fundamental physics from ordinary quantum theory. Next compare locally calibrated detector models on the same unselected gate records, checking the earlier exclusions before adding assumptions.
