# How an infinite list can cost little on average

[49L · Plan](../RESEARCH_PLAN.md) · [Proof](darkpatch-proof.md) · [Reproduce](darkpatch-check.md)

A finite list of shared instructions cannot reproduce the [dark pattern](localdial.md) exactly on even a tiny open patch. Does the source therefore have to communicate an infinite amount of information on each launch?

**No.** For the noiseless source with the third dial fixed, a countable list with finite average information suffices for every sign pattern. Each of the other two dials can turn independently by up to about 1.91 degrees either way from its dark setting. The proof includes unequal turns, the test that [broke our previous model](manyturns.md).

Think of nested squares drawn around the dark point. The source sometimes sends out a pair of instructions for one particular scale, before anyone chooses an angle. Each observer sees only one coordinate. The chance that both report minus for this instruction fades outside its square. The next smaller square handles the detail closer in. The probability of selecting a very fine scale drops fast enough that the average information needed to specify the instruction stays finite.

![Contours of the triple probability with nested squares. Removing fine scales produces an artificial flat dark region.](darkpatch.png)

For example a pair of offsets near $+1.72^\circ,-0.69^\circ$ gives about 15 triple minuses per million launches. The same shared law also gives the other seven outcomes, including the much more common pattern of three pluses. No messages pass between the readers after the angles are set.

The conditional responses can even be continuous, though there is no common limit on their slope. The calculation is much longer than the ordinary prediction from three qubits. It makes one distinction clear. A need for arbitrarily fine detail does not tell us how much shared information is needed on average. Nor does this small patch determine what happens when all three dials can move freely.
