# 32G · The brightest of three ports can be forbidden

[Research plan](../RESEARCH_PLAN.md) · [Running record](README.md) · [Prior work](third-protocol.md) · [Design before simulation](third-design.md) · [Proof](third-proof.md)

Imagine sending the same light preparation into a switch with three exits. Suppose one unit of energy has to finish at a single exit. To move as little as possible, put it where the most energy has already arrived. Could the preparation vary invisibly from pulse to pulse, just enough to get all the quantum probabilities right?

**No, for one coherent three-component field per launch, drawn independently of the switch.** Even one input preparation and a finite menu of settings suffice. The rule can see all three outputs and break ties however it wants. This closes one natural extension of the [two-port picture](hemisphere.md). It leaves the common phase geometry of interference intact.

## Try to hide a weak signal

Start with a photon in path A. The test passes one hundredth of its intensity into the marked port. Each of 64 other settings makes that port from paths B and C alone. A photon prepared in A can never reach it there. Those settings are called probes.

To get a win in the test, the hidden wave has to carry quite a bit of energy outside A. The probes turn that liability into a visible signal. One dial combines B and C to give the marked port a head start. The other dial divides the remaining light nearly equally between the competitors. At least one dial pair makes the marked port win outright. The apparatus picks **one setting per launch**. It never has to read the same pulse twice, or know which hidden wave was sent.

![Marked port shares and a limit of the test](third.png)

Take real amplitudes with energy shares .5993, .4007 and 0. The marked port has .5002 of the test energy and about .361 at a well-chosen probe. The two rivals at that probe have about .320 each. This would give a full unit to an exit where a photon in A would never arrive. The figure on the right shows why increasing the test amplitude to .15 or .20 can spoil this particular argument.

## What the instrument would record

A randomized three-mode interferometer feeds three counters. Mark one detector in advance. In a common ready window keep all eight click patterns, including silence and coincidences. Count a success only if the marked detector fires alone. With perfect registration, the **test rate cannot exceed 64 times the average probe rate** for this rule. The photon predictions are 1% and zero, by squaring the first column of each optical matrix. There is no estimate of a hidden channel in this comparison.

The [fixed comparison](third-design.md) includes a margin for false test hits and a conditional detection floor. In 32,768 simulated photon tests and 524,288 simulated probes with losses and dark counts the marked counter fired alone **322 times and once**, respectively. That meets the decision rule of at least 225 and at most 12. [All patterns](third-counts.csv) and [controls](third-test.csv) are retained. These are generated data. The claim about a real apparatus depends on independent calibration, especially on whether waves that would reveal the contradiction can go missing.

## What failed, and what survives

* [Rudolph's qutrit model I](https://arxiv.org/pdf/quant-ph/0608120) already uses this rule and identifies forbidden outcomes in a family of preparations. The [finite argument](third-proof.md) covers **every** distribution of coherent hidden vectors for this rule. No claim of priority.
* An unresolved mixture with equal energy in three mutually incoherent modes gives three ties for every switch. A controller can then program the quantum probabilities directly. That control passes the photon benchmark while defeating the premise about the wave. Its routing costs more on average.
* A version that minimizes only the average over all orientations could cheat at isolated settings. Small random changes of the optics close that loophole for a genuinely optimal average. They also make darkness approximate. The [proof](third-proof.md) accounts for both changes.
* Comparing residual adjustments in [Note 12](../PhaseRouting/README.md) uses additional variables. Minimizing travel time, conditioning a wave on the future switch and coordinating records on a boundary each need a separate physical law. None follows from this calculation.

Four real coordinates locate a hidden complex ray in three dimensions, plus an unknown distribution, a winner rule and an assumed unit. Conventional one-photon optics needs the same four coordinates for a general pure input, then the optical matrix and the squared-amplitude law. Both accounts need a calibrated instrument. In this comparison the extra geometric rule fails even with arbitrary preparation weights. The payment size was stipulated throughout.
