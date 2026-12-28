# 26T · Where does the fair coin come from?

[Research record](README.md) · [Literature and design](steering-protocol.md) · [Proof and controls](steering-proof.md) · [Previous square test](square.md)

The [square experiment](square.md) asks us to mix two waves by tossing a private fair coin. We want to explain probabilities, so every assumption about luck deserves a second look. Can the geometry itself do part of the mixing?

Imagine a source sends a pair of systems to two stations. The left station chooses a setting and prints a tag, + or −. The right station can turn its wave and then read a detector. Later, compare the two logs. For one left setting the tags are supposed to pick out the ends of one diagonal of the square. For the other setting they pick out the other diagonal. The crucial word is **supposed**. Here is what it costs to use that picture.

## The half turn

Pretend 75% of the tags say +. On the right, make a half turn that interchanges both pairs of endpoints. If the tag frequencies at left stay put, the first endpoint now contributes 25% instead of 75%. Average the two reported rates. Each endpoint has weight one half. The same trick works for any initial percentage, even a different bias for the second diagonal.

![A half turn exchanges the unknown weights, a coincidence comparison keeps the same receiver total, and a curve shows how missing tags can hide conditional error](steering.png)

If changing the left setting also leaves the right total alone, the diagonal averages must match. This is exactly the input needed by the square argument. We averaged two equalities **on paper**. No physical fair coin is needed for that step. With exact path calibration on the right and every orientation available, the calculation forces both the usual squared-amplitude probabilities on the right and fair tag frequencies on the left.

There is a catch. A tagged subensemble must give the same response as a wave directly prepared at the corresponding mark. Independence of the two distant totals cannot ensure this. Imagine replacing every left tag with an unrelated random bit. Both local totals can stay perfect. The connection between tags and waves vanishes. In a more extreme [counterexample](steering-failures.csv) the local detector squares the intensity fraction again. This violates the ordinary probability rule, yet neither station can send a message by changing its setting.

## A test using both logs

Take the calibrated source and the second tag basis in the [calculation](steering-proof.md#source-and-conventional-prediction). With 5% independent tag erasure, ordinary joint amplitudes predict A together with + on 44.51% of **all launches**, A together with − on 2.99%, and A with an unidentified tag on 2.50%. A half turn exchanges the first two rates. The total stays at 50%. Shuffling tags independently of the receiver can preserve both local totals and destroy this correlation.

The [simulated original setting](steering-counts.csv) gave 4,547 and 308 joint readings in 10,000 launches, a **42.39 percentage point** gap. The [99% simultaneous error budget](steering-test.csv) allows 4.52 points either way. This rules out the specified independent fair tags in these synthetic records. A classical table sampled from the same joint distribution would give the same test result. This is neither a Bell test nor a test of the origin of individual events.

A different warning comes from the deliberate five-ripple alternative of 26S. If tag failure can depend on the records, **11.95% missing tags** suffice to hide the full discrepancy from the two marginal checks while preserving the specified local law on every recognized tag. At 5% missing, some setting still needs a joint probability mismatch totaling at least 3.94 percentage points if both marginal checks are exact. This critical fraction depends on the particular alternative and the allowance for arbitrary missing-tag behavior. Independent random erasure does not have this freedom.

## What changed

The square no longer requires postulated tag probabilities or a source with continuously adjustable entanglement. A fixed pair source and two left settings suffice in the ideal argument. We still need the two-qubit state space, reversible rotations, a law for conditional preparations, two independence requirements for distant settings, recorded events and path calibration. The ordinary quantum prediction is shorter. The geometric argument makes the conditional assumption visible and tells us how to stress it. It gives no measured advantage and no shortest route through time.

**Next question.** Can certainty of one verification test on a tagged wave force its response to every subsequent rotation? A matched test checks one direction. A full answer needs to exclude extra information carried by the source or the tag. That is where to try to break the argument next.
