# The same light and the same lamp can hide different deposits

[Plan](../RESEARCH_PLAN.md) · [Prior work and comparison](splitloss-protocol.md) · [Proof](splitloss-proof.md) · [Instrument and data](splitloss-check.md)

Imagine an absorber on a support. An incoming excitation can pass through, stay in the absorber or escape as heat into the support. The lamp lights whenever the excitation leaves the optical beam. Two laboratories agree on the incoming pulse, the lamp and every possible measurement on the outgoing light. Do they have to agree on how hot the absorber gets?

**No.** Consider two ideal instruments with no work added during capture. Each transmits 30% of incident single excitations. In one device the absorber keeps a fifth of the losses. In the other it keeps four fifths.

| Per 100 launches on average | First device | Second device |
|---|---:|---:|
| Excitation emerges | 30 | 30 |
| Lamp lights | 70 | 70 |
| Meter gains one excitation | 14 | 56 |
| Support gains one excitation | 56 | 14 |

The last two rows partition the lamp events. They do not add extra input energy. The distinction is observable with an independent energy sensor on the named meter.

![Identical lamp and exit rates despite differing deposition. On three-excitation inputs even the distribution of local gains changes.](splitloss.png)

This is more than a coincidence of rates. Rotating the two inaccessible paths into each other **after** light has left preserves all the accessible information, even interference with a reference prepared alongside the input. The calculation allows the lamp to tell us about the total loss. If a lamp has already been independently calibrated to indicate energy in the meter alone, that calibration supplies precisely the extra information.

## What survives

With a closed energy account, a known incoming energy and a measured outgoing energy, conservation fixes the **total** left inside. For an input with several possible energies, complete characterization of the optical process can still fix the distribution of transfers under the assumptions in the proof. An unobserved division of that energy between two bodies remains free.

The geometry is a rotation in the space of possible exits. An ordinary classical wave splitter already explains the mean fractions. Conventional quantum optics predicts the whole counting distribution once an excitation scale is supplied. Neither explanation derives that scale. A clock tracing just the exterior wave cannot tell which interior body gained the energy.

[106 launches](splitloss-check.md) would separate these two designs under the stated calibration bounds. The detector is a model and the test is prospective. No measurements were taken.
