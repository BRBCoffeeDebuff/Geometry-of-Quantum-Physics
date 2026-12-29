# 39R · The energy a measurement sends back

[One signal](one-signal.md) · [Screen and fixed comparison](effort-protocol.md) · [Proof](effort-proof.md) · [Limits and calculation](effort-bounds.md) · [Experimental check](effort-check.md)

**To read the pulse more precisely, the pointer has to disturb the field more.** How much more depends strongly on when we start listening and how many signals the source prepares.

The [previous calculation](gatecost.md) used an ideal measuring device. Put a small movable pointer at the end of a transmission line instead. The incoming field moves the pointer. The pointer also makes a wave of its own. Reducing the pointer's initial position uncertainty makes its momentum fluctuate more, increasing the energy of that unwanted wave even when the incident signal is blank.

Use the same known signal shape, a reversal halfway through the pulse. Set the required precision to the Gaussian reading used to guarantee the previous controller's accuracy. Count energy in units of $\hbar/\tau$, where $\tau$ is the pulse duration.

| Signals | How soon the pointer starts | Mean energy requirement on a blank |
|---:|---|---:|
| 15 | At the start | 2,010 to 2,044 |
| 16 | At the start | 37.9 to 38.1 |
| 20 | At the start | 6.50 to 6.57 |
| 15 | A quarter of a duration early | 11.50 to 11.63 |
| 15 | Four durations early | 4.60 to 4.70 |

![At a fixed measurement precision, the energy requirement falls sharply when a signal is added or the detector starts early.](effort.png)

## Why does one more signal help so much?

At fifteen, even the perfect timed measurement only just beats our chosen precision. We have very little room for pointer noise. At sixteen there is enough room to reduce the energy requirement by a factor exceeding fifty. Starting earlier also helps because the vacuum fluctuations then carry information about the background during the measurement.

For context, one full-strength signal has mean energy $\pi/\log2\approx4.53$ in these units. Adding one signal still costs much less here than operating the more precise meter. Preparing the sources, maintaining the reference, suspending the pointer's motion, switching and keeping the final record may all cost extra. The table counts only the measured field energy added by this interaction.

## What the geometry buys us

To find the best weight, take the cost of filling in the time sheet and **add a cost for how fast the weight changes along its boundary**. This changes the best curve. Even several correlated probes with an arbitrary joint measurement cannot beat one suitably prepared Gaussian pointer at the same energy in this model. Other interactions or access to the outgoing wave change the problem.

The table fixes a precision that is **sufficient** for the controller. A different way of choosing a reply might work with a less precise reading. The large numbers would be misleading if presented as a universal cost of obtaining the desired return. [The direct test](replycost.md) finds a much cheaper way to satisfy the controller.

This calculation assumes quantum uncertainty and a conventional field vacuum. The apparatus supplies the energy. There is still no derivation of a single outcome or a universal increment of action from the shape of the wave.
