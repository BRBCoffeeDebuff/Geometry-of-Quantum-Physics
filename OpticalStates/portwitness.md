# 54T · Does a detector have to keep the energy that arrived there?

[Proof](portwitness-proof.md) · [Checks](portwitness-check.md) · [Literature and protocol](portwitness-protocol.md)

Imagine two laboratories that have agreed to look for a single packet of light. Each can exchange energy with its own half of a shared store. There is a faint mark on a separate screen when light comes in. Even if the marks are hard to tell apart, a reader can sometimes say which one it saw without any risk of error in the ideal model.

Suppose the store comes back **exactly** in its original pure state every time. On a certified left arrival, the left lab cannot put the whole packet into its store and keep nothing. That would rule out finding the left store empty afterwards. The original store had some chance of being at its lowest level, whatever that level was. Exact return requires that chance even on the certified trials. The same argument at the other end prevents taking extra energy. Applying this test to each possible arrival fixes the energy receipts for the whole input.

**Near-perfect return changes the answer.** In the simulation 70% arrive on the left. A second device keeps the same input flags, yet leaves the energy on the left only 0.0351% of the time. The 32-tick shared store passes its joint return test 99.4041% of the time. Both labs obey local conservation. With the mark overlap set to 0.9, the independent witness certifies a wrong receipt on 6.9965% of all launches.

![Input flags stay at 70 percent as left receipts fall and joint return approaches one. A weak mark certifies a fraction of the changes.](portwitness.png)

A calorimeter would have to cover everything outside the returned store at its site, including discarded light. A detector bit can report the incoming arm quite accurately and give a very misleading account of the retained energy. We assumed a single packet, a conserved energy and ordinary quantum probabilities. This explains a conditional link between two readings. It does not explain why nature provides that packet, chooses one result or makes a lasting record.
