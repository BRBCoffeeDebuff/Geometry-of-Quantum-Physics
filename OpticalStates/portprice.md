# 54U · Is it easier to hide half the transfers or all of them?

[Proof](portprice-proof.md) · [Checks](portprice-check.md) · [Literature and protocol](portprice-protocol.md)

Send a single unit to the left lab each time. Each lab can swap energy with a share of a common store, and the labs cannot communicate. Exactly one lab must retain one unit after the swaps. How often could a joint test find the store intact?

Suppose the two halves have just **one state per energy level**. When half the receipts go right, the return test can pass at most three times in four, even with a very large store. Yet a sufficiently large store can hide a diversion on *every* launch almost perfectly. The reason is geometric. Shifting a broad, smooth wave by one level can leave it almost unchanged. Splitting it into two separate records can be much more conspicuous.

![Best return against fraction diverted, and an extra internal label beating the simple one-tick bound.](portprice.png)

A one-tick store can pass at most 50% of the time at half diversion. Just one extra paired label at the same energy gives 58.89%. This rules out using the size of the energy gap alone to infer how many alternatives the device has. The calculation uses a known input and ordinary quantum probability. It does not explain how one particular arm is selected.
