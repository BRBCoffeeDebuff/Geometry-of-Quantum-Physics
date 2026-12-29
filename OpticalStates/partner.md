# 38B · A pulse that reaches the bound with finite energy

[Short guide](chain.md) · [Earlier results](partner-protocol.md) · [Proof](partner-proof.md) · [Data and test](partner-check.md)

The [earliest-record calculation](earliest.md) imagines a companion signal that starts after a deadline. Its job is to match what the first signal's receiver will produce from that point onward, after a quarter turn. Perfect matching leaves only the early part of the first record. Could an instrument actually supply the two signals?

**Yes with finite energy, if the first drive is chosen well. Exact matching takes unlimited time.** A constant input up to the deadline fails. The meter is still responding strongly then. Starting an exact cancellation abruptly would demand an infinite amount of energy near the switch.

Instead drive the receiver with a curved pulse that brings both readings to zero at the deadline. At the 95% setting one such drive, in units where the deadline is 1, is
$$
v(t)=1-4t+3.294987612846\ldots\,t^2,\qquad 0\le t\le1.
$$
The [exact coefficient](partner-proof.md) matters. The companion has been silent so far. Now let the two fields take the values required to keep the later readings matched. They fade with long tails. Their **combined** field energy is about .13059 in the specified units. This is energy supplied by two preparations. It is distinct from the minimum action being tested.

![The companion begins at the deadline. A longer preparation reduces the unmatched action.](partner.png)

A finite run needs a deliberate ending. If we simply stop both waveforms, a small signed imbalance can make the inferred action infinite. We can instead use a final interval to restore each integral to zero. The measured mismatch then shrinks as the run grows longer. The two signals may be prepared separately. No communication backward in time is required.

**A failed test is worth keeping.** This pulse works well for matching, but the proposed binary test for a small delay cannot resolve the difference at its stated calibration accuracy. More samples cannot remove a systematic error. The direct analog readings remain informative. Everything here is a mathematical or simulated property of an explicitly programmed receiver.
