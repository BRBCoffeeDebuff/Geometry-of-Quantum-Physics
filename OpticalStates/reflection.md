# 42M · Can a minimum make a vacuum?

[Plan](../RESEARCH_PLAN.md) · [What was known](reflection-protocol.md) · [Derivation](reflection-proof.md) · [Numerical test](reflection-check.md)

**One surface can describe both the cost of a pulse and the fluctuations of an empty channel.** To get that far we need a statistical rule about the surface. There is a clear place where a physical hypothesis enters.

Imagine drawing a tent on a clock face laid out as a straight line. Its height tells a receiver what weight to give the signal at each instant. Fill the upper half-plane using this drawing as the lower edge and make the sum of squared slopes as small as possible. Call the result the cost of the drawing. Try a different drawing of the same cost.

1. Suppose the two readings on an empty channel have exactly the same probability distribution whenever the costs agree. This is much stronger than agreement about noise power.
2. Suppose readings made very far apart become statistically independent.

Then the noise has to be Gaussian. Combine two distant drawings. Their costs add in the limit. Independence makes their characteristic functions multiply. A continuous rule that takes sums to products is exponential, giving Gaussian fluctuations. There is one free number for the strength of the noise.

![A tent is mirrored either unchanged or with reversed sign. Cosines of remote readings stay correlated in the random-scale model.](reflection.png)

The right panel shows how this can fail. At the start of each run toss a coin. Let it make the noise either quieter or louder throughout that run. We chose the two strengths so **every covariance stays the same**. Even at great distances, taking a cosine of each reading exposes the common coin. The two ends are still related.

## Where the quantum calculation enters

Use the clock line as an auxiliary coordinate. Reflect the test in the origin and compare it with its original. The two halves of this empty field have negative correlations. Treating the reading as a scalar gives a negative squared length. A derivative changes sign under reflection, just as a slope changes sign in a mirror. That gives positive lengths and a standard construction of the space of quantum states of one free current. Translation through the auxiliary coordinate damps high frequencies. Continuing the damping factors to real time makes them rotate.

The last step is a **choice of physical interpretation**. The ordinary random process on the first line also exists. A pair of commuting probes cannot force us to take the quantum route.

In a single ideal traveling channel, choose amplitude units so its square is power. Write the variance of an empty reading as $\gamma$ times the cost of its test. If the reconstructed dynamics really describes this wave and gives its measured energy, the corresponding action unit must be $4\gamma$. Conventional quantized transmission lines give precisely $\gamma=\hbar/4$. We still have to measure a scale or supply it independently. The derivation gives no reason that every kind of matter must share it, and no mechanism for a detector leaving one permanent record.

[Read the proof](reflection-proof.md) for what is assumed about energy, time and the source. [Try the test](reflection-check.md) for two blanks with identical power spectra.
