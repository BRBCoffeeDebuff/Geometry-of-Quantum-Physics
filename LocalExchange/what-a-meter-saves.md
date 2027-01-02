# Can a detector save yesterday’s light?

[One pulse](../ONE_PULSE.md) · [Plan and next test](../RESEARCH_PLAN.md) · [Previous guide](what-the-wave-can-pay.md) · [Research record](README.md#research-record)

Imagine two lamps, each receiving half a unit of energy on every pulse. One lamp starts with half a unit saved. It spends a full unit on the first flash. The other saves its half. On the next flash the second lamp can spend a full unit.

Choose the first spender at random. Examine any particular flash and you see precisely what you might expect from one photon at a balanced splitter. One lamp flashes. Each is equally likely. **Watch the next flash and you know which lamp will win.**

[The earlier storage calculation](../Absorption/balance.md) already contains this example. Applying it to our newer [two-delay experiment](sixaxes.md) taught us that its single-pulse energy comparison could fail indefinitely. The missing resource was a small stock of energy at each receiver.

## The shortest experiment we found for two unrestricted polarizations

Take a pulse with horizontal polarization. Place a polarizing splitter at either of two tilts, 30 degrees clockwise or 30 degrees counterclockwise. Choose anew after each pulse is on its way. Keep the two physical meters fixed.

![The mean of the two transmission curves peaks where they agree. The second panel plots the chance that the running score reaches 54.](twotilts.png)

Both tilts send three quarters of a horizontal wave's energy to the left. To get more to the left on one tilt, rotate the wave toward it. Now the other tilt gives less. The **average** goes down. The orange curve in the first picture shows the price of a more variable split.

Keep a running total of the energy paid on the left minus three times the energy paid on the right. Use one photon at the chosen frequency as the energy unit.

| What arrives | Left | Right | Change in running total |
|---|---:|---:|---:|
| Horizontal wave of unit energy | .75 | .25 | 0 |
| Whole payment on the left | 1 | 0 | +1 |
| Whole payment on the right | 0 | 1 | −3 |

One photon has probabilities .75 and .25 for those last two rows. In both descriptions the average change is zero. With whole payments the running total can wander far from zero. A clever wave source can vary the polarization to make its total wander too. The curve tells us how far it can reasonably climb.

Give each receiver a store holding up to one unit. Allow the source to remember the entire past and send arbitrarily bright pulses. Budget 1.024 units per block for all other unaccounted energy flows and errors together. Count a success if the running total reaches 54 at some point in 1,024 launches. An invalid reading or a combined payment above two on any launch makes the whole block a failure. Include quiet launches.

| Model under those conditions | Chance of a successful block |
|---|---:|
| Continuous wave supplying the two meters | At most 4.45% |
| Ideal horizontal single photon | 32.71% |

[The two-angle argument](twotilts.md) uses a squared projection and one probability bound. [An independent arithmetic check](checks/tilt_bound.py) counts possible histories with integers. For the proposed rule of at least 11 successful blocks out of 64, the chance of mistakenly excluding that wave model is below .012% if all its premises hold. The ideal photon model passes the threshold with probability above 99.83%. These numbers come from mathematics and simulation.

**What must a laboratory actually measure?** Net energy delivered to two separately calibrated receivers, including a budget for heat, other power, memory and recovery. An avalanche might use the arriving signal merely to release energy from a battery. Counting that release as energy from the wave could make the comparison meaningless. A second major failure is leaking the upcoming tilt to the source.

Conventional optics is shorter here. For the wave, square the cosine of 30 degrees. For a photon, use that same number as a probability and follow a random walk. The extra reasoning earns its place by showing what an adaptive field and a receiver with memory could imitate. An ordinary indivisible particle with the same random routing could imitate the ideal result too.

## Did it all arrive in one place?

A high running total alone leaves this open. For this question use a separate instrument.

![Column and row differences formed from the same four meters](pairroute.png)

Send both candidate paths together to the top or bottom row by a random switch. A second switch exchanges their left and right positions at random. The two changes must be made after the proposed path energies have been fixed.

* The row receives everything. Subtracting a reference unit in the selected row tests whether the **total amount** varied.
* The columns receive the two shares. A nearly equal split barely moves the difference. A one-sided delivery moves it as far as the entire amount.

[The four-meter calculation](twoerrors.md) bounds both errors even when the meters carry energy between launches. It asks for much more data. It cannot exclude a tiny split on every launch. [The earlier version](pairroute.md) also exposes why deleting overflow trials is dangerous. A source can deliberately overload the apparatus just when its previous results look unfavorable.

## Is the amount the same for every color?

For this purpose divide the energy by the angular frequency. This quantity has units of action. A pulse can have the same action at twice the frequency if it carries twice the energy.

We tried two directions of inference.

**How close could it be to constant?** Use the past measurements to predict the next pulse, then randomly send it to one of two meters. In the ideal [two-color simulation](oneslope.md), the signed errors put an upper limit of 4.913% on the relative spread in action around its measured mean. No value for that mean was supplied to the estimator. A continuous wave prepared with those energies works just as well.

**How could we rule out a constant?** The orange curve below mimics the same action at the first and last colors. At the middle test color it gives 30% more.

![Frequency and action in a model that repeats every octave](oneslope.png)

A meter can hide the discrepancy when colors alternate. Group the colors instead. With the particular proposed energy and error bounds, just 15 pulses at the first frequency followed by 13 at the intermediate one ensure [different ranges of possible readings](twobatches.md) for the two hypotheses. A larger reservoir, detector bias or missed energy can destroy that guarantee. Group averages cannot show that every pulse in a group carried the same amount.

## Where this leaves a geometric explanation

The [minimum surface for a time history](../ActionScale/boundary.md) and [one optical delay](onepath.md) point to the same integrated action under different assumptions. The polarization picture explains why maximizing the mean removes fluctuations for a continuous wave. These are two useful geometries. A boundary drawing can encode a history, but we have not derived a physical holographic storage law, a new spacetime direction or a shortest path that decides the destination of each photon.

There is still a missing step between a length assigned to a whole wave and a **single recorded event**. The experiments above test consequences of possible answers. No measured departure from quantum mechanics has been established. The next question brings the clock back in. If an event carries a very precise energy, how much interference can remain in the times at which the meter reports it?
