# 45E · What can a dark output tell us about a bright one?

In [the previous argument](thirdbeam.md) we assumed that the detector responds the same way whenever different paths add to the same wave. Can we get by with much less knowledge of the detector?

Suppose we know **only one value** of its response in advance. Whenever all the wave arrows cancel, the selected event never occurs. Also suppose that single paths and pairs account for the whole rate, that the same path contributions keep their individual and pair responses when we change the rest of the apparatus, and that a common phase shift makes no difference.

**In the range where cancelling partners fit, the detector has to follow a squared-length rule.** Its response to a single arrow shorter than half the available length is a fixed number times length squared. For a pair, the response is that same number times the squared length of the sum if there is enough room to cancel the sum. The conclusion extends to larger collections whose pairs each pass this test. Four equal aligned paths can even test the full bright output. The coefficient is still a calibration.

### Why darkness matters

Imagine a combination of paths that is dark on its own. Add a very weak probe and reverse its sign. A hidden interaction with the dark combination would reverse too. If it were big enough, one of the predicted probabilities would be negative.

The trick is to repeat the argument with ever weaker probes. A comparison of two dark triples shows that the probe's own chance falls faster than the putative hidden interaction. Eventually even a tiny hidden interaction would drive the chance below zero. So the interaction must vanish. That lets us replace a pair by its sum, where the test fits.

The proof requires **at most six paths at once** and access to arbitrarily small amplitudes. We have not proved that six is the smallest possible number. A calculation with finite resolution gives bounds instead of equalities.

![Two detector responses that agree at every cancellation and both endpoints, and finite bounds on a hidden interaction as the probe becomes weaker](darksum.png)

### Where the argument fails

Set the total budget of lengths to one. A single path of length 3/4 would need another 3/4 to cancel it. No such test fits. The orange and blue curves agree for all exact cancellations, even when we allow any number of paths. Both agree again at full strength. At 3/4 they predict **53.125% and 28.125%** before detector losses. These are two mathematical rules for a selected event. We have no evidence for the orange rule.

The improvement is that a condition on darkness now explains some bright probabilities. It leaves a central question. What physical principle makes the rate of a calibrated path or pair independent of the apparatus around it? And why does one launch produce a permanent record of a fixed amount? Neither follows from this test.

[Proof and error propagation](darksum-proof.md) · [Numerical constraints and instrument](darksum-check.md) · [Known regularity results](darksum-protocol.md) · [Research plan](../RESEARCH_PLAN.md)
