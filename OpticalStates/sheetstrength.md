# 56Q · One strength for every frequency

[Proof](sheetstrength-proof.md) · [Checks](sheetstrength-check.md) · [Literature and protocol](sheetstrength-protocol.md)

The [midpoint law](localblank.md) left a knob for every frequency. Here is one way the geometry of the sheet can tie them together.

Draw a row of equal time bins around a loop. Compare two neighboring bins. Some distance away, compare a different neighboring pair. Move an infinitesimal step into the sheet. Suppose the changes in those two comparisons have zero covariance to first order in the step, wherever the disjoint pairs were placed. Then **one noise strength controls all the nonconstant frequencies**. The faster the frequency, the smaller the variance of its coefficient. After differentiating the wave, the noise power instead rises in proportion to frequency.

There is a catch when time is continuous. Even a derivative of completely local noise is local. It can add extra high frequencies while passing every separated-window test. One more requirement suffices. At a fixed depth the average over the first half of a period minus the average over the other half must have finite variance, even as the edges of the gate become sharp.

![One step-like reading exposes derivative noise through an increasing variance. A triangular reading stays finite.](sheetstrength.png)

For example, a mode three times faster must now have one third of the variance. The previously allowed ratio 0.1 fails. **The common strength is still free.** Measuring it once gives predictions across frequencies in this model.

This is a conditional route from a minimum to the frequency dependence of vacuum-like noise. The condition concerns fluctuations in a very thin layer, not ordinary optical readings at separate times, which can be correlated. No one has measured a depth into this mathematical surface. Conventional free-field theory already gives the same spectrum. A classical random field has the same symmetric statistics here.
