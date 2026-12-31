# A clock that only turns forward

[Plan](../RESEARCH_PLAN.md) · [Search](windowclock-protocol.md) · [Proof](windowclock-proof.md) · [Reproduction](windowclock-check.md)

We can dispense with both infinite phase shifts and backwards ones. **Any interval of positive width works in the ideal comparison**, provided the same storage device is used throughout. This is a statement about the range of the control. Accurate inference can still require extraordinary precision.

Picture a point just above a line. Each part of the line takes up a fraction of the view from that point. In our problem the line is the set of real phase settings. An interval that fills nearly the whole view gives good control of the wave response at the point. If it fills half the view, the guaranteed error roughly follows the square root of the original error. If we see just a sliver, the bound can become useless.

![The angle occupied by a measured interval governs the guaranteed precision. A uniform test catches a particular fault more easily.](windowclock.png)

At an error of one part per million in the wave comparison, the resulting bound is about **1.1 parts per million** with both signs and **1,481 parts per million** with one sign. These are amplitude bounds before converting to an energy estimate. In stationary storage, reversing a phase simply conjugates the overlap. One sign then suffices for both. If energy moves, changing the sign need not reverse the order of events.

## A practical distinction

For the [49-path substitution](shortmask.md), turning uniformly by up to one radian gives about 3,220 failures per million. Turning mostly through tiny angles on the same interval gives only 93. The uniform test can separate this fault from ideal storage in [4,167 launches](windowclock-check.md) at our assumed precision.

Catching this particular device is easier than bounding every possible hidden error. A finite grid leaves an uncertainty in our proof. Can we design a finite set of phases that closes the gap exactly?
