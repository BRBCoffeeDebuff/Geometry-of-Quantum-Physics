# 45G · A shutter test for two detectors firing together

Suppose the left detector reports on half the launches and the right on half. We still cannot tell whether they always take turns. They could also fire together on half the launches and both stay silent on the others. Splitting each detector's input into more outlets does not resolve this on its own.

**Here is one extra check.** Give a target path X access to both outputs. Add two separate paths A and B, each set to cancel the left-hand wave from X. Neither new path sends anything to the right.

| Open paths | Left port | Right port |
|---|---|---|
| X | Bright | Bright |
| XA or XB | Dark | Bright |
| AB | Bright | Dark |
| XAB | Bright | Bright |

Each pair leaves some port dark. So none of the pairs can give a double report with ideal detectors. Now impose the path-addition test on the **probability that both report**. For three paths, the sum of the pair readings equals the sum of the single-path readings plus the all-open reading, with zero background. Since every probability is nonnegative, all these readings must be zero. In particular X alone cannot produce a double.

![Optimal coincidence sensitivity for the two cancellation paths and the conventional two-photon control for each shutter pattern](doublezero.png)

The green dots on the right show **two** incident photons. Now double reports occur for X and XAB. Every pair is still dark somewhere. The path-addition rule fails for coincidences, as ordinary quantum optics allows.

[Surya and Wallden](doublezero-protocol.md) proved the general zero-probability implication. Our application identifies an arrangement of paths that realizes its premises and quantifies the price in available power. The two cancellation paths take up room. We cannot simply attach them to every strong signal. Also the third difference contains the very coincidence rate being tested. It becomes a predictive explanation only if the path rule has independent justification.

The shortest alternate argument uses a different observation. If the total chance of any record stays fixed when a lossless mixer is inserted, and that chance already equals the sum of the predicted single rates, there is no room for coincidences. That observation is another physical premise.

[Calculation](doublezero-proof.md) · [Instrument and trials](doublezero-check.md) · [Research plan](../RESEARCH_PLAN.md)
