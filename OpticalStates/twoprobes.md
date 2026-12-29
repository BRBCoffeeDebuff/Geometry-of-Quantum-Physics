# 42K · Two bits from two windows

[Proof](twoprobes-proof.md) · [Instrument and data](twoprobes-check.md) · [Literature and design](twoprobes-protocol.md) · [Index](README.md)

Give two receivers a common convention for what counts as positive. Each listens in its own window. It adds up the signed field, giving the middle of the window more weight than the ends, and keeps just the sign of its answer. The first wave can be gone by the time the second receiver starts. The first receiver has to save one bit.

Now randomly reverse both waves together on half the launches. Each receiver sees an even split of positive and negative signs. Neither can tell whether the two waves were made with equal or opposite signs. They have to compare their records.

![The two fixed probes perform almost as well as the best linear comparison. The agreement rate changes despite perfectly balanced individual signs.](twoprobes.png)

For the example with loss and noise on the right, equal waves agree about **58.4%** of the time and opposite ones about **40.3%**. The blank itself gives 49.1%. That small difference from half matters when the wave is weak. A detector whose polarity drifts can erase the whole effect.

## Two questions with different answers

1. **How different from a blank are the two signed waves?** The left panel uses deterministic shifts and analogue readings. Comparing *how different* each is from a blank gives almost the same score for distant windows. The small difference falls as the inverse square of separation.
2. **Do the signs agree?** The right panel uses two bits after the common flip. The sign information survives at large separation as long as the two receivers maintain their orientation. A difference of two distances to the blank discards useful information.

The first calculation gives an operational alternative to the [two-region relative entropy](twowindows.md). With analogue readings one can also estimate the signed product by subtracting the blank correlation. For a reproducible real wave this determines its whole history up to an overall sign, even at the modest regularity of a square-integrable field. Two bits at a single fixed threshold do not generally give the same reconstruction.

The same paired readings can be produced by classical waves and correlated Gaussian noise. They show how to recover a relative sign from local records. They give no evidence by themselves for a particular microscopic origin of vacuum fluctuations or for an action quantum.
