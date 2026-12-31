# 52U · What a perfectly dark output saves

[Proof](darkclock-proof.md) · [Checks](darkclock-check.md) · [Literature and protocol](darkclock-protocol.md)

A clock adjusted to the right pace can keep one exit completely dark. Even a few signals there are then informative. Combining this clock with the test of relative rotation on every launch wastes that advantage. The genuine pair itself sometimes fails the combined test.

Try the two measurements separately, randomly assigning each fresh launch after preparation. The proposed one-turn experiment has two requirements.

* On 12,000 relative checks, record at least **9,890 bright**.
* On 3,000 common clock checks, record at most **four dark or missing**.

Both have to pass. Under the stated error allowances this gives 97.6% power at a centered pair, close to the [100,000-launch combined comparison](shortclock.md). These designs were chosen in advance and are not sample minima.

![The near-optimal ideal trial count and sensitivity to calibration](darkclock.png)

A false dark reading is expensive. Doubling the allowed probability bias from .0005 to .001 reduces power to about 64% even after adjusting the thresholds. Also, a source that knows the test in advance could send one wave to pass the first check and a different one to pass the second. The comparison assumes the same preparation throughout.
