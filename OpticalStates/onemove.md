# Can a better starting split make one step certain?

[48J · Plan](../RESEARCH_PLAN.md) · [Literature](onemove-protocol.md) · [Proof](onemove-proof.md) · [Checks](onemove-check.md)

Perhaps the [large average squared error](twopay.md) came from very rare, very large mistakes. Almost every ordinary pulse might still move precisely one unit. To check this, count the receiver before and after the mixer. A success means a net gain of exactly one.

Set the fraction exchanged to one over the total number $N$ of excitations. An empty receiver would then gain one on average. Allow **every possible initial split**, even one chosen differently at each new size.

**No split does better than the empty receiver.** Its chance of gaining exactly one is $(1-1/N)^{N-1}$ for $N>1$. The only tie is a receiver one short of full. For large stores the best chance approaches 36.79%. The rare-error explanation fails.

![The two ends of the first transition band tie, and the interior splits fall short as the total grows.](onemove.png)

## Why a second peak?

If all 32 excitations start in the store, exactly one must move across. If just one starts in the store, it must end up in the receiver along with every excitation that was already there. These two transition amplitudes have the same size by the symmetry of the mixer. On the second input the receiver actually **loses** energy on average. Winning this particular count test and gaining one on average are separate properties.

At interior splits there are many indistinguishable ways to finish one step up. Their amplitudes add with signs. The [proof](onemove-proof.md) follows two neighboring transition amplitudes as we change the starting count, bounding how large they can become. It includes a finite computer-assisted check.

## Where the conclusion breaks

Exchange the modes completely. With 16 in the store and 15 in the receiver a swap always raises the latter by one. The special amount was put into the initial difference. With one excitation in total a complete swap also works. Neither explains why only one should be supplied.

The calibration and the two actual counts matter. This proves a limitation on one passive mechanism inside quantum optics. It does not rule out a different preparation and coupling, an active or saturating detector, or a phase-sensitive test without the initial count.
