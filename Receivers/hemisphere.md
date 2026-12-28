# 32F · Every direction, the same minimum

[Research record](README.md) · [Earlier work](hemisphere-protocol.md) · [Proof and experiment](hemisphere-proof.md)

A wave carries one unit of energy. Each time, turn an analyzer to a fresh direction picked uniformly on the state sphere. One pad is to receive the whole unit. The cheapest way to do that is to give it to the side that already has more. This requires moving **a quarter of the unit on average** if the pulse before the move is fully polarized.

An arrow can point anywhere on the sphere and achieve this price. Even a collection of arrows pointing in many different directions costs exactly the same. Does asking for the correct probabilities at **every** angle tell us more than [three tests](axes.md)?

## A disk in the sunlight

Point the north pole of a sphere toward the prepared state. Draw a random dot uniformly on the flat disk you see from above, then lift it vertically onto the upper half of the sphere. Use the lifted arrow as the wave direction. The first pad wins if the dot lies on the half facing the analyzer.

This is the [Kochen–Specker qubit model](hemisphere-protocol.md). The projected area of that part of the hemisphere gives the familiar probability $(1+\cos\theta)/2$. Here $\theta$ is the angle between the two directions on the state sphere. For linear polarization it is twice the physical polarizer angle.

![Different ways to place the hidden direction and the cost of matching the angular moment of the quantum prediction](hemisphere.png)

The geometry clarifies what we have supplied. At a state-space angle of 60 degrees the disk rule gives **75%**. Choose the dot uniformly over the curved upper surface instead and the answer is **66.67%**. Keep it at the north pole and the answer is **100%**. All three use the same cheapest decision for each wave.

If we require exact quantum probabilities over the entire sphere, then among these minimum-cost models even the **distribution** of directions is forced. It must be the disk construction, including if we allow very irregular alternatives. This is an application of known results on recovering a distribution from the amounts in its hemispheres. Imposing the quantum probabilities selected the distribution. Minimizing the movement did not.

## Could this arrow be the actual light?

The mean height of a lifted dot from the disk is **two thirds** of the radius. On an independent set of launches, split the incident field along the north axis and measure the mean energy difference before any transfers. The disk model then gives five sixths in the first arm and one sixth in the other. A fully aligned preparation gives everything to the first arm.

With an aligned wave and the standard winner probabilities, the least movement increases to **one third** of the unit. The same count data can therefore come from different physical accounts of the incoming field. Interpreting the hidden arrow literally makes an additional prediction that one may try to break.

## A test without scanning every angle exactly

Keep the two-pad winner on each launch as $+1$ or $-1$. Multiply it by twice the cosine of the chosen angle and average. Compare that number to the mean initial polarization from the independent energy measurements. At minimum cost the two must agree. For the aligned preparation and the ordinary one-photon prediction they differ by one third.

In a simulation of 16,384 launches per arrangement the difference was .33323, exceeding the fixed .080 threshold. The disk control gave .00314. The crucial premise is that the independent energy measurement actually sees the wave **before** redistribution. A second device that moves energy before reporting it can defeat that interpretation. If the hidden arrow is only a bookkeeping device, the separate polarization prediction does not follow.

The usual quantum answer is the squared overlap of the prepared and measured states. It needs no movement between pads. This calculation does not establish that light carries an extra hidden direction, takes a shortcut through time or must pay a unit at all. It tells us exactly what the simple hemisphere account of a fixed payment costs.

[Angular comparison](hemisphere-data.csv) · [Integration](hemisphere-mesh.csv) · [Sampled disk](hemisphere-disk.csv) · [Design](hemisphere-design.csv) · [Simulations](hemisphere-test.csv) · [Source](hemisphere.py)
