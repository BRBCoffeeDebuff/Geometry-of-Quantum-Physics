# 27F · Does a detector keep the same rule inside part of a pulse?

[Research record](README.md) · [Prior work and frozen test](halves-protocol.md) · [Proof and uncertainty](halves-proof.md)

Imagine a pulse with sixteen equally strong flashes. One flash leaves a mark. The detector can tell how much of the pulse has passed. Must it choose each flash equally often?

**No.** Here is a device anyone can simulate. Pick the early half with a 40% chance. Inside the chosen half, pick its early half with a 40% chance. Keep going until one flash remains. You can make all the choices in advance, then wait until the energy meter reaches the chosen part. This works in chronological order. It works exactly the same way inside either half at every scale.

Try a different grouping. Of all the marks, 64% fall in the first twelve flashes. If the same rule works inside those twelve, 64% of those marks should fall in the first nine. That would mean **40.96%** of all marks. The device gives **43.84%**. Counting the marks at the ends of windows 9 and 12 exposes the discrepancy. Testing only the halves would miss it.

![CDF of marks and three diagnostic tests for a fair device, a biased device and a detector with two thresholds](halves.png)

A second device fires when it has crossed **both** of two independent uniformly placed thresholds. The chance of firing by fraction $x$ is $x^2$. It passes the nine-of-twelve test exactly. It fails when asked to repeat its rule in the second half. A simple test against equal frequencies could detect bias more directly. These comparisons tell us **which assumptions about repeating the law are doing work**.

## What survives

Use a single detector and allow every pulse shape. Assume that only the fraction of total classical strength already delivered matters for the chance of a mark so far. Require one mark and positive chances in both halves. If the same normalized law holds within each half, at every cut, the single extra nine-of-twelve comparison forces the probability of a mark by **any** cut to equal the fraction of strength delivered. The [proof](halves-proof.md) does not require a smooth density or a fair coin at the start. The biased alternative is a known mathematical distribution.

Ordinary single-excitation quantum mechanics gives the answer in one line. For a normalized pulse with amplitudes $a_j$ in disjoint time bins, projection onto the first $k$ bins gives $\sum_{j\le k}|a_j|^2$. A classical meter reads the same fraction of energy at fixed frequency. Converting that reading into one random event needs a detector rule.

This argument trades [Note 20's insensitivity of each port to changes elsewhere](../TemporalPaths/weights.md) for insensitivity to the shape and history of the pulse at fixed cumulative strength, plus conditional repetition. Neither set of conditions follows from a shorter path for light. We still assumed one mark, known total strength and the correct wave components. No action spacing follows.

## What would a counter measure?

Record the index of the mark on every source trigger. Use a local, independently calibrated equal-strength train. Calculate all three comparisons from the same histogram, with joint uncertainty. A missing or multiple mark is a separate outcome and challenges the ideal device premise. Do not discard it. The tests below use ideal simulations. Extending them to a real source needs a calibrated response to empty and multiple excitations, dead times and misassigned windows.

| Simulation, 100,000 launches each | First half error | Second half error | Nine-of-twelve error |
|---|---:|---:|---:|
| Equal probabilities | 0.16 | 0.12 | 0.02 |
| Biased halves | 0.09 | 0.20 | **3.04** |
| Two thresholds | 0.09 | **12.37** | 0.11 |

Absolute errors in percentage points. A simultaneous 99% rule flags values above 2.00 points including an assumed calibration allowance. [Window counts](halves-bins.csv) · [Tests](halves-tests.csv) · [Code](halves.py). No laboratory data.

**Next question.** Can a wheel that advances as the pulse arrives supply a rule for both the time of the mark and the amount it records? Compare one turn with two before assuming an answer.
