# 34J · From an energy minimum to a distance between light pulses

[Research record](README.md) · [Protocol and prior work](budget-protocol.md) · [Proof](budget-proof.md)

Draw a pulse twice. Slide one drawing by a little. Subtract the two waves, keep a running total of the difference, and pin that line along one edge of a flexible sheet. Let the rest of the sheet settle. The least possible sum of squared slopes measures the difference in **wave action**. Fast ripples disappear near the edge. Slow ones reach far inside.

**Can that same minimum tell us how often a detector mistakes one preparation for the other?** For a particular comparison, yes, under a condition on the source. Set a receiver to accept the original quantum state with certainty. Use the projector onto just that state. Feed it the shifted pulse. The acceptance probability is the exponential of minus the sheet cost in calibrated action units. This is one specified yes-or-no test. An optimal decision between two unknown inputs is a different problem.

![Two signed pulses, the sheet spanning the difference of their time integrals, and a match probability that falls to 35.35 percent after one unit of time.](budget.png)

The solid wave in the example has unit energy and unit action in the chosen units. At a shift of one time unit, the sheet cost is 1.04. The match probability is $e^{-1.04}=0.35345$. The ordinary coherent-state calculation gives the same answer. What has changed is what we needed to assume about the source.

## The physical condition

Imagine listing the ways to lower the source energy. Each channel specifies a frequency and the state left behind. Its strength includes both a reproducible wave amplitude and fluctuations into other states. Suppose the sum of all channel strengths weighted by frequency is no greater than the free energy, **for every source state**. Suppose also that the clock adds the frequency taken out and the rate of the state left behind. This says much more than conservation of average energy.

A calibrated linear force can reduce the equilibrium energy only so far under that restriction. At the lowest allowed value the whole budget must go into the specified wave, with no strength left for fluctuations. For **any two** such settings, the free clock now determines how their overlap changes as we smooth away faster components. Far inside the sheet only the vacuum remains. Working back to the edge fixes the original overlap, including its phase once we agree how to compare to the vacuum.

The condition tolerates exactly matching frequencies and a continuous spectrum down to zero. Each signal must have finite action. The earlier [one-bias resonance problem](tones.md) is avoided by requiring a stronger rule about the source and testing both preparations. No preliminary distance bound, canonical commutation relations, assignment of independent particles, or driven excitation gap enters this argument.

## Where the idea fails

The [source with a downward step](ladder.md) passes every scalar force and mean work test. At force 0.5 it has 0.25 units of free energy but weighted lowering strength 0.280278. Its fluctuations overrun the budget. A weaker ordinary oscillator can stay inside the budget while missing the required minimum. Both conditions do work.

Very slow modes are another danger. A mode of frequency one millionth can carry one action unit at an energy of just one millionth. Ignoring it hardly changes energy but can change a vacuum probability from 36.8% to 100%. Approximate energy calibration on a gapless band cannot by itself certify the overlap.

## What could be measured?

Prepare the two pulse states independently. A calibrated inverse of the reference preparation followed by a vacuum projection implements the match test, provided it is characterized on the relevant inputs. For a known free optical field this is displacement followed by vacuum detection across **all** participating modes. A missing signal may also be loss. Calibrate efficiency, dark events, pulse amplitude and phase, clock alignment, bandwidth, missing low-frequency action and the inverse operation independently. Count all launches and keep unresolved records as a range.

Fix the unit shift before collecting data. For a two-sided .01 risk under independent repetitions, [11,775 trials](budget-test.csv) give total probability tolerance .020 if combined bias and input uncertainty are at most .005. One possible split assigns .002 to uncertainty in the sheet cost (the exponential is 1-Lipschitz here) and .003 to all other causes. Reject the combined preparation, budget and readout prediction only if every compatible measured fraction lies outside the interval $0.353455\pm0.020$ on the same side. Unverified calibrations give no conclusion. The [earlier spectral test](dark.md) is the same proposed test of the downward link and is not counted again.

## What the sheet explains

The same boundary calculation now gives a concrete source test, a phase-sensitive overlap and a simple figure of merit for a time shift. It is a form of boundary reconstruction. The inward direction labels smoothing. It has not been identified with another time dimension, a route actually traveled by light, or a gravitational dual.

The ordinary theory begins with field oscillators and obtains the result quickly. The inverse argument replaces that starting point with a quantum energy budget, a free clock rule and saturation of a linear source. For a complete family these already entail the oscillator geometry on the prepared span. The origin of the budget and the unit of action still need a physical explanation. Quantum probabilities, the apparatus that records one individual result and composition between distant systems remain inputs or open problems.
