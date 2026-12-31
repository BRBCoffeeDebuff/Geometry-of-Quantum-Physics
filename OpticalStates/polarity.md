# 42L · Calibrating two receivers with the source off

[Plan](../RESEARCH_PLAN.md) · [Prediction and prior work](polarity-protocol.md) · [Proof](polarity-proof.md) · [Tests](polarity-check.md)

A pulse has two lobes. Each receiver records whether its lobe points up or down. Flip the wires at one receiver and every conclusion about relative sign is reversed. Could the two receivers agree on a convention before we send a pulse?

In the free field model used here, each receiver sees fluctuations with the source off. The two readings tend to point in opposite directions a little more often than they point the same way. Estimate this tendency on repeated blanks. If same-sign readings win, reverse one convention. We still have no way to choose which receiver defines positive. The action of the pulse needs only their **relative** sign.

For example, at a separation of four window half-widths with 80% efficient probes, the two agreement rates are 49.118% and 50.882%. About **17,400 blank pairs** suffice for a 1% chance of choosing the wrong convention under this model. Keeping both amplitudes cuts that to about 7,050. An unknown shift of one percentage point in the agreement rate could hide the effect completely.

![Left, independent blanks needed for two endpoint measurements grow as separation to the fourth power. Right, an array of intermediate receivers trades extra readings for fewer blank preparations.](polarity.png)

Why does this get difficult so fast? Double a large separation at fixed width. The small correlation falls by a factor of four. Reducing sampling noise by four takes sixteen times as many observations. Even a collective quantum measurement of everything in the two windows has the same fourth power limit. The lower curve on the left is an information bound. The best possible constant is still open.

Change the apparatus and the conclusion changes. Place receivers at regular intervals, determine each neighboring pair's relative sign and multiply those signs along the chain. The right panel counts the extra bits too. This works only if all receivers keep stable conventions, the blank model is independently trusted and the intermediate windows are accessible.

[42K](twoprobes.md) needed reference alignment to recover general signed products. The blank can supply it under these assumptions. A known pilot can be far cheaper. The method does not choose the direction of time, explain vacuum fluctuations or select an action unit. The observed signs also admit a classical Gaussian wave description.
