# 59H · A tiny leak can hide a larger saving

[Proof](unequalport-proof.md) · [Checks](unequalport-check.md) · [Literature and protocol](unequalport-protocol.md)

Keep the meter fixed between a calibration and a measurement. Calibrate on three equally bright paths. Then set their shares to 20%, 75% and 5%. Even if every pair retains exactly half its interference, the [linear bound for equal inputs](unusedport.md) can fail badly on this second preparation.

Here is a case with a small change to a meter that usually gives either a complete answer or silence. The unused light on the equal test is 0.0000860 of the input. The saving in squared pointer movement on the biased preparation is about 0.000890. Tuning the inverse splitter for that preparation makes the leak even smaller, about 0.0000172.

![A perturbation changes the price to first order and the optical leak to second order](unequalport.png)

The reason is that a small preference in an inconclusive answer can change the price to first order. An optical null measures the **square** of a small amplitude error. A tenfold reduction of the perturbation eventually reduces the leak a hundredfold.

There is a useful limit. For any fixed number of paths above two, a small equal-input leak still forces the possible saving to shrink at least as fast as its square root, uniformly over preparations. The [proof](unequalport-proof.md) gives a conservative constant. The square root cannot generally be improved. A claim based on perfect darkness needs a precision calculation before it becomes a practical constraint.
