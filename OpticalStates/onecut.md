# 45L · Why throwing away light can teach us more

[Plan](../RESEARCH_PLAN.md) · [Prior work](onecut-protocol.md) · [Proof](onecut-proof.md) · [Checks and trial counts](onecut-check.md)

There is a loophole in an experiment with a perfect splitter and two lamps. If the left lamp receives 30% of the wave, it knows the right lamp received 70%. Each can work out the entire setting from the part of the wave that reaches it.

**A trick with two bits on average.** Before the experiment, both lamps get the same random positive integer. The chance of 1 is a half, of 2 a quarter, of 3 an eighth, and so on. Write the left power fraction in binary. Look at just the indicated digit. If it is 1 the left lamp fires. Otherwise the right lamp fires. The right lamp can reconstruct this fraction by subtracting its own fraction from one.

The chance of left is exactly the binary expansion of the fraction. A common number with two bits of entropy suffices for **all** full splits, even with perfect counters. This uses a [known way of simulating biased coins](onecut-protocol.md). There is no physical evidence for a lamp inspecting digits. In particular, it can light up when given *less* power and go dark as the power increases.

## Break the trick

Send 3/8 of the wave left and 4/8 right. Let 1/8 escape. The left sees the fraction $.011$ in binary, while the right reconstructs $.100$. On either the second or the third digit **both** lamps fire. The ideal coincidence rate is 3/8. A single incident photon never produces a true double.

![Least correlation for full splits and for one extra level of loss. A digit-based imitation produces large coincidence spikes after losing one eighth of the light.](onecut.png)

The stronger result covers every scheme in this local class. On an eight-step grid, checking the full splits plus the six interior splits that discard one step raises the ideal minimum from **1.75 to 3 bits**. A new constraint at each adjacent pair forbids a response that turns off as the power goes up. The scheme must act like a single threshold. Doubling the resolution then costs one extra bit. This uses one additional *amount* of loss and several settings at that amount.

A [direct test](onecut-check.md) needs only twenty launches in a specific noisy example to distinguish the digit trick from conventional counting. Ruling out **every** model in the class with a budget of two bits is much harder. Our conservative design needs 2.6 million launches and very high efficiency. The optical fractions alone settle neither question about the physical detector.
