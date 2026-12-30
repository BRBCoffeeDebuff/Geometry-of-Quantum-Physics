# 45Q · Does it matter where the entanglement is?

[Plan](../RESEARCH_PLAN.md) · [Prior work and protocol](quantumready-protocol.md) · [Proof](quantumready-proof.md) · [Checks and experiment](quantumready-check.md)

Suppose two counters are so well coordinated that they can share a quantum state before the light arrives. Can they make two separate incoming waves look like one indivisible photon?

Here is a case where the answer is **no**. Use the [same three settings](halfway.md). Send the whole pulse left, send it right, or split it equally. At each station the full pulse and the half-power pulse must be quite similar. Use a squared overlap of .75 and assume the two incoming waves at balance are a product. The receivers get no other clue to the setting and cannot communicate.

If each full-power reading is positive 80% of the time, the two counters must report together on **at least 8.625%** of balanced launches. They can achieve this limit with one ordinary shared coin. Even entangled detectors cannot lower it. A split single photon with loss alone gives zero at the same full rates. Its two arms form a joint state outside the product assumption.

![The proved interval lies on the classical bound. In a two-state example optimizing over every joint memory state, rotating the two readouts away from the optimum lowers the score.](quantumready.png)

## Why the location matters

Think of tuning a receiver so it never answers a particular wave. Any response to a second wave must then come from the part distinguishable from the first. If the waves overlap by .75 in squared amplitude, that leaves only .25. With zero doubles the memories must lie entirely in combinations where at least one side is silent on the half wave. The two full probabilities then sum to at most $1+.25=1.25$. This argument works even for a superposition of the two ways to be silent.

The harder part is allowing occasional doubles. We bound what each full reading can be using the other station's possible sensitivities to half light. These two sensitivities can be compared because they belong to different stations. No list of predetermined detector answers is needed. The [integer check](quantumready_certificate.py) verifies a whole interval of limits, shown in green.

**Try breaking it.** Give each receiver the setting label. Both can answer yes whenever their input is full and no whenever it is half. There is no longer a restriction from the similarity of the waves alone. Check for stray light, electrical pickup, timing differences and control messages before attributing a discrepancy to physics.

The drawing of a light history supplies a useful distance. Turning that distance into an input overlap still requires a source model and a scale of action. This result uses ordinary quantum measurement theory. It neither derives that theory nor explains an individual click.
