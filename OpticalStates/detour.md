# 41O · The nearest starting state takes longer

Suppose three particles occupy three lower orbitals. We want one particle lifted to its matching upper orbital, with the three possibilities combined equally and coherently. This is the third [traveling wave](whichwave.md) in a convenient choice of orbitals.

We may start with **any** independent preparation. Which one gets there fastest if the apparatus can act on at most two particles at once?

| Preparation | Probability of already passing the target test | Cost to reach certainty with pairwise interactions |
|---|---:|---:|
| Closest independent preparation | 44.44% | At least 1.16357 |
| Just lift the first particle | 33.33% | Exactly 0.95532 to five places |

**The second preparation is optimal over all possible independent starts.** Here cost measures time in units set by the available energy range. If the maximum energy difference is $2\hbar\Omega$, divide the cost by $\Omega$ to get a lower bound in seconds. The second route reaches its bound with a constant interaction. Preparing the initial configuration is outside this budget.

![A single promotion reaches certainty while the closest initial state is still bounded below 98 percent](detour.png)

## Why the shorter distance loses

For any three occupied orbitals there are three orthogonal ones left over. Compare the initial configuration with its complete opposite, where all three particles have moved. An interaction involving only two particles has no direct connection between these configurations.

In the closest starting frame, the target has **two ninths** of its probability in that opposite configuration. To put amplitude there, the device must first populate intermediate configurations. That takes time. In the second frame no such transfer is required. One exchange can move the promotion from the first pair to either of the other two. Turning those two exchanges on together rotates the state straight to the target.

A device allowed to connect all three particles can follow the shortest ray from the closest start at cost 0.84107. Changing the allowed connections changes which geometric distance matters.

## What did we explain?

This is a case where geometry gives a testable answer more useful than simply maximizing overlap. It also rules out the idea that the smallest angular distance alone determines the fastest physical preparation. Both statements concern **state space**. Neither locates a shortcut through spacetime. Ordinary quantum mechanics with the same interactions gives these results. The action unit, particle number, input choices and readout remain physical assumptions.

[Proof](detour-proof.md) · [Measurement and checks](detour-check.md) · [Literature and design](detour-protocol.md) · [Index](README.md)
