# One list for three separated regions

[49N · Plan](../RESEARCH_PLAN.md) · [Proof and exact budget](threeregions-proof.md) · [Checks](threeregions-check.md)

Three readers each secretly pick a point near **0°, +60° or −60°**. They can choose the same region or completely different ones. A source that wants to simulate their signs has to distribute instructions before it knows which of the 27 combinations will be used.

![Three grids show the probability of three minus signs. Six combinations where everyone picks a different reference direction are dark.](threeregions.png)

We found **one shared list that works across all 27 combinations**. It reproduces all eight quantum probabilities even when every reader independently nudges the dial by up to about 0.00095° on either side of their chosen point. This result uses the noiseless source. As before, the list has countably many possibilities and finite average information.

The key was to leave room in the instructions for small changes. At the three center angles there are 512 ways to preassign all nine answers. Only 265 avoid all six forbidden records. A [list of probabilities](threeregions-sparse.csv) leaves a small reserve on each of 58 especially useful assignments. One reserve lets us change a pair rate without disturbing either reader alone. The [seven-instruction trick](darkcube.md) lets us change a triple without touching any pairs. A reader can use the new prescription whenever their own dial is in the designated region. They never need to learn the others' choices.

One check shows why the joint problem matters. A patch built only for $60^\circ,-60^\circ,0^\circ$ could be extended naively by keeping the other five dark combinations at zero. Once all dials can move, that predicts missing triples in the wrong places.

The guaranteed intervals are tiny and separated. The calculation says nothing decisive yet about moving continuously from 0° to 60°. Quantum theory makes that prediction directly. A geometric account of the surface readings still has to explain why distant parts of the surface should fit together, where the carriers come from and how they give a fixed action transfer.
