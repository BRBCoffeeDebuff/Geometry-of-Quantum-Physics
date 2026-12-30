# 48A · Reading a sum without knowing its schedule

[Proof](sumwave-proof.md) · [Tests](sumwave-check.md) · [Prior work](sumwave-protocol.md) · [Plan](../RESEARCH_PLAN.md)

Suppose we push a needle by two divisions early and three later. The meter should say five, just as if the whole push came at once. How much does it cost to make one reader work on **every allowed total**, including repetitions?

A [long wave with gentle ends](onepacket.md) can add all the pushes. It gives each possible time equal weight. There is a second design problem. The reader must distinguish many different totals using that one wave. That brings back the [momentum circle](foldedruler.md).

* For just two opposing signs one can put weight at opposite points to cancel one rotation.
* For every allowed sum we need cancellation after any whole number of turns. The weight spread around the circle must approach uniformity.

![With increasing time bins a long packet approaches the minimum excitation per possible bin and bounds the error uniformly over all calibrated sums.](sumwave.png)

With a step of one in coherent displacement units, the minimum initial excitation approaches **.82247 per possible time bin**. The two signs separated by the same step in [47Z](onepacket.md) required .61685. Even if each contribution can be only two or three, repetitions make neighboring totals possible and the first price still applies.

## Why that is not a derivation of an action quantum

The rule demands exact names over unbounded totals. Allow continuous readings within a tolerance and the spacing argument fails. A fixed amount of action could be converted to a displacement only through an independent calibration. We do not derive the conversion.

A very small error demonstrates the risk. Give the last time bin .2% extra gain. Five hundred divisions placed early then read 500. Placed late, they read 501. The same nominal total has acquired a different label.

There is another gap to investigate. A needle can read five in both cases while the rest of the apparatus remembers when the pushes happened. Recombine an early and a late alternative coherently. Will the interference survive?
