# Why one extra reading matters

[Proof](clockbits-proof.md) · [Checks](clockbits-check.md) · [Literature and protocol](clockbits-protocol.md)

Two times are possible. How many different readings should the clock be allowed to save before it learns which two?

If it saves only one bit, somewhere around the dial the two possible readings have to trade places. A clock with finite energy cannot make that switch instantly. There is a small region of confusion, and the best average error falls like the reciprocal of the energy.

Give the clock a **third** possible reading. It can divide the dial into three equal pieces. Each piece is now narrower than the separation between the two candidates. A small uncertainty around the edge of a piece need cause no mistake at all. At high energy this changes the achievable error from an inverse law to an exponential law.

![Receivers with one, two and three saved readings, and the rates permitted by larger memories](clockbits.png)

At half a level spacing of mean energy, a 256-value readout already achieves about **10.4455%** error. The [ideal limit](clocktest.md) is extremely close. One byte of memory can be enough for this particular level of performance. This says nothing about the physical energy required to write a byte or the nature of one detector click.
