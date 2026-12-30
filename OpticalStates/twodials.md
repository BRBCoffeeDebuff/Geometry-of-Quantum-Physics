# One dial, three signs and a quarter turn

[Plan](../RESEARCH_PLAN.md) · [Prior work](twodials-protocol.md) · [Derivation](twodials-proof.md) · [Experiment](twodials-check.md)

Three receivers share the same dial. On a launch, each reports plus or minus, or fails to give a valid sign. The [source we want to test](phaseprice.md) has an unusual property. Pick any pair and its full state is a mixture of separate local states. Can all three records together come from three ordinary arrows?

Suppose each receiver gets an arrow of length at most one. Its projection on the dial is its mean sign. Once the arrows are fixed, the three receivers make their choices independently. The arrows can point in different directions, can have arbitrary shared randomness and can know everything about the light source. They have to be set before the dial choice.

## Try it with two settings

1. Point the dial along the intended phase. Multiply all three signs. Ideal quantum mechanics predicts an average of **9/16**.
2. Turn the dial a quarter turn. Multiply each pair of signs and average the three answers. The prediction is **1/2**.

Add them. An arrow explanation permits at most one, because a large component along the first direction leaves less room for a component along the second. The target gives **17/16**. No assumption about the number of source modes or the way the source responds to phase is needed for this limit. One setting alone could never suffice. A source could choose signs in advance and simply point the arrows along that one axis.

![The fixed test detects a gap near alignment. Rotating the test can hide the difference. The collective and separate scores respond differently to loss.](twodials.png)

A better use of the same signs gives a larger gap. The [experiment](twodials-check.md) gives a score to every launch, including those where something was missed. The alternative, holding one receiver fixed while the other two turn, also works. It needs more launches under the specified error budget.

## A failure to remember

Keep the axes perpendicular but rotate both through 45 degrees. A single random arrow shared among all three receivers now reproduces **every** ideal sign probability at the two settings. A null result at the wrong angle would have been misleading.

This checks a rule for how a boundary record is made. The optical device still needs three carriers, coherent control, detectors and calibration. Conventional quantum theory supplies the predicted difference. No physical run has been performed.
