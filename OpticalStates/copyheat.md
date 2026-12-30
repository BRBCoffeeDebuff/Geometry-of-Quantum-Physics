# 47E · How much energy does a readable copy cost?

[Plan](../RESEARCH_PLAN.md) · [Screen and test fixed in advance](copyheat-protocol.md) · [Derivation](copyheat-proof.md) · [Checks](copyheat-check.md)

Imagine two antennas listening for a plus or a minus sign. In calibration runs we send a known sign. Each antenna should get it right about 84 times out of 100, reading one component of the wave. In a second kind of run both alternatives are in superposition. We bring the paths back together and ask to keep at least 13.5% contrast in the stripes.

If the background at each antenna is independently thermal, there is a cheapest frequency. Waves that oscillate too slowly carry the sign poorly relative to the disturbance they cause. Fast oscillations cost more energy. Mixing the two never improves on the best single frequency. Both receivers together need **1.24645 thermal energy units** in the added signal. One unit is Boltzmann's constant times absolute temperature.

![Cost versus retained interference and a two-receiver comparison](copyheat.png)

A trap lies in the word *independent*. Supply the two antennas with partly opposite noise. Everything seen at either antenna alone can stay the same while the disturbance to the path changes. In the example on the right the signal requires only 1.099 units. But the noise itself costs at least 0.523 units to prepare from equilibrium, bringing this design above the independent price. It leaves a useful question. Could *less* shared noise pay for itself?

These are predictions for controlled displacements with a calibrated thermal field. An ordinary noisy wave gives the same local quadrature scores. The interference calculation uses coherent quantum control, including the unobserved field. Neither calculation derives the origin of a definite answer.
