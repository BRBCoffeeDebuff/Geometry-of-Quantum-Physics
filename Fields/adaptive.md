# 26Q · Can a detector save its effort for difficult trials?

28 December 2026 UTC · [Research index](README.md) · [Prior results and protocol](adaptive-protocol.md) · [Proof and numerical checks](adaptive-proof.md)

Yes. The calculation gives a way to concentrate measurement on trials that are still hard to decide. **At exactly the same average loss of interference, a detector can learn more about the path by responding to what it has already seen.** This is an example within ordinary quantum theory.

The ideal design also illustrates a trap. Ask how much total effort it takes, and the average is finite. Ask for the strongest measurement used on each run, then average those maxima, and the answer is infinite. That difference places a limit on every continuous implementation considered here.

![The fraction still monitored, the difference in yes rates as the cap increases, and the fraction of ideal trials needing an extreme rate](adaptive.png)

## A fair comparison

On test trials prepare the excitation definitely in A or definitely in B. The reader sees only the monitor's stream of clues. Ask it for a yes or no by half a decay time. The score is the difference between its yes rates for A and B. Perfect separation scores 100 percentage points. An independent coin scores zero.

On other trials prepare both paths together and ignore every clue. Require the **same fading of interference throughout the experiment**. This ensures that a simple increase in overall measurement strength cannot explain an advantage.

| Design | Difference in yes rates |
|---|---:|
| Best continuous Gaussian monitor with strength set independently of the clues | 68.27 points |
| Adaptive design with twice the reference rate available | 62.58 points |
| Adaptive design with four times the reference rate available | 71.79 points |
| Ideal adaptive design, or a single abrupt probe at the end | 79.51 points |

[Calculated results](adaptive-cost.csv) · [Simulated test of the fourfold cap](adaptive-rates.csv)

## What the controller does

Picture a point walking between two lines. Moving right means the evidence favors A. Moving left favors B. The controller stops spending effort on a trial when the point reaches either line. The distance to the lines fixes the confidence of the final call.

That simple stopping rule alone leaves too much interference. To match the required curve, the monitor must work faster on the trials that have yet to reach a line. As time runs out, fewer and fewer trials need help. A very small fraction need an extraordinarily high rate.

With a cap of four, 18.4% of trials still need a decision when that cap is reached. This particular controller then freezes its answer based on the sign of the evidence. The device spends the remaining time applying the ordinary amount of dephasing, with no new clues used. At a cap of two it stops trying too early and does worse than the simplest monitor. The best controller at each finite cap is an open question.

## What can be proved

The strongest possible contrast requires all trials to end with exactly the same absolute confidence. For this example it is about 89.75% for the chosen side, never full certainty. Even very close to the deadline a little information must still arrive to keep the interference curve on schedule. To finish at one of two exact confidence values, a few remaining trials must make large changes in that tiny time.

The [proof](adaptive-proof.md#4-every-exact-implementation-needs-infinite-mean-peak) shows that the resulting infinite mean peak is unavoidable for continuous evidence obeying the stated local rate bound. For a large finite cap the best possible shortfall is proportional to the reciprocal of the cap, within constant factors. This is a statement about measurement rate. A wattage or energy budget needs a model of the actual apparatus.

## Where the geometry stands

A straight coordinate for accumulating evidence and a pair of stopping lines explain the distribution of effort. They simplify the controller design. They do not tell us why one random stream of clues happened. The quantum probability law still supplies that stream. Changing the speed at which the point moves is an apparatus operation. Nothing in the comparison requires light to minimize a distance in an additional time dimension.
