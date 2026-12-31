# 43B · How much energy can an average wave carry?

[Current guide](one-signal.md) · [Proof](meanpower-proof.md) · [Data and proposed test](meanpower-check.md) · [Literature and protocol](meanpower-protocol.md)

Repeat a pulse and average the **signed** trace. Square that average and integrate over time. If every other copy has its sign reversed, the average vanishes, even though the pulses still deliver energy. If they all line up they can spend the entire energy budget on the average trace.

What can this ordinary piece of energy accounting tell us about an empty channel? A surprisingly precise answer is possible for a single ideal traveling field. Assume quantum states, positive frequencies for excitations of the vacuum, one vacuum and independent ordering of operations on disjoint intervals of the traveling signal. Impose the energy budget on superpositions formed by acting up to twice on the vacuum with frequency-limited probes. The noise in any one weighted reading must then have a bell curve. Its variance is proportional to the least squared slope needed to fill the reading's weight into a half-plane. This recovers our [boundary geometry](../ActionScale/boundary-proof.md) without specifying a filter or a scale symmetry.

The reason is that a shorter pulse spans a wider range of frequencies. That raises the possible excitation energy by just the factor that the shorter observation time removes. Even two successive probes stay bounded in norm. [42Z](shortcomm.md) explains why that leaves no room for a fluctuating commutator in **one** field. We still used quantum superpositions and a very strong form of locality on a line.

![Mean waveform energy for a vacuum plus particle superposition and false energy excesses](meanpower.png)

A superposition with 20% probability for the one-particle component puts 80% of its energy in the signed mean. A mixture at the same probabilities puts zero there. Conventional oscillator theory gives this in one step from the squared mean annihilation amplitude divided by the mean occupation. The longer derivation shows which extra hypotheses force that conventional description.

**What remains free?** A weaker probe always comes in under budget. Absolute calibration needs evidence of saturation or a separate gain measurement. Even a perfect calibration identifies a conversion between energy and frequency. It does not explain why the conversion is universal, how one detector registers a count or how several channels fit together. The filling coordinate is still mathematical.
