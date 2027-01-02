# Can interference and full marks come from the same wave?

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Previous result](what-a-mark-spends.md) · [All studies and replay](README.md)

**The same two waves are good at two different jobs.** If most of the energy is on the left, the left lamp can afford to signal twice in a row. If the waves are equal and in step, a mixer can send everything to its bright output. A source that has to commit before we choose the job has a limit. A pair of arrows is enough to calculate it.

In our strongest example a model of divisible waves scores **at most .87268 on average**. The conventional photon prediction is **.90125**. That difference matters only if each counted mark spends real energy, the available reserves are small and the incoming power has been independently bounded. We have calculations and simulations. We have no instrument readings.

## The switch and the bill

Put two lamps on the direct route and two more after a mixer. On each launch make a fresh random choice after the two input waves are committed. The unused lamps receive nothing. Each lamp may keep up to half a payment for later.

* **One time in three, read directly.** Add half a point for the first sole mark. From then on add one if the same lamp wins again, or half if the other wins. A blank or double earns nothing. Remember the last sole mark through the quiet gates.
* **Two times in three, mix the arms.** Add one for a bright-port payment. Keep both flags even in a coincidence. There is no penalty for a dark flag.

Subtract half a point at the end for the bright lamp's starting reserve and divide by the number of launches. We use 192. Every launch counts. The score is a lower bound on a required energy budget in payment units. It is not a probability.

Why does a repeat matter? With half a unit saved, the first lamp needs another half. Suppose both direct lamps always received the larger of the actual shares. This can only help. After the least possible first payment the winner is empty and the other lamp is full. A repeat needs one, a switch needs only half. [The interval proof](equalfeed.md) shows why sending extra light earlier cannot lower the total. It even permits the lamps to know all future marks.

## Where the geometry enters

Draw a real arrow with one component for each arm. Its squared length is the incoming energy. The direct comparison uses the larger squared component. The bright output is the squared projection onto the diagonal. The two best directions differ by 45 degrees. A [two-by-two matrix](paidchoice.md) finds the arrow that does best across the random choices. Its largest eigenvalue is $(3+\sqrt5)/6$, about .87268. The proof also works for complex waves, unequal pulse shapes, hidden modes that undergo the same optics and a source adapting to past results.

If the **mean** incoming energy is at most one payment, the mean score obeys that same limit. Nothing here requires each pulse to have the same energy. It does require the physical switch to be independent of the waves already sent. Letting the source know the current setting or letting a power supply write the mark defeats the test.

![Two ways of routing the same light and changes in the separation under different detector assumptions](paidchoice.png)

## The shortest photon calculation

One ideal photon reaching the direct setting marks one lamp, equally likely on either side. After the first mark, repeats and switches are equally likely, so the mean direct credit approaches ¾. With the mixer and aligned phases the bright lamp receives the photon with certainty. The long-run score approaches $(1/3)(3/4)+(2/3)(1)=11/12$. It takes the usual photon state and absorption rule to make that calculation.

[The full comparison](paidchoice.md) includes false flags, missed events, rare photon pairs and the finite initial reserves. The 80,000 simulated blocks gave .90119. At 95% absorption the prediction falls to .86472. [The circle test](switchcurve.md) shows that no switch probability recovers a positive long-run gap at that efficiency for these half-unit stores and the specified contrast. If the stores hold a full payment instead, .99 absorption and longer blocks can recover a gap, but at a much higher experimental cost.

## Why we changed the experiment

| What we tried | Result |
|---|---|
| [Watch average arm powers](tiltbudget.md) | A mean split of 50/50 can hide the necessary energy shifts. In the 64-launch example the minimum diversion averaged only 1.819% per launch. |
| [Watch the dark output](twodark.md) | Two direct payments at one lamp require an uneven split if the total is fixed. A brighter pulse on a repeat can mask the effect. |
| [Measure both output energies](bothlight.md) | A two-gate test survives varying brightness. Perfect cancellation can fund direct reports up to 82.84% in its ideal example. |
| [Use longer records](equalfeed.md) | The limit drops to 68.75% at sixteen gates. **We withdrew the proposed clipped-meter test.** A bright pulse can pay a bill and refill a store in one go. |
| [Increase the range](refillcap.md) | Three bright units cover that refill. Even a 95% efficient counter can fall short of the separate response calibration. |
| [Use only paid marks](paidchoice.md) | A silent detector need not explain itself. The test requires independent upper bounds on all energy the lamps could spend. |

## What would an experiment actually need?

First determine whether a lamp can document a lasting transfer of at least one calibrated unit, and how much it can have saved before the gate. Measure the source energy in those same units, including all extra supplies. Test the switch for leaks and the optical transfer across every usable mode. A one-percent error in the source-to-payment ratio would already cost more than the primary systematic allowance. A powered display by itself cannot settle this question.

The [protocols and numerical checks](README.md#research-record) use seeds 67005–67011. The six retained primary comparisons in 67E–67K have a combined upper bound below .0053 for false rejection by the union bound **only** under their respective independent-block, calibration and model assumptions. The failed 67H comparison has no valid such guarantee and is excluded. This bookkeeping excludes exploratory scans, calibration failures and other repository studies.

**What has become simpler?** One remembered lamp and a pair of projections replace an assumed response curve for every weak signal. The photon calculation is still simpler for predicting the complete record. Geometry explains a conflict between two uses of the same wave energy. It does not explain how light acquires a universal unit of action, why matter can retain it, or whether the [boundary representation](what-a-boundary-predicts.md) has a physical role. A minimum distance in the space of possible histories supplies none of those assumptions.

The next question is whether measuring spent energy, outgoing light and changes in storage can close the budget without assuming a calibrated photon source.
