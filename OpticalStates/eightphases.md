# A single wave shape and eight phases

[Plan](../RESEARCH_PLAN.md) · [Precedents](eightphases-protocol.md) · [Derivation](eightphases-proof.md) · [Data and proposed trial](eightphases-check.md)

Suppose the desired preparation has one excitation in a known pulse, with every other path empty. Send a reference pulse of the same shape to the detector. Turn only its common phase. Ask how often **all** outputs stay quiet. A shared phase standard between source and probe can help with general states. For this target we can let a random phase choice erase unwanted interference.

At the best brightness for the probability gap, a complete sweep of the dial gives **34.38%** silence on the target and at most **24.31%** on an input entirely outside it. Why these numbers? A coherent probe contains components with zero, one, two and more excitations. At this brightness the one-excitation component is the largest. Its two nearest rivals have equal weight. Averaging a full circle makes the unknown input contribute an ordinary weighted average of those numbers.

![One excitation beats all the others between strengths one and two. Increasing the number of phases sharply decreases the maximum hidden population.](eightphases.png)

## What if the dial has stops?

An eight-position dial misses interference between components separated by eight excitations. The one-excitation component can interfere with nine, seventeen and so on. The reference has very little weight that high. This gives a precise limit to the error.

| Equally spaced phases | Least possible target population with exact target readings |
|---|---:|
| 2 or 3 | 0% |
| 4 | 80.57% |
| 6 | 99.23% |
| 8 | 99.9787% |
| Continuous uniform phase | 100% |

Every row has a matching construction. No finite set of coherent probes can settle this target exactly against arbitrary states. The 99.9787% statement needs exact probabilities and perfect settings. A [finite test](eightphases-check.md) with 6,993 launches instead compares the target against population at most one half with stated error allowances.

This is simpler than measuring an entire [sphere](dimsphere.md) when the pulse shape is known. It also shows the limit of this success. The argument assumes a quantum one-excitation state, calibrated optical amplitudes and the rule for joint silence. It tells us how to recognize a candidate unit of excitation. It leaves the physical origin and size of a detector's action exchange unexplained.
