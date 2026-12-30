# Three complete circles from one shared message

[Proof](allangles-proof.md) · [Independent check](allangles-check.md) · [Prior work](allangles-protocol.md) · [How the optical source is made](phaseprice-proof.md)

**For this fixed source, any three phase readings can be imitated exactly by local readers.** Choose all three angles after the source has handed out its instructions. Each reader needs just the common instruction, one dial and private randomness. Even the coincidences that vanish at isolated choices of the three dials come out correctly.

There is a price. The possible instructions cannot fit in any finite list. They can fit in a list numbered by the positive integers, with less than 16.27 bits of shared Shannon information per launch on average. These statements concern the ideal probability law. Writing an apparatus that stores the construction or computes real probabilities is a different expense.

![Ideal three-reader sign probabilities and error at finite levels](allangles.png)

## Why a short average can hide an endless list

Most instructions amount to looking up a sign near the requested angle. A few need a ruler with tick marks. To get a squared distance, check whether two random marks are both between two points. [The picture](cutprice.md) shows how to make those checks separately. About half the time the first split of the ruler suffices. One time in 1,024 it takes more than ten splits. No final split is safe for every case.

Take the three settings $60^\circ,-60^\circ,0^\circ$. Each individual reader sometimes gives a minus. Each pair can do so together. All three never do. Turn all three by six degrees. The chance of three minuses becomes about .000856. The construction keeps all of these statements compatible with settings far outside the two examples.

## What changed

[The simpler arrow model](twodials.md) fails. [A finite list](localdial.md) fails too. The new model succeeds at the exact same sign experiment by allowing finer and finer local responses. The ordinary quantum rule still gives the shorter calculation. It uses three local projections on one fixed output state. The local construction uses the quantum probabilities to design its instructions.

This settles a representation question for one preparation and three planar analyzers. It supplies no classical derivation of a photon, no action unit and no universal rule for an unknown incident state. In particular it cannot be used to infer that a surface actually stores these instructions, or that light takes a shortcut in spacetime.
