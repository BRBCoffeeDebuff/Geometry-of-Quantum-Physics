# How much or how often?

[One pulse](../ONE_PULSE.md) · [Previous guide](ask-the-other-question.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine two pads that report everything they receive. Send a signal meant for the left pad, then one meant for the right. The intended dark pad is always empty. Now send a balanced signal.

**If the only information reaching the apparatus is one qubit, perfect dark ports rule out two positive readings together. They still allow almost any size of flash.** A device could first choose the pad by an ordinary polarization measurement. It could then draw a random flash size between zero and twice the mean, using a separate power supply. The mean and the choice of pad give no warning that it has done this.

There is a short geometric explanation. A private equal mixture of two opposite balanced polarizations and a private equal mixture of the calibration poles sit at the same center of the polarization sphere. A fixed qubit instrument gives them the same statistics. A split is impossible on the poles, so it must be impossible on each balanced input too. An ordinary bright wave can reveal more than its average polarization. In that case the mixture premise needs testing.

## Change the question when the calibration is imperfect

Suppose the dark pads receive 5% of all calibration energy. Count a launch as shared when it has positive total energy and each pad gets at least one quarter.

| What we know about the total on the balanced probe | Largest share of energy in shared launches | Largest share of all launches that can be shared |
|---|---:|---:|
| Always one unit | 25.33% | 25.33% |
| Half a unit or one and a half, equally likely | 25.33% | 50.22% |
| Empty three times in four, four units otherwise | 25.33% | 6.33% |

The last row keeps all the empty launches. The figures are sharp limits under the stated assumptions, with an apparatus for each row. They are not experimental observations. To see why the answer changes, line up the positive payments from smallest to largest. Count what fits in the energy allowance. A small payment is just as effective as a large one at adding one to the count.

![Energy allowance compared with the cumulative amount used by the smallest launches](lightestfirst.png)

## What geometry contributed

1. [The bounded dial](pursemeter.md) uses the overlap of two perpendicular states to turn pole calibration into an exact limit on middle readings. A meter with four possible readings reaches it.
2. [Four crossings](fourtilts.md) shows how to recover the same test at a chosen calibration using four equal-mean mixtures. It identifies experimentally what an informed control device could reveal.
3. [The two raw deposits](lightestfirst.md) removes the fixed-total assumption. A bound on energy remains. Translating it into a count requires the size distribution or a bound on its fluctuations.

The geometry helps distinguish predictions about a beam from predictions about an individual launch. It assumes an ordinary qubit or specified mixture identities. It supplies neither the absolute energy unit nor a mechanism for writing a record. The pictures live in state space. They cannot establish a shorter route in physical spacetime or a holographic origin for a quantum of action.

The next test asks what would force equal payments from one launch to the next if the apparatus has a finite energy store.
