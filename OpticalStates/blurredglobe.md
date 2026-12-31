# 57P · Does imperfect contrast remove the information cost of a third answer?

[Proof](blurredglobe-proof.md) · [Checks](blurredglobe-check.md) · [Literature and protocol](blurredglobe-protocol.md)

**Even a very faint pattern can distinguish two exact theories. Whether an instrument could see the difference is a separate question.**

Imagine writing a point on a globe, then covering the source. A reader can choose any dividing plane through the center and announce which side holds the point. A fuzzy pattern of points suffices to reproduce every noisy two-way qubit analyzer. We measure the cost of writing the record by how much it tells us on average about a uniformly chosen input direction. We include any extra information shared with the reader.

Now allow one alternative instrument with three equally spaced directions around an equator. Can the same record reproduce all its rates at the same contrast?

**At the minimum information needed for the two-way tests, the three-way contrast reaches only $\sqrt3/2$ times the binary contrast.** A simple reader achieves that. Pick two of the three directions at random, compare both with the point and return the closer one. Choosing the closest of all three fails. The [two simple recipes](tworules.md) reach the same guaranteed fraction for any finite number of answers.

For example, set binary contrast to 90%. An economical record needs about 0.92504 bits of mutual information. A three-way instrument at 90% should send an aligned input to its matching lamp with probability $(1+0.90)/3=0.63333$. The highest contrast compatible with the entire three-way pattern at that information cost is about 77.94%. Its aligned probability is 0.59314. A single rate alone does not give this limit. The nearest-of-three rule even overshoots 0.63.

![Left, the ceiling for equal three-way spacing compared with the desired contrast. Right, angular information becomes very weak at low contrast.](blurredglobe.png)

The conventional calculation multiplies the state direction by the visibility and takes a dot product with each analyzer direction. It has no requirement to write a classical point first. That extra step is what we are testing. We allow arbitrary records, including ones with auxiliary random numbers. At fixed positive contrast the exact joint task costs strictly more information, even if we consider ever more elaborate approximations to the minimum.

**Limit for an experiment.** At low contrast the calculation uses features far below realistic accuracy. We have proved a positive excess for fixed exact targets, without estimating its size here. A finite set of imperfectly calibrated rates cannot certify the hypothesis of minimum information. There are no new experimental observations. Nothing in this argument determines the action received in one event.
