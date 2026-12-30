# When interference disappears, who has the record?

[Plan](../RESEARCH_PLAN.md) · [Literature](warmstrip-protocol.md) · [Proof](warmstrip-proof.md) · [Tests](warmstrip-check.md)

Light from a transmitter can carry information about a particle's path. Suppose the transmitter starts with a noisy, warm field. One path adds a small wave and the other subtracts it. The field was already fluctuating, so it can be hard to tell which happened. Those same fluctuations can strongly disturb the phase between the paths.

**In the example below only 1.6% of the fringe contrast survives. Yet even the best possible measurement of the outgoing field alone must guess the path incorrectly on at least 15% of equally likely trials.** A specific measurement of the field's signed amplitude gets about 79% of the guesses right. The assumption here is a thermal field with no access to the system that prepared it.

![Warming a field lowers visibility while bringing two displaced field states closer. Distinct waves optimize these effects.](warmstrip.png)

## The geometry behind the difference

Draw a pulse history along one edge of a strip. As in the [earlier surface construction](../ActionScale/boundary.md), plot the accumulated wave and find the smoothest extension into the strip. Temperature sets its width.

* To calculate how much interference is lost, **hold the other edge at zero**.
* To calculate how well the field itself can carry a record, **let the other edge move freely**.

The first surface must generally work harder. At zero temperature the far edge recedes to infinity and both calculations agree. At any positive temperature the [optimal wave shapes differ](warmstrip-proof.md) for every finite duration with the stated balance constraints. The figure on the right uses a hotter field to make the difference clear.

Keeping a perfect quantum partner of the original field changes what we could read. Together the partner and field can carry the information missing from the field alone. Tracing out that partner changes the question. The strip is a way to compute both costs with the same geometry. It does not by itself supply the physical partner, explain the temperature or create a particular detector outcome.

## Why this matters

If the interaction just shifts thermal light, a very long and weak signal can destroy interference while writing almost nothing readable. The phase disturbance and an accessible record need separate tests. The next question is how much energy an environment would need to leave **several** readable copies of the same answer.
