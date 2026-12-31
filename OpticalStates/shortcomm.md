# 42Z · How little do we need to assume about a current?

[Plan](../RESEARCH_PLAN.md) · [Prior results](shortcomm-protocol.md) · [Proof](shortcomm-proof.md) · [Tests](shortcomm-check.md)

**For one ideal traveling quantum field we can remove the Gaussian assumption, the passive filter and even exact time doubling.** We still need a local operator field, positive energy, a unique ground state in the part of the system being studied and a restriction on short probes. This is a conditional simplification of the quantum description. It already assumes a quantum state space.

## Two tests of the same wave

Think of a receiver shape as a smooth weight on a line marked in time. Make a second shape from its rate of change. Using the two tests in opposite orders can matter in quantum mechanics. Subtract the results of the two orders as **state vectors** and measure the length of the difference. This probes fluctuations of the commutator as well as its mean. Ordinary measurements of two mean responses give much less information.

Shrink both shapes together, keeping their heights fixed. The one technical restriction is that along some sequence of widths going to zero, the length of that difference grows more slowly than the reciprocal width. If time doubling is an exact symmetry for a current, the length stays fixed and the condition follows immediately.

What makes that enough?

1. Locality on a directed line confines the order difference to coincident points. It leaves room for a finite number of derivatives at coincidence.
2. The pulse and its slope detect all the odd derivatives. Higher derivatives would grow too fast when the pulses shrink.
3. The remaining term might still fluctuate. Locality and positive energy force any such fluctuation to grow at least as fast as the forbidden rate. The unique vacuum then leaves just a number.
4. Once the order difference is a number, the lowest-energy condition fixes all correlations by pairings. A linear reading has a Gaussian distribution. Its variance is proportional to the **same minimum cost** that fills in a drawing on the time boundary.

![A finite ladder with one or two edges and two blank distributions with the same variance](shortcomm.png)

## Where the argument fails

Randomly choose one of two strengths of the field for a whole run. Both components in isolation satisfy the current law, and the average variance can agree exactly. The distribution on the right is more sharply peaked near zero and has heavier tails. It has two invariant sectors. The unique-ground-state assumption was doing real work.

There is also a local field with a unique vacuum that fails the short-probe condition. Measure the square of the current after subtracting the vacuum contribution. Its correlations do not reduce to pairings of that new field. Locality and positive energy alone cannot tell us what kind of quantity a device measures.

The result concerns a chiral field, meaning a field moving in one direction whose distinct positions in the traveling coordinate commute. Two readings of an arbitrary instrument at different times need not commute. The theorem neither derives this locality from a distance principle nor identifies an absolute unit of action or a unique detector outcome.
