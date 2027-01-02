# Does the quickest wave always pay the same amount?

[Research record](README.md) · [Replay](README.md#replay) · [One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Earlier work on keeping a date](../OpticalStates/what-a-date-costs.md)

**No. The fastest wave can tell us which range of energies the receiver reaches and when it gets there. Two equally fast devices can still give different readings inside that range.**

Imagine a source beside an empty receiver. A single direct transition can raise the receiver by at most one unit. To get strictly above one it takes at least two transitions. In a wave these alternatives can interfere. They are not two observed jumps. Watching the receiver continuously could change the experiment, so we stop a fresh launch each time we measure.

## Two devices that finish together

Start both with the same source energy. Give both the same range of frequencies. In one device the second connection feeds a single level. In the other it branches toward a lower and a higher level.

![The line and the fork match throughout the charge yet pay differently](fork.png)

Both reach the upper band with certainty in the shortest allowed time. The average stored energy, the power and every complex overlap along the history agree. The first receiver always reads 1.625 units. The second reads 1.25 or 2 with equal chance. Checking the energy on individual launches separates them immediately.

The [counterexample](fork.md) and the [speed proof](fastest.md) together rule out one attractive explanation. Even if nature always finished the crossing as quickly as possible under these constraints, we would still need a rule for how the source connects to the receiver. A hidden branch can change the amount without changing the speed.

## What the geometry of time gives us

Draw the initial wave and its first change in time. Together they span a plane in wave space. Neither direction can already contain energy above one step. At a later time, find the point in the plane closest to the new wave. Only the part left over can reach the upper band. Its squared length is a probability ceiling under the ordinary wave measurement rule.

This is a precise use of **distance minimization in time space**. We minimize a mismatch between possible wave histories. The proof does not make light search through time or take a shorter path across space. The [underlying projection argument](reach-protocol.md) is established mathematics. In this setting we can [build one contact](reach.md) that reaches the limit for every time and threshold.

There are two different optimization questions.

| What is being optimized? | What follows? | What remains free? |
|---|---|---|
| Largest mean energy for a given complex wave history | [An exact optimum forces evenly spaced energies](alignment.md) on all occupied derivative directions when the source budget does not clip them. | The externally supplied step size, how many steps the run pays and why this optimum should be reached. |
| Earliest complete crossing for a fixed frequency range | [A rotation fixes the probabilities in successive energy bands](fastest.md) at every time. | The energy inside each band, even if the average power is known. |

Angles alone lose information. In [one three-frequency example](angles.md) all distances between pairs of times agree, but an interference comparison around a triangle of times distinguishes the histories. Even knowing all complex overlaps leaves the two devices pictured above indistinguishable until we check their individual energies.

## The most useful next measurement

At half the earliest full crossing time for two steps, the chance of exceeding one step is **at most 25%**. This remains true for receivers that never finish. [One short proof](early.md) subtracts a straight line from a rotating phase. It gives a test that allows direct leakage, timing error and missed results. With the example calibration there, 1,484 definite crossings in 5,000 launches would challenge the assumed contact.

At three steps the earliest finisher can trail another device by [2.26 percentage points at the chosen stop](race.md). So even the words “fastest transfer” need a specified measurement. An optical mode array could test these curves as intensity fractions. A single-shot energy experiment needs a receiver with independently resolved levels and fresh preparations. Neither simulation is a photon-counting experiment.

## Is the account simpler?

For a specified finite contact, standard quantum theory uses the generator, launch and energy projectors. Propagate once, project, square. It is shorter than reconstructing a wave geometry first. Both descriptions assume the same unitary dynamics and probability rule.

For unknown contacts the geometric calculation saves work. With an empty launch, autonomous evolution, no direct link past the threshold and a calibrated frequency range, [60F](early.md) uses only the scalar $Wt$ to bound one tail. Here $W$ is an angular frequency width and $t$ is elapsed time. The step $\Delta$ sets the second calibration, the energy threshold. No coupling fit or hidden winner enters. With the entire complex return instead of just a width we can bound every tail, at the cost of reconstructing a spectral measure. For $d$ frequencies this generally requires $d-1$ independent weights and $d-1$ frequency differences after removing the common shift.

A boundary recording of the wave could supply overlap data. Two contacts identical on all those data still differ in their deposits. Any holographic explanation of individual receipts must specify what additional boundary observation represents the local energy measurement. This example addresses that limited data set. It makes no claim against holographic dualities in general.

## What is still missing

One step here is a calibrated maximum energy difference. It is unrelated by assumption to the optical carrier frequency. The measured bandwidth is a spread of evolution rates. Substituting one of those rates into a photon energy formula would put the desired action scale in by hand. We have no derivation of a universal action, one irreversible choice of detector, or a new prediction beyond standard dynamics.

[The next guide, 60H–60O](what-the-mixer-sees.md), asks how to connect the source frequency and the receiver's allowed exchanges. Start from the negative results on [resonance](../WaveHistory/resonance.md), [energy conversion](../Fields/energy.md), [recoil](../Retention/recoil.md), [matched contacts](../RayGeometry/exchange.md) and [a stipulated light debit](../OpticalStates/debit.md). The first test is whether the two fastest devices can be made indistinguishable also under the same independently measured source oscillation and contact response. Record which premise actually removes the fork, if any.
