# 29W · An answer at the deadline or a history of answers?

Consider a surface that can display the arrival time of a pulse. Inspect it once every second. A displayed answer must stay visible, and it must be correct. Now inspect it twice as often, keeping the same final deadline and requiring the same chance of a visible answer at every earlier check. Is that just a more detailed look at the same process?

**A simple pointer fails this test.** For two possible arrival times, let the pointer turn gradually from blank toward the correct label. A single read at time one gives an answer on 63.21% of trials. With sixteen evenly spaced reads of the same device, only 9.43% of trials ever give an answer. The early blank checks keep interrupting the turn. This is an example of the quantum Zeno effect.

![Cost rises when a device must preserve first-report times, and repeated inspections suppress the response of a simple pointer](survival.png)

## A recorder that works, at a price

Give each new answer its own empty space in memory. Leave old answers alone. On the unresolved branch, direct part of the wave into the new space and keep the rest available for another attempt. One can build this with ordinary rotations. The [proof](survival-proof.md) gives the least possible rotation for each interval, even allowing more complicated storage and control.

Here is the eight-time example again. After four units of exposure, **10.98%** of trials can have a perfect report. Both reporting devices below achieve that number. They also return exactly the same wave at the checks. Only one provides the entire promised history of earlier reports.

| Checks | Wave alone | First report only at deadline | Preserve ideal first-report times |
|---:|---:|---:|---:|
| 1 | 0.982 | 0.997 | 0.997 |
| 16 | 1.080 | 1.416 | 1.878 |
| 4,096 | 1.083 | 1.444 | 19.404 |

Entries are least total rotations in radians. The wave alone has no reports. Delaying every report until the final interval keeps total rotation finite, but squeezes that turn into an ever shorter time. It calls for a growing peak interaction. Supplying the ideal history instead makes the **total** grow roughly as the square root of the number of checks.

The reason is simple. To give a one-in-a-hundred chance of a fresh report takes about a tenth of a radian. Halving the chance reduces that angle by a factor near $\sqrt2$, while doubling the number of checks. Following a smooth stream of first reports to arbitrarily fine resolution therefore costs unbounded total rotation under the specified readout rule.

## How to try to falsify the bound

Prepare one of two named arrival modes at random. Start with a verified blank register. Check it sixteen times, equally spaced through one exposure unit. Independently bound the joint turning speed by two radians per unit, including the controls between checks. A blank inspection projects onto the entire unresolved space and leaves it there. Count every launch on which **any** answer appears by the deadline, even a wrong answer. Keep the first time, wrong reports, reversals, blanks and missed inspections in the log.

The cap permits at most 22.17% with any answer. The ideal history gives 63.21%, requiring peak speed at least 3.979 per unit. With total probability bias bounded by .005 each way, **12 or more reporting launches out of 25** challenges the prepared state, control cap and inspection rule together. Exact size is at most 0.470% and design power is 95.60% against the ideal. The major risk is a check that itself writes or rotates the pointer. Verify this on independent blank and superposed unresolved states, bound all dead time, false reports and losses over the whole sequence, and include the time spent coupling to the reader. A violation would first challenge these device assumptions.

## What changed

A single compatible record, a permanent history of reports, and a spontaneous irreversible event are different claims. Ordinary quantum measurement theory already predicts the repeated-check effect. A coherent network with separate output memories can reproduce the intensities. An untouched phase screen could give the same wave without recording anything. The angular bound is useful because it can exclude an implementation with insufficient control. It assumes the probability rule and prices neither the external reader nor the action deposited per click.

[Mathematical note](survival-proof.md) · [Predeclared comparison and literature](survival-protocol.md) · [Research record](README.md#29w--an-answer-at-the-deadline-or-a-history-of-answers) · [Single read](pointer.md) · [Ideal recorder](when.md)
