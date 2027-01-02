# 59J · When a meter needs more than 100% of the runs

[Proof](pricegap-proof.md) · [Checks](pricegap-check.md) · [Literature and protocol](pricegap-protocol.md)

An optical device that reached our [earlier bound](mixedport.md) stopped working in part of the eight-path calculation. At one setting it needed to operate on 134% of the launches. Could another device do the same job?

**No.** The measured light outside the full recombination limits how much can still interfere with the original wave. Using that fact a second time raises the minimum price.

Try eight equal paths. Wash out the mean interference and allow up to 60% of the input at the unused outputs of the test guided by the report. Price a report by the sum of the squared changes of its eight shares.

| Calculation | Price |
|---|---:|
| Earlier lower bound | 0.046891 |
| Stronger lower bound | 0.069569 |
| Constructed meter | 0.070515 |

![Lower bounds and the unresolved width for eight paths](pricegap.png)

The orange rings nearly hide the green curve. The small separation is real. We can prove the new bound is still unattainable at this setting. The exact minimum remains open, with a [rigorous interval narrower than 0.000948](pricegap_exact.py). A programming error initially assigned the wrong overall direction to one of the signed examples. Reconstructing the actual amplitudes exposed it. The interval is checked independently with fractions.

The result matters for the limits of a proposed experiment. The remaining gap is far smaller than the error of a modest optical run. At low unused light the [previous formula](mixedport-proof.md) is already sharp. The more immediate problem is whether we can test a device without knowing the exact probabilities implied by each report.
