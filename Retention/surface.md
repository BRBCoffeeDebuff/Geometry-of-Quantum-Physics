# 31O · What can the surface tell us about the inside?

[Research record](README.md) · [Proof, controls and precision](surface-proof.md) · [Earlier results and frozen comparison](surface-protocol.md)

Imagine a box with a light source and analyzer on its surface. We can choose how the incoming electric field oscillates. We can measure any polarization of the light leaving along one direction. The box could contain an electron or a network of optical paths. Can we tell which?

**We can count how many independent responses the data require. We cannot name the object from that count.** A response here is a rule for converting the two incoming electric-field components into two outgoing ones. If a detector cannot tell which of several orthogonal paths was used, it adds their intensities. Ask for the shortest list of rules that works across every measurement.

## What the count tells us

For light deflected by an unpolarized free electron through an angle between 0° and 180°, **two** complex rules can fit every experiment that prepares and analyzes only straight-line oscillations. Allow the field to rotate too, and **four** are necessary to match all the polarization data. This follows from the standard electron interaction. It is a property of the observable response. It does not count particles or spatial dimensions.

![The weakest of four response weights disappears at forward and backward angles. For a right-angle example a two-response fit matches 14 of 16 settings but differs on two mixed linear and circular settings.](surface.png)

In the simulated box on the right, prepare a field tilted at 45° and check for a particular circular polarization. The complete electron model transmits **7.5%** of launches. One two-response fit transmits **2.5%**. Using a circular setting on both sides would miss this difference. These are transmission probabilities in a calibrated emulator, with missed launches included.

There is a catch. One comparison can rule out that particular fit. To prove that four responses are needed against **every** lower-rank alternative, all 16 independent probabilities matter when loss is unknown and the branch is sufficiently weak. We dropped each one in turn. Each time a different three-response model agreed with the remaining 15.

## Why even a complete record has limits

We built a mathematical device that sends a photon through a network with four hidden output paths and an additional failure path. If the instrument reads only the final polarization and the success flag, it agrees with the electron model on every setting. We even let the source retain an entangled reference and checked the joint state. The agreement survives. The network uses conventional quantum optics. It would take another experiment to reproduce a recoiling electron or the energy lost by the light.

**What this means for holography.** The boundary measurements can determine the complete transformation available to that observer. Several interiors can implement it. A theory that identifies a unique interior has to say what additional structure or boundary access it assumes. This example is about restricted optical records. It does not settle gravitational holography.

**What to try next.** We tested one resolved direction and energy at a time. A short pulse also compares phases between frequencies. The project’s question about distance in time becomes sharper if we first ask whether the surface can recover those phase differences and distinguish actual delay from unobserved storage.
