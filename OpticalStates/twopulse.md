# 53S · Two apparently identical pulses can share a secret

[Proof](twopulse-proof.md) · [Checks](twopulse-check.md) · [Literature and protocol](twopulse-protocol.md)

Send one photon into each input of a balanced splitter and look for one photon in each exit. If the two incoming states are identical and pure, those two ways of getting separate exits cancel. If the pulses are prepared independently in a mixture of colours, sometimes they separate.

For the [nine-colour example](gateclock.md), fresh drives each starting at a definite energy give **4.99%** separate exits. Reuse the same drive twice and that becomes **zero**. The individual outgoing states are identical across the two experiments. Even a perfect measurement of one pulse cannot tell which experiment ran.

![Minimum coincidence rates for independent copies fall as the clock grows. With a shared drive a zero appears even with just one initially occupied energy.](twopulse.png)

The difference is in what the drive remembers. Separate drives can distinguish which pulse gained a given amount. One shared drive that records only the **sum** cannot. Switching the two photons leaves its record unchanged.

There is a simple calculation for independent copies of this particular spectrum. Group neighboring colours into packets no wider than the available clock. Add the intensities within each packet and square the totals. The largest sum gives the best attainable purity. The proof allows arbitrary overlaps inside the quantum apparatus. No overlap beats that simple grouping here.

This avoids a timing measurement but still needs single photons, matched modes and a reason to trust independence. It assumes the quantum exchange law.
