# The brighter port and the photon

[One pulse](../ONE_PULSE.md) · [Previous guide](count-the-visits.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Imagine a receiver tuned to 70/30.** You can inspect both output intensities perfectly, or you can send one photon and see which counter fires. Would those two procedures pick the same side? Try a wave split 51/49. The first side is always brighter. In ordinary single-photon optics it loses 49 times in a hundred on average. Close to a tie that gap between the two questions dominates the experiment.

## A very short geometric rule

The original [routing model](../PhaseRouting/README.md) ranks two ratios. In the binary case the comparison reduces to
$$
 \frac{x}{p}<\frac{1-x}{1-p}\quad\Longleftrightarrow\quad x<p .
$$
Take a fresh uniformly distributed share $x$ for each trial. Then a length on the unit interval, the distance from 0 to $p$, gives the fraction of first-side wins. That part is already known. How could the waves themselves tell us which interval we landed in?

Let two waves drift apart in phase by $a(p-x)$ and combine them a quarter cycle apart. This **changes the apparatus**. We have supplied a coupling to the two numbers $p$ and $x$. With $0<a<\pi$ the sine of this angle has exactly the right sign. A positive difference makes the first port brighter. A negative one makes the second brighter. The [direct calculation](twodrifts.md) uses two complex amplitudes and a fixed mixer. It drops the central oscillator and reset. It also drops their proposed mechanism for depositing action.

![A nearly tied pair can give the right order of intensities while its count rate is biased](twodrifts.png)

## Why the exact rate fails

For the same response at every gain, call the first-answer probability $f(p-x)$. Turn the gain nearly to zero. The device then samples almost the entire negative half of the difference range. To give zero first answers in the limit, it must give zero there almost everywhere. Turn the gain nearly to one. The same argument forces the probability to be one on the positive half. **Only a step can reproduce all the target rates.** Every bounded continuous rule for this difference alone fails. Tuning just the 50/50 setting misses this problem entirely.

The adjustable controls here were chosen to minimize the largest rate error over all gains. In the last row the phase advance per visit was fixed in advance.

| Readout | First rate at 70/30 | Largest absolute rate error |
|---|---:|---:|
| Direct standard analyzer with gain in the amplitudes | 70% | 0 |
| [One phase drift](twodrifts.md) | 67.72% | 13.77 points |
| [Two identical drifts with mixing](twinphase.md) | 68.24% | 12.98 points |
| [Seven half-turn visits](halffringe.md) | 69.73% | 6.15 points |

With seven half turns the first rate at 1/99 is still 6.20%. At this fixed phase scale an eighth visit cannot improve the worst error. Two visits can improve on one when we allow the duration to change. That improvement takes about 69% more total interaction time.

Ordinary quantum mechanics predicts every row from its own preparation and transformations. The top row already supplies $\sqrt p,\sqrt{1-p}$ and a measurement in that basis. The others supply a relative phase, a random share, a duration, calibrated mixing and a binary measurement. The geometric comparison makes one ordering transparent. For predicting counts the top row uses fewer assumptions.

## Could we wait until the answer is clear?

Return to the original sweep and allow a photon to revisit it and its inverse. A receiver can release strong signals to counters early and keep the ambiguous part circulating. If that remaining wave is lost, all the receiver remembers is how long both counters were silent. [Counting every loss](zzsilent.md) proves that this costs accuracy compared with keeping a separate intermediate reading. [A twelve-mode design](zzthin.md) shows the tradeoff without an exponentially branching optical layout. In the six-stage simulation it reaches 2.26% disagreement with the hidden label without loss, with as many as 1,655 visits. This disagreement is a different statistic from the rate errors in the table. Even at zero rate error, individual guesses can be wrong.

## What remains of the time and boundary picture?

A clock controls how far the **relative phase** turns. A history stored on a boundary could in principle retain more information than the final two powers. To change this conclusion a proposed holographic readout must specify what extra variable it retains, how the receiver couples to it and what would be measurable. A record giving only the same signed difference obeys the same obstruction. None of these calculations establishes that light takes a shorter spacetime path, explains why a photon is supplied or derives a universal action step.

Next compare receivers at equal **total time in the interaction**. A visit count alone cannot tell us whether the additional controls earn their cost.
