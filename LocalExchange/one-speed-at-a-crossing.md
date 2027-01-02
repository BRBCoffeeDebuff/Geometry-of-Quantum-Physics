# One speed at a crossing

[One pulse](../ONE_PULSE.md) · [Previous guide](one-photon-and-two-answers.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Imagine drawing a line through a field of possible signals.** The detector must say which side the source chose. Close to the line, two opposite answers can correspond to almost identical waves. The distance that matters is how far the *state of the wave* moves for a small change in the source.

## A reference already in the apparatus

Each branch receives nearly the same wave in a short pulse. Exchange the average branch wave with what stays in the center. With this [simple swap](waveanchor.md) the differences show up against a much stronger reference. It gives the best leading improvement from a short pulse, with no training. At duration 8 it can even perform below chance.

A [different array](zerotrace.md) rotates the central reference by an angle computed from the pulse shape and reads one component of each difference. For the specified lossless sweep through duration 4, all output fractions rank the branches correctly, including equalities. For the example in which two different winners produced identical powers, the new pair reads 37.67% and 30.87%. Swap the inputs and the readings swap. One photon yields one random label. Getting the order right in a set of probabilities still leaves the question of what happens in a single trial.

## The cases that remain difficult

Hold a hidden launch fixed and repeat it. Then choose a fresh launch uniformly for the next block. For a 70/30 device at duration 4, unrestricted quantum decision theory gives the following calculated errors.

| Photons in a block | Wrong side of the crossing |
|---:|---:|
| 1 | 23.28% |
| 3 | 17.12% |
| 63 | 4.41% |
| 4,095 | 0.55% |

With two fixed, well-separated possibilities, mistakes disappear exponentially quickly. With a whole interval of possible launches, the [remaining mistakes](zzcopies.md) come mainly from a band that narrows like one over the square root of the number of photons.

![Three pulse settings approach one scaled error once the speed of the state is included](zzlimit.png)

## What the speed means

Measure the speed at which a small change in the hidden share moves the normalized output wave, ignoring any common phase. Call that speed $\lambda$. The [local calculation](zzlimit.md) gives an error of approximately $0.324/(\lambda\sqrt n)$ at large copy count $n$. At the crossing the wave can move in just one tangent direction to first order. After rescaling, all three devices face the same task of finding the sign of that displacement. That is why the three curves meet. The constant has an exact optimization formula and a numerical estimate.

This is a simplification within standard quantum mechanics. It requires phase coherence, a calibrated source and independent copies, with an ideal joint measurement for the best error. It does not explain the source of an action unit, a durable record, a shorter physical path for light or a holographic origin for the measurement rule. A separate receiver could ask for more copies only when uncertain. Counting those requests, including every missed trial, is the next test.
