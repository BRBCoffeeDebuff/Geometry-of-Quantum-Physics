# 39Y · When does a signal favor a photon?

[First inverse](undo.md) · [Comparison and literature](alarms-protocol.md) · [Proof](alarms-proof.md) · [Checks and lab test](alarms-check.md)

**We can fix the false-alarm failure without giving up the leading success rate.** The first instrument undid the same change on a list of wave patterns. It treated all directions outside that list alike. A blank line samples those directions very unevenly. Take that unevenness seriously when choosing the operation, and it can signal much less often on blanks.

Here is the limit. Send the same number of blank and one-photon pulses. Only the same two phase components as in [39W](twoaxis.md) are accessible. Demand that after a signal on a photon trial, the chance that any light remains gets arbitrarily small. Let $r$ be the oriented area of the two components divided by the product of their vacuum standard deviations, choosing the positive direction. The smallest limiting ratio of blank signals to photon signals is

$$
\sqrt{\frac{1+r^{-2}}{2}}-1 .
$$

For the cubic pulse the answer is **0.0707242**, about one blank signal per 14.14 photon signals. This is a ratio of two rates. With equal prior odds, the best limiting probability that a signal came from the photon input is about 93.4%. If only one launch in a hundred carries a photon, that probability drops to about 12.5%. Even a very clean outgoing line cannot tell us by itself which input we had.

![Minimum limiting blank ratio versus normalized area and a comparison of the original and revised filters](alarms.png)

## One comparison that can fail

Handle four oscillator levels. The operation changes only how the apparatus acts on a direction left unspecified by reversal of those levels. All the following numbers are [calculated](alarms-data.csv).

|Expected per 10,000 launches of each type|Original inverse|Revised inverse|
|---|---:|---:|
|Signals on photon trials|4,841.76|4,841.77|
|Signals on blank trials|1,594.49|342.41|
|Photon trials with a signal and outgoing light|0.395|0.404|

The last row gets slightly worse. A test on blanks can distinguish the filters much more easily than an attempt to resolve those last two numbers. At sixteen levels the old inverse signals more on blanks than on photons. The revised one signals on 0.93% of blanks and 13.16% of photons. Both have vanishing success in the limit of perfect removal. The revised filter reaches the smallest possible limiting ratio and keeps the best leading success law.

## Where the picture fails

If $r<1/\sqrt7$, any sequence driving the conditional remainder to zero eventually makes its signal evidence **for a blank**. At equality no positive discrimination advantage can persist in the limit. A more informative signal can still occur if we tolerate a larger remainder. The geometry here is a property of a particular pair of sampled components. Adding independent wave shapes changes the problem.

Two dimensionless performance limits now come from the same measured area. The proof uses the quantum vacuum, a one-photon input, a general quantum operation on a single canonical mode and a whole-field test. It does not give a physical implementation of that operation, the price paid to drive it, a universal packet of action or an explanation of why a single durable outcome occurs.
