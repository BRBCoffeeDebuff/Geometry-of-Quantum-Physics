# Choosing before the pulse ends

[One pulse](../ONE_PULSE.md) · [Previous guide](the-price-of-forgetting.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose you must pick a point on a line before you see the last few pieces of evidence. If you pay the square of the distance between your choice and the answer, your best choice is the average. You will still pay for the spread around that average.

This familiar rule turns up inside a quantum receiver. We did not put in a squared-distance penalty for the apparatus. Its only instruction was to rule out one of three phase settings, and each wrong answer counted as one error. The squared distance emerged from asking what the receiver can still do after it has forgotten part of a wave.

## How much of a pulse must the receiver remember?

The sender puts one of three equally spaced phases on a weak pulse. A second, brighter wave gives the receiver a reference for comparing phases. In each half the receiver can count the total photons in both waves while preserving how the waves interfere. It must save what it needs from the first half before the rest arrives.

* [Three coherent levels](lastphoton.md) suffice to match the best joint reading exactly. The labels differ by thirds of a turn, so grouping the possible signal counts by their remainder after division by three preserves the useful phases.
* [Two levels and ordinary information](the-price-of-forgetting.md) can come close. The final reading matters enough that the same saved qubit can give very different error rates.
* [A qubit and one ordinary bit](thresholdcurve.md) already suffice to preserve the precise boundary at which the joint receiver can first avoid mistakes entirely. To do the best just short of that boundary under the same promise, three ordinary flag values are necessary.

![A line between two points on the curve preserves the boundary. The best local accuracy comes from the three green corners.](thresholdcurve.png)

## Why it pays to aim short

The number of reference photons fluctuates. Some pulses contain so much information that mistakes can be avoided entirely. Others contain too little. For bright references and a suitable signal, the pulses that cause most mistakes are those that fall just short of the boundary.

The receiver can set its first operation for a particular shortfall. Even a fractional target is allowed because this is a knob setting. The actual counts remain integers. Near the boundary the extra cost of saving just a qubit is proportional to the **square of the difference between the target and the actual shortfall**, weighted by the shortfall and by how often that ending occurs.

For a half-photon signal, equal portions and the boundary halfway between counts, the best target in the limit is roughly 25 photons short. Aiming at the boundary itself makes the leading extra cost about three times as large. [The proof](memoryprice.md) covers *every* qubit device that first records the early total, even with unlimited ordinary data. Its main point is the price of the uncertainty about the ending. A device that already knew the ending could set a different target on every trial.

![The calculated lower bound approaches what the receiver achieves. The parabola has its lowest point about 25 photons short of the boundary for the example in the text.](memoryprice.png)

## A warning about the numbers

At 256 mean reference photons, the new target actually performs worse. At 4,096, it cuts the relative penalty from 0.0688% to 0.0225%, but the joint error is already below one per trillion. Counting enough mistakes to see the improvement would be extraordinarily difficult. [Finite comparisons and two corrected mistakes](shiftedtarget.md) · [Why a simple final reading works](brighter.md)

For an attainable test the earlier question is more useful. Can a coherent memory beat two separate measurements that exchange ordinary messages? The [2,992-launch design](fullpulse.md) addresses that larger gap. It depends on a stringent calibration and remains a proposal.

## What the geometry explains

There are now three distinct minimizations in the story.

| What is varied | What is minimized | What this explains |
|---|---|---|
| An extension of a recorded wave into an auxiliary half-plane | Integrated squared gradient | [A continuous action of a time history](what-one-delay-fixes.md) |
| The weights on possible preparations | An imbalance of axis lengths | [The best pure-state exclusion error](weightspectrum.md) |
| A receiver setting chosen before the pulse ends | A weighted mean squared distance | [The leading error from limited memory](memoryprice.md) |

The first is a boundary description. The last two concern information and apparatus choices within quantum mechanics. None shows that a light ray takes a shortcut through time. Counting a squared error in the last row does not derive the quantum probability rule in the middle row.

The remaining optical question is whether keeping the phase relation between *different* early counts can lower the price. The more fundamental question is why a detector should make a discrete record at all. [Earlier work on adding two readings](two-readings-one-total.md) obtains a count law under extra assumptions about independent sources and what an instrument can infer about brightness. A continuous boundary action alone has yet to supply those assumptions or a universal unit.
