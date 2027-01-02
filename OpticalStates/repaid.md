# 54M · The packet can fluctuate while the receipt stays fixed

[Proof](repaid-proof.md) · [Checks](repaid-check.md) · [Literature and protocol](repaid-protocol.md)

Think of two laboratories that share a small energy reserve. They can borrow from it, but by the end they must restore its complete joint state, ready for the next message. The receiver has a separate empty store. It must also recover an unknown qubit perfectly.

**In this model the receiver has to gain at least one energy step on every successful ideal cycle.** If a single step is available to spend, the receipt is exactly one. The conclusion is about everything that remains at the receiver outside the returned reserve. It says nothing yet about a particular pointer or a click.

![The field histogram and the final receipt disagree, and destroying phase spoils reuse](repaid.png)

The simplest example gives both laboratories half of a shared one-step reserve. On one branch the receiver spends its half and receives nothing through the field. On another it receives two steps and puts one back. A third possibility is direct delivery of one step. Keep the amplitudes coherent, and the two laboratories recover the original joint state while the receiver banks one step. This works again with a fresh message. Counting the field along the way spoils the coherence.

Why must something be deposited? Look at the lowest energy the receiver's share can have. With nothing extra at the end, it would need room there for both the original share **and** the new unknown message. At that energy the only possible incoming field is vacuum. It has just one state. There is no room for the extra information.

The geometry here is the dimension of a space of possibilities at a fixed energy. It explains a difference between two readings. It **assumes** that energy comes in steps, that vacuum is unique, that the unknown quantum message matters and that the original resource is restored. The size of a step, the probability of an individual click and its permanence are still open.
