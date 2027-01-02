# 58G · Can the pulse carry the choice in its arrival time?

[Proof](sixdelays-proof.md) · [Checks](sixdelays-check.md) · [Literature and protocol](sixdelays-protocol.md)

Keep the waveform fixed and choose one of six delays spaced by a time $\tau$. Ask for a different pair of meters to get a whole unit at each delay. The total is two. This could explain the six shapes in the [hidden-mode example](returnmodes.md) with a single pulse and a clock.

**First try ordinary stationary optics.** Sending the pulse later just moves every output later. Integrate the full wave and nothing changes. Any device that reads the delay must have access to a time reference, such as a driven switch. Its work is extra.

Now allow a fixed sorter with a clock. Impose that no meter can ever take more than half the incident action. To give one whole unit a meter then has to be at its maximum. To receive nothing it has to be at its minimum. Two pulse shapes that do these opposite things at even one meter must be orthogonal, meaning that their complex overlap vanishes. All six shapes therefore function as a perfect six-position clock.

![A lower curve touches the frequency cost at the six optimal tones. A four-tone example works if the output cap is dropped.](sixdelays.png)

The cheapest clock gives equal weight to six equally spaced frequencies. The mean frequency above the lower edge must be at least **5/12 of a cycle per delay step**. At one nanosecond that is 416.7 MHz above the edge. A finite-energy traveling pulse can approach this number with six narrow bands. Allow an output to take more than half for other inputs and four tones already work with a mean of 250 MHz.

This is a use of the [time surface](../ActionScale/boundary.md). It gives a way to weight the colors of light by action. Ordinary Fourier analysis gives the same calculation. Neither method chooses which delays occur, singles out a universal action or pays for the clock.
