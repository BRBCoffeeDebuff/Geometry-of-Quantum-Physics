# 37N · A detector that knows one amount

[Where this fits](chain.md) · [Proof and counterexamples](symbol-proof.md) · [Instrument and data](symbol-check.md) · [Prior work and frozen choices](symbol-protocol.md)

**One exact reading can constrain all the others.** The argument needs a strong link between a measured reading and wave comparisons. It works on ordinary waves alone.

Imagine breaking the incoming wave into two equal beams. Add the two independent readings. Require that their sum have the same distribution as a direct reading. Repeat. Suppose there are no negative readings and a pulse with strength $t$ gives a blank with probability $e^{-t}$. Its strength can be read from the [distance between its time history and silence](clock.md) after a calibration.

The many faint pieces act statistically like a Poisson number of positive additions. Each addition could still have a different size. Now picture adding these amounts one by one on a ruler. **You can land on the same exact mark at most once.** The probabilities of hitting it on the first, second, third or any later addition must sum to at most one. This is a way to calculate the law. We did not see any intermediate events.

At strength one the chance of just one addition is about 36.79%. Two additions are half as likely. Three are one sixth as likely. So if an exact amount occurs 36.79% of the time, it must be paid on every single addition. If adding two half units were necessary, the chance would be only 18.39% at this strength. A phase-independent analytic response at zero ties this conclusion to other waves. The proof explains where that assumption comes from and how to defeat it.

![Probability of one unit for three different increments and the effect of finite resolution](symbol.png)

## What the geometry can supply

Suppose the probability of that one amount is itself a comparison with a reference that fits completely in the space traced out by the waves. Require the same sensitivity to every phase. Then the **sum of squares** of the hitting probabilities equals one. Together with the ruler argument, this forces exactly one certain hit. If it takes $k$ additions to reach the mark $d$, every addition must be $d/k$. The mark might be the second rung. Measuring its probability at strength one can distinguish the first rung.

The strong step is assuming we have such a reference. Having only an indicator lamp for the given reading does not supply it. We can replace this premise by a probability equal to the upper limit at strength one plus a regularity condition. Neither route derives the scale from the shape of the wave.

**Try to break it.** Let the increments range continuously from .98 to 1.02. A window from .95 to 1.05 now gives exactly the ideal single-increment curve for every strength. No reading in this window has any positive probability of occurring at its exact numerical value. Resolving a symbol and resolving the physical energy are different experiments.

Ordinary coherent-state photon counting gives the fixed-step distribution directly. Classical Poisson arrivals with identical increments give the same distribution. The geometry helps isolate what one reference must do. It has supplied neither a reason for individual events to happen nor a difference from quantum mechanics.
