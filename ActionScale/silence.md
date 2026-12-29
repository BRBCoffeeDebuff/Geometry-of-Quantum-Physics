# 33X · What is the first change away from silence?

Picture two very weak tones of the same frequency. Turn both down until their amplitudes shrink to zero. The state tends to silence. Now ask a different question. In which direction did the state first leave silence?

Under the [separate delay and smoothing assumptions](ports-proof.md), **that direction has exactly one unit of energy in the calibrated oscillator units**. The two complex wave amplitudes become the two components of the direction. Squared lengths divide the probabilities between the outputs. With 70/30 inputs the direction has components $\sqrt{.7}$ and $\sqrt{.3}$ at matching phase.

This gives the usual one-excitation geometry in an unexpected way. The same sheet that identified a wave energy also gives the continuously controlled family whose first change is a discrete-energy state. The [proof](silence-proof.md) derives the whole ordinary coherent overlap on the accessible set. It assumes quantum rays, the measurement rule, delay generators, speed bounds and a saturated mean. Its unit of action still comes from calibration.

## Why turning down the source is insufficient

To isolate the change mathematically, subtract the silent state and divide by the small amplitude. A knob that only turns down the source does neither operation on state vectors. Its chance of one excitation tends to zero.

An extra instrument can flag a desired component. An ideal test that flags odd totals keeps one, three, five and so on. At mean .1 it accepts 9.06% of launches and about 99.83% of accepted pulses have one unit. The [prior demonstration](silence-protocol.md) shows why actual hardware performance matters. If a different device flags 95% of odd totals and one in a thousand even totals, the one-unit fraction is 98.79% at .1 but only 90.47% at .01. It eventually goes to zero.

![A false flag rate of one in a thousand can defeat the weak-pulse limit](silence.png)

## Has a measurement kept the direction?

Suppose a nondestructive instrument flags **exactly one** total at input mean one. Preserve both paths and combine them in a balanced analyzer. With phases matched, the chance of exiting on the positive side among genuine flags is about 95.83%. If the instrument learns the path and forgets the result, it falls to 50%. The original 70/30 energy readings cannot distinguish these cases. Ordinary quantum interference predicts both outcomes.

For a [prospective comparison](silence-test.csv) retain every launch. Use one external 10 ns gate after the flag, .8 readout efficiency per arm including acceptance and independent .00001 dark probability per arm. Verify recovery and readiness before each launch and lengthen the repetition period as needed. Score exclusive positive and negative clicks $+1,-1$ and all other records zero. Independently bound flag error including multiphoton leakage, state survival, phase, analyzer alignment, crosstalk, gate loss and background to .005 in each predicted **unconditional** mean. If this is infeasible the comparison is inconclusive. The parity examples above do not meet an exact-flag specification by construction.

The [predictions](silence-record.csv) are .269731 and zero per launch. At 547 independent launches reject complete dephasing above .13486548, or reject the ideal coherent prediction at or below it, for these two fixed alternatives. Each one-sided Hoeffding error is below .01 under its corresponding specification. The other phases are held-out calculations. An intermediate visibility could reflect a partial record or imperfections. No instrument has been tested here.

The conventional number expansion is shorter given a coherent source. The extra insight is which part of that expansion follows from the same time geometry. The absolute size of one unit, a guaranteed source and a persistent detector record remain unresolved.

[Derivation and checks](silence-proof.md) · [Prior experiments](silence-protocol.md) · [Research index](README.md)
