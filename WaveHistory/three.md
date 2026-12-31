# 27M · Three directions and a triangle

[Research record](README.md) · [Prior work and prespecified test](three-protocol.md) · [Proof](three-proof.md) · [Simulation](three-test.md)

**Two rulers always leave a loophole.** Draw any pair of desired readings at random, then put the arrow at the intersection of their two projection lines. That arrow is ready for either choice. This works even for readings drawn from a quantum calculation.

Add a third ruler. Point the three directions 120 degrees apart and choose just one **after** the preparation. For the same underlying arrow the three signed readings would have to sum to zero. How close can they all be to the same size?

![Three projected components add to zero. A triangle scores the absolute size. The quantum prediction nearly touches the classical bound at 95% survival.](three.png)

## How to play

Use units where your favorite size is one. A reading of either sign gets a point for hitting that size. Take off a point per unit of distance from it and stop at zero. An arrow pointing directly along a ruler can give readings $1,-1/2,-1/2$. That earns two points.

**No arrow can earn more.** To get three full points we would need three signs, each worth $+1$ or $-1$, that add to zero. Their sum always misses by at least one. Moving the readings to fix the sum costs at least that point. If any reading is already worth zero the other two can earn at most two. Drawing new arrows at random cannot improve the average beyond $2/3$.

A mode in its first excited state has a dip in the middle of its field distribution. With the peak size set to 1.80869 vacuum RMS units, the standard quantum prediction is **0.68018**. So three directions already suffice under ideal conditions. That is the smallest number possible for this target and this type of linear measurement, counting opposite directions as the same axis.

## Why we would skip this version in the lab

At 95% survival the quantum score falls to 0.666688. The tiny excess over $2/3$ is real. An exact rational calculation checks its sign. The planned instrument errors permit a classical mean as high as 0.673342. The test loses even with arbitrarily many trials at that precision. Repeating the triangle at higher and higher readings helps a little in perfect alignment. A small angular error then lets a long enough arrow score three full points.

[One continuously randomized angle](shadow.md) gives a much larger margin at the same survival. The three-ruler demonstration is easier to explain. Its failure as a robust instrument design is worth keeping separate from its proof.

Ordinary quantum mechanics needs the state, loss and quadrature rule. It gives a Gaussian vacuum distribution and the same Gaussian multiplied by the squared reading for one excitation. The arrow picture allows any distribution in two real coordinates but requires that all three readings are linear shadows of those same coordinates. A wave following a path in time can escape this test only if that description of the readout fails, the late choice is compromised or another experimental assumption fails. This says nothing by itself about how the wave acquired one excitation.
