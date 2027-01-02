# What can a shutter miss?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-counters-know.md) · [Research record](README.md#research-record) · [Replay](README.md#replay) · [Plan](../RESEARCH_PLAN.md)

**Two ordinary waves and two unusual receivers can reproduce every entry of a proposed photon experiment, even if we vary the brightness continuously with filters.** The explanation works for a specific set of analyzer directions. It loses much of its appeal when we count what it needs to know about the source and the receivers.

All the numbers below are model predictions. We have no laboratory data.

## Try the experiment in your head

A source sends light to Alice and Bob. Each has an analyzer with two outputs and one counter watching one of them. They choose one of three ways of mixing the light and watch either corresponding or opposite outputs. Mixers on the two sides use matching phase conventions. Keep every pulse, including those when neither counter fires.

Start by dimming the light to half on either or both sides. In the [previous example](what-the-counters-know.md) this broke a classical imitation. Could another classical model do better? Yes. [Thirteen types of pulse pairs](filters.md), with orientations randomized together, can reproduce all 48 settings for the weak source. That includes the silent trials.

Now use unequal filters. The ordinary quantum calculation for the same source with a mean of 0.08 pairs per matched mode gives these rates.

| Watched outputs | Alice transmits | Bob transmits | Expected coincidences per 100,000 pulses in that group |
|---|---:|---:|---:|
| Corresponding | 16% | 49% | 406.54 |
| Opposite | 100% | 49% | 172.65 |
| Opposite | 100% | 100% | 341.57 |

Take the first number, subtract the second and subtract half the third. About **63 extra coincidences per 100,000** remain. This is a weighted comparison of rates measured in separate groups.

If each local receiver responds to the integrated power and extra light cannot reduce its chance of firing, the classical wave model has a ceiling of zero. A pulse bright enough to fire the counter through a dark filter must also be bright enough in several other directions with the filter removed. [Counting those directions](angles-filter.md) proves the ceiling even if we know almost nothing about the counter's threshold.

## A receiver with a memory

Imagine three short flashes in a row. The first is dark in one particular output, the second in a different output and the third in yet another. A receiver demands some light in **every** interval. Any of those three outputs will fail. The opposite outputs can pass. Adding light still never hurts. Two patterns that fail separately can pass when mixed, because each fills the other's dark interval.

By changing the relative polarization of the flashes and randomizing the pulse energies, [one such receiver at each end](profiles.md) can match every probability in the twelve original analyzer settings, including arbitrary constant dimming on either side. The model is fixed before the settings are chosen. It does not cover general pairs of independently rotated analyzers, time-resolved detection or measurements of the light left over.

What if Alice blocks the middle flash? In this particular model her counter should fall to its dark rate of **0.01%**. A conventional single-mode source and integrating photon counter predict **4.10%**. That distinction is large.

![Blocking the middle third of a pulse can remove an entire detector input or take equally from all three](shutters.png)

Now imagine nine shorter flashes. Label them 1, 2, 3, 1, 2, 3, 1, 2, 3. Add up the light with each label before taking the smallest of the three totals. Blocking the middle third now removes a third from every label.

[An equal-division theorem](shutters.md) makes this work for any fixed finite list of ordinary intensity shutters. A different list can require a different partition of time. A source built for a particular list can fail when we try a new shutter. Making the partition finer also costs timing precision and bandwidth.

## What can we check independently?

- **Polarization during a pulse.** At the ideal analyzer settings a classical model of this kind needs a change of at least 3.35° at Alice or 2.30° at Bob on at least 0.126% of pulses to support the predicted excess. These are [angles on the polarization sphere](motion.md), rounded for illustration. A faint part of the pulse can carry the change.
- **Energy and sensitivity together.** A filter can measure how much energy falls outside one expected pulse shape. If we can also bound how much an extra unit of energy changes the chance of firing, we get a [quantitative error allowance](leakage.md). The sensitivity bound must work even on a background close to triggering the receiver. Establishing it is demanding. Merely finding that stray light is weak cannot close the gap.

## Where this leaves a geometric explanation

The [geometry of possible time histories](../OpticalStates/distance-and-delay.md) lets us compare two light pulses. Here the receiver discards almost the entire history when it reports one bit. Several very different histories can give that same bit. A rule for selecting the shortest history would still need to explain which features the receiver keeps.

This matters to the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). Reconstructing the interior from boundary measurements requires knowing which boundary quantities the apparatus preserves. The example identifies information lost by one restricted optical record. A full boundary field would be a different input. This is no evidence for an extra time dimension or a claim about gravitational holography.

**Which account is simpler?** Given the measured modes and analyzer settings, the conventional calculation uses one brightness, two efficiencies, two dark rates and one transmitted fraction per arm. The time-dependent imitation imports the same pair statistics, adds local random scales and three timed polarization patterns per side, and requires the receivers to know the partition. The quantum calculation wins this comparison. Geometry explains why the three-rate test works and where it fails. The origin of a single detector record and a universal unit of action both remain open.
