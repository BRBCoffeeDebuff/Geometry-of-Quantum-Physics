# How much energy does one turn cost?

[End-to-end plan](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us) · [One pulse](../ONE_PULSE.md) · [Reproducible studies](README.md) · [Previous guide](the-gain-and-the-loop.md)

A clock tells us how fast a wave turns. A calorimeter tells us how much energy moved. Imagine trying to build the second instrument out of the first. What could go wrong?

**A hidden switch can change the energy bill without changing anything the clock sees.** In our computer example the push leaves that switch alone. On odd steps of the clock, the identity of the high-energy switch position changes in one model. The average energy cost of a push goes from .693 to 1.570 in thermal units. Both systems show exactly the same histogram on the left.

![The same visible clock, two different mean energy costs and a test using the independent work measurement.](onepush.png)

This is why we need three links in the argument. The clock must identify which changes are allowed. The wave must tell us how big the transition amplitudes are. An independent energy test has to check which changes actually cost the same amount.

## 1. Find the clock steps

Prepare a stationary mixture with some weight on every mode. Compare the contact with itself after several different delays. An exact single tone means this contact connects clock readings separated by that frequency. There is a [short test with three delays](onefrequency.md) and the reading at zero. One delay rules out all but odd multiples. The other two distinguish the right multiple in exact arithmetic.

The ordinary derivation resolves the signal into its frequency components. Our geometric shortcut works because each wrong frequency would add a nonnegative mismatch. In a laboratory even an extremely fast tone can agree to high accuracy at the chosen delays. A finite experiment needs control of the unmeasured bandwidth.

## 2. Find how strongly the steps are connected

Apply the same contact a quarter period later to get a second direction. Push around a small square. Interfere the result with a path that skipped the square. In an ideal oscillator the fringes shift, but retain their full contrast.

When the contrast loss falls faster than the fourth power of the side, the [one-tone proof](onefrequency.md) forces the usual oscillator strengths. In units set by the first transition, amplitudes go as $1,\sqrt2,\sqrt3,\ldots$. The proof uses a lower bound on clock readings and allows more than one ladder with unrelated starting points. A finite push can go up, go down or leave the reading unchanged.

![An alternating sequence of strengths has the same two-point correlation but different probabilities after a push.](onefrequency.png)

The two curves on the left coincide everywhere. Timing alone cannot distinguish them. In our simulated example the no-change rate after the same push is 21.17% or 43.25%. Small loops separate the two ideal models without counting steps.

The [general fourth-power result](fourthpower.md) needs energy bounds on the pulse speeds and on the states reached. A [thermal circle](thermalcut.md) shows why a finite energy budget alone is too weak. A [randomly moved small loop](movetile.md) gives a finite error bound when the exact rate is unknown. Measuring a large loop directly is usually cheaper.

## 3. Check energy separately

Use a known temperature. Apply one nonzero push and its inverse on separate preparations. Measure clock changes in each direction. Independently measure the average energy the forward push deposits in the system. The [work comparison](onepush.md) combines these readings into a nonnegative number. If it vanishes exactly for the proposed energy step, then every transition of that push has the correct cost under the equilibrium assumptions.

Here geometry does useful work. Turn the clock. The tested push rotates around a circle while preserving the same cost rule. The differences between points on the circle fill a disk. By adding short steps we can reach any point of the plane. So one exact check applies to every displacement of that mode, including transitions we never directly counted. A finite experiment can put a bound on the fraction of mismatches instead.

## What has and has not been explained

| Question | Short conventional answer | What the geometric route adds |
|---|---|---|
| Which clock steps? | Resolve the spectrum of the contact. | Three exact delays plus a reference isolate one frequency. |
| Which strengths? | Start with the oscillator commutator and a bottom state. | The fringe rate and the timing test can supply that commutator. |
| Which energy? | Use the time generator multiplied by the known action constant. | An equilibrium comparison tests an independent candidate cost per clock step. |
| Which outcome becomes real? | Apply a measurement rule to the state. | No additional mechanism here. The instrument and probabilities are still assumed. |

The reconstruction starts with a quantum state space, unitary evolution, a faithful stationary mixture, a lower-bounded discrete clock and calibrated measurement rules. The energy comparison adds a temperature, an equilibrium law and a separate work observation. Conventional quantum mechanics remains shorter for predicting the given oscillator. The reconstruction makes some of the assumptions testable against one another.

This phase plane describes accessible wave operations. The [shortest time-history distance](closest.md) loses information in some comparisons. [Two regions of a boundary](tworegions.md) can share a hidden label. Neither establishes a shortcut for light through spacetime. We have a conditional route to one mode's spacing. We still need a reason different colors share the same action per radian, a source and matter model, and an explanation of one irreversible record.
