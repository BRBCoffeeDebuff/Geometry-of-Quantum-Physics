# 48R · Every timestamp at one exit can miss a difference

[Earlier recovery](parityfour.md) · [Protocol](fullclock-protocol.md) · [Proof](fullclock-proof.md) · [Checks and proposed experiment](fullclock-check.md)

What if our clock keeps every arrival? With one internal state for the photons and a known maximum number, a sufficiently complete phase scan then tells us the incoming number distribution. It is tempting to treat the internal state as an incidental detail.

**Two unobserved polarizations undo that conclusion.** Take three possible input times. The delay adds a fourth possible exit time. Use pulses with at most four photons. There are 70 possible lists of arrivals at one exit, counting repeats and silence. Two sources give exactly the same probability for every list at every phase setting. Source A never sends one photon alone. Source B does so on **13⅓%** of launches.

![The two preparations agree on every one-exit record but give different joint totals](fullclock.png)

The trick uses ordinary pairs. When two adjacent parts of a pulse reach the same time, photons with like polarizations can exchange roles in the wave amplitude. With orthogonal polarizations those alternatives leave different traces. A suitable mixture of these cases compensates exactly for a difference in the numbers sent. Each individual preparation is just a list of occupations in two polarizations.

Move the counter to the other exit and the ambiguity persists. Even two counters used on separate runs will miss it. **Record both exits on the same run**, however, and their sum counts all the incoming photons before loss. At 90% efficiency the chance of exactly one combined count becomes 6.852% versus 15.60%. A [310-launch comparison](fullclock-check.md) could resolve these particular sources under a demanding calibration budget.

This example is about a specific kind of boundary record. An intensity movie with every photon time can miss information that still resides in the outgoing fields. Keeping the waves for later interference, resolving polarization or monitoring both exits are different physical measurements. An exact mathematical filling of boundary data does not guarantee that a detector saved the right data in the first place.
