# 53Z · How far can four labels carry a wave?

[Proof](freshphase-proof.md) · [Checks](freshphase-check.md) · [Literature and protocol](freshphase-protocol.md)

Imagine ten people in a line. Each independently turns a dial to one of twelve clock positions. The last person must give a signed answer that agrees as well as possible with the cosine of the total turn, measured from a fixed reference.

Send light through the ten stations. Each turns the relative phase of two paths by the indicated angle. At the end recombine them and subtract the two intensities. With unit input, the difference equals the desired cosine. Multiply the answer by that cosine to score it. On average the wave scores **0.5**.

Now pass a card with just one of four possible marks between neighbors. Everyone may use a different strategy and they may agree on a random plan in advance. How well can they do?

![Four labels lose accuracy at each independent choice. The right side compares what comes out after ten settings.](freshphase.png)

**The exact maximum is 0.27743** at our chosen reference. A strategy that reaches it is simple. Add the incoming hour to your own hour on the clock. Round down to the start of a three-hour block. Pass on which block you got. The last person adds their own hour and reports a plus for hours zero through five and a minus for the others. Each rounding loses a little angular information. No clever code makes up that loss in this experiment.

A card with twelve possible marks can instead carry the exact sum around the dial and match the wave. Giving that larger card permission to answer only by the sign can even beat the wave on this one score. The comparison concerns what crosses each boundary. It does not distinguish a classical wave from a photon.

This improves on the [repeated delay](stepfringe.md) as a test of memory. The ten devices may all work differently. It also extends a [known one-bit experiment](freshphase-protocol.md). The result is conditional on how information travels between them. A wire carrying all the dial readings to the end would defeat the test.
