# 40B · Can two linear probes remove the photon?

[The ideal instruction](budgetline.md) · [Prior results and comparison](drive-protocol.md) · [Proof](drive-proof.md) · [Calculations and proposed test](drive-check.md)

**They can implement the removal rule, with a substantial loss of success.** The earlier calculation gave the apparatus an instruction to check a particular oscillator, signal only on its first excited level and leave that oscillator in its ground state. Here we try to build the instruction from the linear probes we already have.

Draw a point on a plane. Its two coordinates are the momenta of the probes. Each possible point gives a different push to the wave. If we read the probes in the right joint state, all the possible pushes contribute **amplitudes** to one result. Their relative phases decide what cancels. The angle selects changes by one level. The distribution of distances from the origin decides which starting levels survive.

![Responses to different oscillator levels and joint success on the fixed photon](drive.png)

## A distinction that matters

* To implement **the entire rule**, all levels above one must cancel. One interaction can signal at most 15.92% of the time on level one. A suitable distribution of pushes reaches the exact limit $1/(2\pi)$.
* To remove a **known single excitation**, we can let the meter respond to other levels as well. Concentrating the pushes near a circle brings the probability close to $1/e$, or 36.79%. Test it on level two and it sometimes signals. So it fails the first assignment.

The pulse experiment is harder. A photon in the incoming wave does not guarantee one excitation in the short stretch of light the probes measure. Even the empty line has fluctuations in the sampled oscillator. Keep the smooth 40A sampling waves fixed at exponent 1/2 and the design blank budget of one in 10,000.

|Readout design|Signal and empty line per 100 photon launches|Signals per million blanks|Mean extra energy on the line|
|---|---:|---:|---:|
|Gaussian probes, exact rule up to scale|2.60|12.50|27.08|
|Best exact rule up to scale|3.31|15.91|40.62|
|Narrow ring of pushes|7.41|35.66|13.54|
|Previous ideal instruction|20.79|99.99|Unpriced|

These are [model predictions](drive-data.csv). Energy is in $\hbar/\tau$ for pulse duration $\tau$. The strongest bound derived here on **any** probe readout with this fixed pair is 7.68% after rounding upward, even before restricting the blank rate. A different choice of time weights changes this number.

## A signal is still a long way from a payment

Every probe implementation above sends extra energy into the wave on average, even on empty launches. Selecting an empty field after a signal cannot tell us where energy went in that trial. We have also assumed coherent preparation and selection of the probe states. The mathematical projection still needs a physical readout and record. The calculation explains a cost of one interaction within ordinary quantum mechanics. It gives no new action scale.

The comparison leaves part of the blank budget unused. The next useful test is to choose the wave shapes and the probe readout together.
