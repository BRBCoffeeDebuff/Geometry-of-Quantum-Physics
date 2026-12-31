# 36C · How to test what a device does to rare, bright pulses

[Theorem and proof](probe-proof.md) · [Reproducible comparisons](probe-check.md) · [Prior art and design](probe-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine two devices that appear to agree. One of them quietly changes what happens whenever exactly eight units of light arrive. We could always send eight units if we knew what to look for. What if the difference could be anywhere, and we get to choose **one reference source** in advance?

The usual reference pair has probabilities that fall by a fixed factor from one level to the next. This wastes very little energy on bright pulses. It can also [hide a large difference](device.md). We can do better for a guarantee meant to cover every possible level.

## A sharp limit on sensitivity

Call the largest change in a joint event probability on the reference $\delta$. Imagine knowing this quantity, which in practice may require many different measurements. Ask for a rule that bounds changes on other signals by a constant times a power of $\delta$, allowing a factor of one plus the mean number of units in the signal.

**With one optical mode we can use any positive exponent below one-half. No fixed source with finite mean energy can reach one-half.** For two modes the dividing line is one-third. The proof counts how many different ways a device could hide its change. It also gives a reference that attains the best constant for our chosen rule.

For example, allow half a unit on average in the arm entering the device. Choose exponent .4. At each nonempty level $n$ use approximately
$$
 \frac{0.39343}{(1+n)^{2.5}}
$$
with the remaining probability at zero. The reference arm keeps the same levels in a coherent superposition with the signal. If the two full joint output states differ by at most one part per million in trace distance, the difference for **any** signal of mean at most one is at most about 1.16 percentage points. Transmitting more light or proving finer agreement changes the bound.

![For equal mean budgets a power-law probe visits high levels much more frequently than a thermal probe. Finite optimization approaches a constant at exponent .4 in one mode. Other examples become more demanding as the cutoff rises.](probe.png)

## What the instrument could see

At level eight the example gives about **16.2 flags per ten thousand launches** versus **1.02** for the ordinary thermal distribution with the same mean budget. This comparison only needs the number distribution. The stronger guarantee for arbitrary devices uses phase correlations too. A source that merely sends matching numbers and erases their phases cannot even detect a phase reversal on one level.

The difference between the rates is a prediction about **two source designs using standard quantum theory**. A finite source that never visits level 33 cannot test what a device does only at level 33. The full result needs unlimited possible brightness despite its finite *mean*. Preparing the reference, certifying its correlations and measuring its output are different problems.

This study supplies a mathematical limit on what an experiment with light could establish. It assumes the very quantum operations we reconstructed conditionally in [36B](device.md). It offers no evidence of a departure from them.
