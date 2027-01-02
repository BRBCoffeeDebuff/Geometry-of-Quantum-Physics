# A dial and a sphere

[One pulse](../ONE_PULSE.md) · [Previous guide](could-two-counters-share-a-clock.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Two detectors try never to report together. Each sees a copy of a shared signal. Give one copy a private turn before it reaches its detector. How much can the detectors still agree about?

**The surprising part is the difference between two geometries.** A finite list of turns on a circular dial always leaves some fine pattern almost unchanged. On a sphere, there is a list of six special turns that limits every pattern at once. The difference matters when judging whether a split classical wave could imitate a single photon's counter records.

## Try to hide a double

Each counter must fire on 47.5% of a long run of balanced splits. Keep every trigger, even when neither counter fires. Suppose one detector receives all of its shared information through the transformed signal. It cannot see the private command. Here are conditional predictions for ideal operations on the specified uniform inputs.

| Common input at the detectors | What the experimenter does privately on one side | Minimum or proved floor on two reports |
|---|---|---|
| [One clock hand](shakethehand.md) | Add a continuous uniform shift of up to a tenth of a turn either way | Exactly 2.8125% |
| [Same hand](fineclock.md) | Pick from any finite list of shifts | Zero is possible |
| [One polarization direction](sixturns.md) | Choose either sense about one of three perpendicular axes through the special angle | At least 3.975% |
| [The full two-component wave](keepthephase.md) | Make two fresh choices, allowing unknown phase changes with each command | At least 2.3876% |
| [Two copies separated in time](keepthephase.md) | Apply the same private operations to both copies | Zero is possible with a random phase carried between the copies |

![The six-turn guarantee includes patterns far finer than the numerical checks](sixturns.png)

**Why the circle fails.** Draw many narrow stripes at equal spacings. For any finite list of shifts one can choose a number of stripes that makes every relative shift almost a whole number of spacings. The two detectors can continue to use opposite stripes. A slight chance of missing a signal gives them enough room to avoid every double.

**Why the sphere changes things.** Turns about different axes rearrange one another's stripes. A [published theorem](sixturns-protocol.md) proves that six particular turns leave a limit on how much of any pattern can survive averaging. The angle is about 126.87 degrees. Arbitrary collections of rotations can fail even if a polarization meter reads zero on average.

**Why another pulse matters.** If both copies move together, one can compare them. Their relative phase is unchanged. That untouched phase can serve as a new dial.

## What matters for an end-to-end explanation

A single photon at direct polarization-insensitive counters gives zero ideal coincidences in all these tests. The established quantum argument is shorter once one excitation is assumed. The geometric analysis tells us which information a competing model would have to carry. It supplies no unit of action or irreversible record.

No new experimental data are reported. In particular, angle calibration to a finite number of digits does not establish a bound over infinitely fine responses. A programmed list of nominally uniform source directions can fail too. The next question is which information survives when the apparatus mixes the modes themselves.
