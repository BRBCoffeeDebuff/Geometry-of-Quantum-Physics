# 44Z · How many tones do we really need?

We just used infinitely many perfect tests to predict the reading halfway between two tones. Try a finite question. Suppose the sorter has three ports. Its **whole** impulse fits into three quarters of a beat period. Check 24 equally spaced tones. At each, at least 99.999% of the input reaches the assigned port, in cyclic order.

**Halfway between the middle pair, the first port must receive between 43.55% and 45.33%.** The ideal three-path construction gives 44.44%. The [longer device](teeth.md) that passed every integer test gives 33.33%. We can separate these predictions even though exact recovery from a finite list failed.

![More tones control unmeasured frequencies. A small shift produces a halfway error proportional to the square root of the peak error.](fewteeth.png)

Why does the bound stop improving? Imagine nudging an arch sideways. The height at the old peak barely changes. On the hillside the height changes at once. A halfway reading can therefore move much more than any of the peak readings. Adding more peaks cannot remove that particular error.

We can loosen the calibration. Sixteen tones accurate to 99.99% give an error below 2.90 percentage points under the same deadline. At the other extreme, even a perfect comb leaves a large ambiguity if we allow one **full** beat period.

The main practical difficulty is independently verifying the last echo and calibrating extremely low loss. A narrow coherent source and calibrated power meters can probe this wave effect. Counting individual excitations would be expensive. Neither method can distinguish ordinary wave propagation from the distance calculation here.

[Bound and counterexample](fewteeth-proof.md) · [Measurement costs and code](fewteeth-check.md) · [Screen](fewteeth-protocol.md) · [Research plan](../RESEARCH_PLAN.md)
