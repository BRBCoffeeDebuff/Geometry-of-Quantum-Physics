# Four arrows can describe a pair

[Research plan](../RESEARCH_PLAN.md) · [Prior and assumptions](twoangles-protocol.md) · [Derivation](twoangles-proof.md) · [Checks](twoangles-check.md)

Send light through a device that brings an early pulse along one route and a late pulse along another to the same arrival time. Record which exit each photon takes. Suppose each arrives carrying an arrow. Turning a dial changes the chance of leaving by the upper exit to half of one plus the arrow's projection on the dial direction. Once the arrows have been drawn, each photon makes its own random choice.

**How much interference can this explain?** Let the two routes carry markers whose waves overlap by a fraction $\rho$ in amplitude. At zero overlap one can tell the routes apart. At one they leave identical markers. With two photons the arrow picture can explain every source up to overlap $1/\sqrt2$, provided we can pick an arrow distribution for each source. Even the most awkward pair can then be handled using four arrows per real component of the source at each pair of arrival times.

![Four shared diagonal directions fit at the pair limit. A common rule preserving mixtures runs out of room sooner.](twoangles.png)

## Try the hardest pair

Prepare a superposition of both early and both late. Focus on the middle time where both histories can meet. At the limiting overlap, pick one diagonal arrow at random and give a copy to each photon. If the dial points right, either arrow projection has magnitude $1/\sqrt2$. The mean product of the exit signs is therefore $1/2$. If the dial points up the required product is $-1/2$. To achieve this, reflect the second arrow about the horizontal axis in the actual instrument coordinates. The left picture uses local axes before this reflection. As the dial turns, the product follows $\cos(2\phi)/2$, exactly the quantum fringe.

When the overlap rises to .90, the required amplitude becomes .81. No reshuffling of independent sinusoidal choices can exceed .50. A joint choice of the two signs can. The [experiment](phasecards-check.md) tests this specific independence assumption and includes the launches that miss the middle time.

## What did we have to know?

At overlap .65 even the hardest pair fits. But the assignment may use knowledge of how we prepared the source. Require all mixtures of preparations that give the same quantum state to yield the same hidden arrow distribution and the limit drops to .50, even with a single photon. The [proof](twoangles-proof.md) explains the two answers.

Ordinary optics needs the input state, delay, phase, marker and detection model. It adds amplitudes and squares them. The arrow construction takes that same information and builds a probability list from it. It clarifies exactly what the timing record demands. It still assumes the existence of the photons, the response law and a source of probabilities.
