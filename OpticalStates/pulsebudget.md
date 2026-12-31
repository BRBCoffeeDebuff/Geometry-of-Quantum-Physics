# 45T · Can occasional bright flashes fool two counters?

[Plan](../RESEARCH_PLAN.md) · [Prior work](pulsebudget-protocol.md) · [Proof](pulsebudget-proof.md) · [Checks](pulsebudget-check.md)

Imagine that our source sends a different strength of light on every launch. Both counters can know the strength in advance. The choice of how to split the pulse is made independently. Each arm gets a [private random phase](separate.md). Would the counters find it easier to imitate the behavior of a split single photon?

**Yes, by a little in the worked example.** Set the available average action to 3.8 times the calibrated scale and require an average 80% full-power response. The previous minimum of 15.56% simultaneous reports at balance falls to **15.23%**. This allows every classical mixture of the specified coherent pulses, including rare very bright flashes.

The best example we found alternates between two fairly ordinary strengths. About 84% of launches have strength 3.687, with one counter set to require two excitations and the other three. The rest have strength 4.386 and both counters require three. Swap the two roles at random. No counter answers an empty input. This deliberately coordinated mechanism comes within two billionths in probability of the proved limit.

![A straight line touching two different parts of a score curve gives a bound for arbitrary mixtures. Refining a grid approaches the proved limit.](pulsebudget.png)

The idea is to draw a line above **every** score allowed at a single strength. Mixing any two points puts you on the straight segment between them, which is still below our line. Find two places where the score touches the line and a mixture of those strengths can be as good as any distribution.

There is an important practical detail. We only need to count strength up to 13 for the bound. Above that point the line is already higher than any physically possible score. A detector that saturates too early or sometimes misses bright pulses is still a problem. We must independently establish what it records.

A source that switches between two coherent pulse strengths could also betray itself in other data. We used just the two full rates and the balanced doubles. The optimum need not reproduce the two balanced single rates. The conventional one-photon calculation is much shorter. Our work identifies how far a specified fluctuating wave model can go before it fails.
