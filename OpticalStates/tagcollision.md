# 57V · Different amounts can tell us which input arrived

[Proof](tagcollision-proof.md) · [Checks](tagcollision-check.md) · [Literature and protocol](tagcollision-protocol.md)

Imagine two inputs, one carrying two units and one carrying three. Each arrives intact somewhere. A local meter that can tell apart 0, 2, 3 and 5 knows which input it got, even when both arrive together. Does that information matter to the geometry?

**If at least four modes are available, the conditions below force the two destinations to be independent.** We did not prescribe independent routing. We required a correct reading when each input goes straight to its own meter, and that the joint readings at two untouched meters stay the same when we remix the others. These conditions apply to every orthonormal detector basis in the experiment.

| Arrangement | Probability of both items at the same exit |
|---|---:|
| Two readable tags through a balanced splitter | 50% |
| Two readable tags through a 70/30 splitter | 42% |
| Two indistinguishable fermions filling those two modes | 0% |

The convention here counts spatial exits. Two tags can share that exit while occupying different internal states. The ordinary calculation for the tagged case multiplies the two single-input probabilities. In the identical fermion case a repeated final mode would give two identical rows in a determinant, so its probability vanishes.

![Shared exits are unavoidable in the tagged model. Trying to maximize one selected pair under exclusion changes its rate as only the other outputs are rotated](tagcollision.png)

## What does that tell us about an action unit?

If a proposed device insists on both **perfect exclusion** and the above tests of consistency, it cannot send two separately readable, conserved amounts through these same mixers. Equal amounts remove the means of identifying an origin from the receipt alone. So do unresolved amounts, an interaction that changes the amounts, or a detector unable to measure both. We do not obtain a numerical action unit, or even a general requirement that all particles have identical energies.

The number of accessible modes matters. With three modes, two specified outputs already determine the remaining direction. In that case an explicit rule keeps the two tags apart at all settings while still predicting the correct individual routing rates. Adding an empty physical mode and allowing it to mix closes this loophole in the exact theorem. Adding another field in a data file would do nothing.
