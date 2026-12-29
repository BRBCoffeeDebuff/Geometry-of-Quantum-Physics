# 41H · Counting bursts without an energy ceiling

A common objection to a counting test is that we might have missed a very bright event. One trial with a thousand quanta contains almost a million ordered pairs. Could a mixer hide all its required pairs in exceedingly rare events?

**The answer is no for this free-stream model at a fixed frequency.** In two first-harmonic modes, a single rate of at least 90% forces a multiple rate of at least 3.34 per million. There is no assumed maximum energy, phase reference or exact exclusion of doubles. The number is a guaranteed minimum. The true best source may fall much further short of certainty.

![Bounds for one to three modes. Artificial rare bursts eventually exceed the source's allowed ratio of factorial moments.](burst.png)

## Why another count is informative

Select a pair at random from a very long record, giving trials with many pairs more weight. Ask how many other quanta came with it. If all pairs occurred in million-quantum bursts, the answer would be 999,998. But in our model, removing two quanta leaves a state differing from the original filled pattern by at most two particle replacements when we undo the mixer. This limits how much more the counter can find. A second estimate covers sources so energetic that the original limit would be weak.

With a mean no higher than 1.1 in the two modes, the upper bound on the average extra count is about 43.53. That still leaves room for rare bursts. Enough room that a plausible false-alarm rate can mask the effect entirely.

## Should we run this comparison?

The earlier [442-trial test](fewpairs.md) used a strong energy guarantee and a phase reference. Removing both makes the test much more demanding. Even one false multiple per million calls for **13.9 million trials** in our design, plus independent calibration. I would first test a controlled source and look for a simpler physical way to make one wave.

The result is a conditional quantum prediction for a particular class of drives. The disk geometry does little work in this last step. Occupation algebra and counting statistics are the shorter explanation.

[Proof](burst-proof.md) · [Checks and proposed test](burst-check.md) · [Screen](burst-protocol.md) · [Index](README.md)
