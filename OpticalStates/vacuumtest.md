# 45R · What does a quiet detector tell us?

[Plan](../RESEARCH_PLAN.md) · [Prior results](vacuumtest-protocol.md) · [Proof](vacuumtest-proof.md) · [Tests](vacuumtest-check.md)

The [three-setting experiment](quantumready.md) was throwing away a useful reading. When all the light is directed left, what does the **right** counter say? With the same shutter settings we can measure the chance that it answers an empty input.

Think of a coherent pulse as an arrow. Part of the arrow points along the state representing empty space. A counter perfectly silent in darkness must ignore that part, even when it occurs inside a superposition. Cross it out of both the full and half pulses. The remaining arrows change in length and in the angle between them. All three changes matter.

For example, take a coherent pulse with action 3.8 times the calibrated scale. Its squared overlap with a matching half-power copy is .7218. After we cross out the vacuum component and normalize each remaining arrow, it is .7540. Now the [previous theorem](quantumready-proof.md) applies to the remaining arrows.

![The projected overlap exceeds the proof threshold for the 3.8 example. The lower bound on doubles declines quickly with dark rate.](vacuumtest.png)

Suppose the two full rates average 80%. Without a vacuum constraint a pair of local quantum receivers can give **7.01% doubles**. If both must also stay silent in darkness, even receivers with entangled memories must give **at least 7.33%** for the same input. The exact minimum with entangled memory in this particular example is still unknown.

## Where the picture breaks

Even a counter answering vacuum only twice in ten thousand trials can change its answer to another signal by more than a percentage point. A weak amplitude can interfere with a strong one. Subtracting the observed dark probability from every reading would miss that effect. The [15,600-launch comparison](vacuumtest-check.md) allows for it, at a cost in precision.

A real split single photon with loss alone still gives zero doubles. The example constrains a different proposed preparation, two separate pulses derived from a coherent input. The boundary geometry supplies their distance once we specify the wave. It still requires an action scale and a rule connecting the wave to a quantum state. An empty input is physically meaningful here because the receiver responds to quantum amplitudes. We have yet to derive that response from geometry.
