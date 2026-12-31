# 45M · The hidden price of a lamp changing its mind

[Previous](onecut.md) · [Research plan](../RESEARCH_PLAN.md) · [Literature](reversals-protocol.md) · [Proof](reversals-proof.md) · [Data and counterexamples](reversals-check.md)

Picture a knob that sends more and more power to the left lamp. At each position the fraction of launches on which it lights is exactly the fraction of power sent left. Imagine holding the lamp's private instruction fixed as the knob turns. Would it keep shining once it switched on?

A normal threshold does. The [binary imitation](onecut.md) can go dark and come back on many times. That saves a startling amount of information. In the full-split experiment with perfect detection, a monotone rule costs ten bits of pre-existing correlation at 1,024 steps. A rule allowed **one reversal on average** can do it with 3.875 bits. Some individual instructions in that scheme reverse seven times.

![Six instructions with different switching patterns, and information costs for increasingly precise splitters under several mean reversal budgets.](reversals.png)

Read each line on the left as one possible instruction. A coin weighted by the numbers at the left chooses a line. The common instructions are simple. Uncommon ones do most of the switching. Yet at every setting the weighted average is a perfectly straight ramp.

**Even that saving has a limit.** With one average reversal, doubling the number of bits of resolution eventually costs roughly one extra bit of coordination in the leading logarithmic law. Allowing another average reversal replaces a logarithm by yet another logarithm. The [mathematical result](reversals-proof.md) is that every fixed average allowance still forces unbounded correlation if we insist on answering every fraction exactly. The growth can be so slow that the asymptotic rule alone is of little experimental use.

## Can wave geometry supply the missing limit?

If the same phase delay is encountered a bounded number of times and a specified receiver compares the resulting power with a fixed threshold, the number of switches is bounded. But a nonlinear receiver can insert just as many extra switches after a single pass. Even a wave with a fixed frequency band can alternate at arbitrarily many prescribed instants in a short interval, at a severe cost in signal strength relative to noise.

The critical word is **instruction**. The average response has the same simple shape for all these models. We have no permission to infer a bound on each hidden instruction from an ordinary scan of the average. A [repeatable controller experiment](reversals-check.md) could test that assumption on a particular analogue. A destructive count on a photon cannot be repeated with exactly the same internal state by turning the knob again.

Standard quantum optics still gives a shorter account. A single excitation goes through a splitter, and a calibrated measurement gives one of two outcomes. The work here identifies a precise resource missing from a local wave imitation. It does not show that light computes a hidden instruction, or explain the size of a quantum.
