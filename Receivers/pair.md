# 32A · Ask two receivers at random

[Research record](README.md) · [Literature and frozen test](pair-protocol.md) · [Derivation and apparatus](pair-proof.md)

Our [last counterexample](../Retention/region.md) let a wave trigger a randomly chosen threshold. A single counter then gave exactly the two quiet rates expected for a photon. Can we learn more by carving the recording surface into pieces?

**A cut drawn on a surface does nothing by itself.** If two equal parts of a pulse each supply .4 of a reference exposure, one shared uniform threshold gives an 80% chance of crossing it. With two fresh independent thresholds the chance that at least one fires is only $1-.6^2=64\%$. Requiring arbitrary cuts to preserve the answer **and** the pieces to act independently gives exponential silence. Independence does real work. Even exponential silence by itself leaves open how many reports follow a first trigger.

## A test with much less detector theory

Split one pulse into two equal fields. Choose two out of four receivers at random, independently of the launch. Route one half to each. The idea is to make the halves so alike that each receiver would respond the same way to either one. A receiver can have its own threshold and memory. All four may share noise. We require that a receiver's answer for this launch be independent of which other receiver was chosen.

Imagine writing down the four potential answers. Suppose two would report and two would stay quiet. Of the six possible pairs, four give just one report. With one willing receiver only three pairs do. No arrangement beats **four out of six**. Changing the answers every launch cannot beat it either. This is an application of [known inequalities for preassigned answers](pair-protocol.md).

A single photon is different in standard quantum mechanics. If the left receiver absorbs the photon, the right has vacuum. Either side can miss. With 80% efficient counters and small source and detector imperfections, the ordinary prediction here is **78.24%** exactly one report, above the 66.67% ceiling.

| Four available receivers | Neither | Left only | Right only | Both |
|---|---:|---:|---:|---:|
| Predicted number mixture | 21.436% | 39.118% | 39.118% | 0.328% |
| Coherent light, same mean photon number | 45.285% | 22.009% | 22.009% | 10.697% |
| Random two willing receivers | 16.667% | 33.333% | 33.333% | 16.667% |
| Classical imitation using arm labels | 21.436% | 39.118% | 39.118% | 0.328% |

## Why the two kinds of failure matter

![Possible probabilities for four receivers and minimum arm-sensitive fraction as the number increases](pair.png)

Put misses on one axis and doubles on the other. Each possible number of willing receivers gives a point. Mixtures fill the green region. The predicted orange point falls outside. How far would a model have to go to reach it?

Let a receiver give different answers if it can tell which arm was used. Count how often a uniformly selected receiver would switch its answer on the **same** launch with its other inputs fixed. Using only the single-report fraction requires at least 34.71% such changes. Using misses and doubles separately raises the minimum to **55.82%**. On the graph, extend the ray from zero through the prediction until it meets the green region. The share of the segment between the prediction and the first possible fit is the answer. The [proof](pair-proof.md) shows why spreading partial changes among receivers cannot do better.

Here is a model that reaches it. On 55.82% of launches a shared coin makes **every** station respond only to the left arm or **every** station respond only to the right. On other launches randomly enable one or occasionally two stations, regardless of arm. This reproduces all four probabilities for **every** ordered pair. Each station's local rate stays the same whichever partner was selected. Identical local rates cannot rule it out.

## What a laboratory could say

Choose one of the twelve ordered routes for each herald. Keep both bits, every miss, all local timestamps and the unused stations' records. In 16,384 simulated trials the specified number mixture produced 12,814 single reports. A predeclared cutoff of 70% would reject the equal-input, partner-independent model at the stated systematic tolerance. The labelled imitation passes for the same source by this test. [Apparatus, calibration and limitations](pair-proof.md#how-to-run-and-interpret-the-test) · [Simulated counts](pair-test.csv)

This removes the need for a Poisson response, identical counters or independent detector noise from the **exclusion bound**. It adds a routing requirement. Equal mean power does not certify indistinguishable inputs. A local field polarization, a hidden timing cue, switch electronics or a pre-existing particle in one arm can all invalidate the table premise. Choosing a pair also changes the quantum state delivered to the array. This is neither a Bell test nor a demonstration of a universal action unit. A boundary geometry tells us which answers could have coexisted. The single-excitation input remains an assumption.

**Next question.** Can deliberately randomizing the fields sent down the two paths bound the value of any residual arm label, without trusting the sensitivity curve of the receiver?

## Earlier project result located during the cross-check

[30N, “When doubles are possible”](../Absorption/locality-proof.md#when-doubles-are-possible), already gives the random-pair construction and both the disagreement and penalized ceilings. That earlier study also contains the stronger all-split efficiency result. The part isolated here is the minimum cost of changing a response **between the two arm roles** from the separate frequencies of misses and doubles. It excludes a message about the other address. The original literature checkpoint missed this internal overlap, found on a later comparison with [30O](../Absorption/shuffle.md).

**Follow-up.** [32B](blur.md) quantifies a private optical change and [32C](partner.md) shows why a partner clue must be addressed separately.
