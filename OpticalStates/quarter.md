# 37P · Turn the wave a quarter cycle

[Proof](quarter-proof.md) · [What to measure](quarter-check.md) · [Prior work and protocol](quarter-protocol.md) · [One pulse](chain.md)

Imagine a meter that lights up for one particular payment. Send a faint wave and slowly turn down its strength. The meter usually stays quiet. Of the rare times it responds at all, does it almost always report that one payment?

Try the same test after shifting the wave a quarter cycle. This exchanges the cosine and sine components of a tone. It leaves the wave energy unchanged. It does not turn the direction of polarization.

**If the answer tends to yes for both phases, we can identify a special reference for the payment.** There is an important price. We have to be able to prepare something that passes this same test with certainty, and its comparisons with the waves must fit in the same probability geometry. The result tells us about that preparation if it exists.

![One-phase false match and the tradeoff in faint-probe precision](quarter.png)

## Why two?

Picture two perpendicular arrows, one for each way the meter can first respond to the faint wave. The [Gaussian rule for comparing time histories](clock.md) fixes their lengths. Their average is exactly one unit long. The reference itself has unit length. Passing both weak tests makes its projection on that average exactly one. There is no length left for a hidden part. One of the arrows alone would be too long for that argument.

Repeat the construction for another signal shape. The match between the two references is the **squared overlap of the two wave shapes**. We can now calculate how often a prepared reference aimed down two paths passes a test matched to the first path.

* A wave shape with amplitudes $\sqrt{.7}$ and $\sqrt{.3}$ gives 70% and 30% for these two matched outputs. When the outputs are disjoint exact reports, those probabilities add to one, leaving no room for a blank, split or other amount.
* Recombine equal-phase paths at a balanced analyzer. The probability at the sum port becomes $(\sqrt{.7}+\sqrt{.3})^2/2$, about 95.83%. Reverse one path and it drops to 4.17%. The sum of intensities alone would miss this change.

The usual single-photon calculation gives both answers immediately from a state vector. The geometric calculation explains what evidence about the reference could justify using that vector. The “unit” in the arrow argument is a probability-space length. It has no units of energy.

## A wave is still a different preparation

At strength one the ordinary wave has probability only $1/e$ of producing a single payment under the [subdivision law](joint.md). That is also the probability of producing nothing. A reference selected or prepared before the analyzer must be identified independently. Choosing just the launches that gave a desired result after the analyzer cannot make this source.

With [an additional assumption about adding independent readings](symbol.md), the two phases can be tested at strength one instead of in the faint limit. A detector that sees just one quadrature then passes the entire first test and completely fails the second. Without the addition rule, even both phases at a single brightness can mislead us. The finite-precision calculation gives a way to state how much uncertainty remains.

**What is still open?** The geometry fixes a transition probability between supplied preparations. The existence of an exact one-payment source, the physical action corresponding to its label and the occurrence of one irreversible record need further physics.
