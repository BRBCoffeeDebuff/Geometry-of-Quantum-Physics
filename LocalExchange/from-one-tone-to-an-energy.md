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

## 4. Compare colors

Imagine pushing two tuning forks at once. If their frequencies differ, their hands sweep out different angles as time passes. By combining rotated versions of the same push, one can isolate either fork in the mathematical argument. An exact energy test on [one pulse containing several frequencies](manycolors.md) therefore checks the proposed cost per radian on each illuminated frequency. No integer relationship between their periods is needed.

If two forks turn at the same rate, the pulse may only see their sum. Their difference can hide a different cost. Energy conservation when several frequencies convert into one another is also insufficient unless there are enough independent conversions. For instance, a single exchange between frequencies 1, 2 and 3 conserves both costs (1, 2, 3) and (1, 3, 4).

## 5. How much can a quiet meter tell us?

The last experiment asks a different question. Supply an atom with a calibrated gap and let it exchange an excitation with the wave. If the two energies match, the atom can change and the wave can change while their combined energy stays the same. A warning light reports a detectable change in **combined** energy.

A particular pulse can exchange the excitation and then bring it right back, hiding the only wrong step. Even a whole fixed menu of strengths [can miss an error](atomcheck.md) concentrated high on the ladder. Instead draw a strength at random over a continuous interval. Each step must get a real chance to move. That condition has a precise meaning in the [proof and numerical tests](onealarm.md).

![The state bound eventually reaches a resolution floor, while a rare transition can still carry very large energy.](onealarm.png)

Consider a hypothetical instrument that flags changes above .02 thermal energy units. Its error is at most .005 except on at most 20 launches per million in probability. Use a reference gap of one thermal unit. If the meter stays quiet in 100,000 independent launches, the 99.9% upper confidence bound on the distance to a thermal wave independent of its surroundings is .08383. In other words, for some such ideal state, every event probability differs by at most about 8.4 percentage points. This is a bound for a particular equilibrium preparation. The plot on the right shows why even this result permits huge average costs from rare events.

A warning light is already a detector. This experiment takes its ability to make a record as given. The independent reference gap is equally important. The experiment checks consistency between two devices. It cannot set an absolute energy scale using only a phase.

## What has and has not been explained

| Question | Short conventional answer | What the geometric route adds |
|---|---|---|
| Which clock steps? | Resolve the spectrum of the contact. | Three exact delays plus a reference isolate one frequency. |
| Which strengths? | Start with the oscillator commutator and a bottom state. | The fringe rate and the timing test can supply that commutator. |
| Which energy? | Use the time generator multiplied by the known action constant. | An equilibrium comparison tests an independent candidate cost per clock step. |
| Which parts of the preparation can hide? | Compute all exchange probabilities from a specified state. | A lower bound on exchange at each step turns an energy alarm rate into a bound for the joint state. |
| Which outcome becomes real? | Apply a measurement rule to the state. | No additional mechanism here. The instrument and probabilities are still assumed. |

The reconstruction starts with a quantum state space, unitary evolution, a faithful stationary mixture, a lower-bounded discrete clock and calibrated measurement rules. The energy comparison adds a temperature, an equilibrium law and a separate work observation. Conventional quantum mechanics remains shorter for predicting the given oscillator. The reconstruction makes some of the assumptions testable against one another.

This phase plane describes accessible wave operations. The [shortest time-history distance](closest.md) loses information in some comparisons. [Two regions of a boundary](tworegions.md) can share a hidden label. Neither establishes a shortcut for light through spacetime. We can test a proposed common action across colors and limit how much the preparation can hide. We still need a physical reason the scale is universal, a derivation of the exchange interaction, a source and matter model, and an explanation of one irreversible record.
