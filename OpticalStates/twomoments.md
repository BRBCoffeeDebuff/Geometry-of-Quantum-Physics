# 57Q · Two averages expose a difference that is hard to measure

[Proof](twomoments-proof.md) · [Checks](twomoments-check.md) · [Literature and protocol](twomoments-protocol.md)

**We can drop the demand to check every angle exactly. The price in precision is severe.**

Suppose a screen writes a classical record of a two-path signal before we decide what to measure. Allow any format and any later decision rule. Give the screen only the average information about a uniformly chosen input that it needs for the full family of noisy binary tests. Can it also support a freely rotated analyzer with three evenly spaced lamps?

Use independent uniform input arrows. Some launches go to a two-lamp analyzer and some to three lamps. Rotate the chosen analyzer at random. Record its orientation, the input and the answer. Calculate one average per instrument.

* For the two-lamp test, give extra weight to nearly aligned and opposite directions. This checks how much of the stipulated information is needed just to get those answers.
* For the three-lamp test, reward the alignment of the lit mark with the input. Subtract a second term that measures unusually strong alignment **in either direction** relative to the other two marks. A reader that just picks the closest mark does well on the first part and badly on the second.

At the predicted binary average and the minimum information budget, the three-lamp score cannot exceed **0.4905231**. Conventional probabilities at the same visibility give **0.5000000**. A small miss in the first average relaxes the ceiling by a calculable amount. The [earlier exact theorem](blurredglobe.md) needed just one fixed triangle. Here we use random orientations so that the two averages suffice.

![An angular penalty exposes a gap but a conservative test of the general model requires very large samples](twomoments.png)

At 90% contrast we can now prove an excess of at least $7.52\times10^{-7}$ bits per preparation for the ideal target averages. This is a lower bound on mutual information, not an energy cost. The conservative design needs about $2.34\times10^{18}$ binary trials and $1.50\times10^8$ three-lamp trials. Better designs could use fewer. Even the calibration tolerance on the binary score is discouraging.

**Decision.** Retain this as a mathematical test. For the narrower hypothesis of one specific classical scattering law the [six-input design](sixtrine.md) is far more useful when the preparation and losses permit it. Neither test supports a departure from quantum physics. The alignment of a signal says nothing by itself about the amount of action it carries.
