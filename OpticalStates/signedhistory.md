# 58X · Does a recorded wave already know later answers?

[Proof](signedhistory-proof.md) · [Checks](signedhistory-check.md) · [Literature and protocol](signedhistory-protocol.md)

Suppose a controller uses a hidden plan to make a cheap recording. Its list of yes and no answers can look exactly right. Its interference can be [as accurate as a fixed tolerance demands](softlook.md). The **signed wave it writes** offers another way to test it.

From earlier answers alone, calculate the expected fraction in the second path. Make the same calculation again a little later. Compare the change in the prediction with the actual change in the recording. Repeat at different delays, emphasizing short ones. Only one weighted sum of signed heights is needed per launch once the labels are known.

![The signed score follows the increasing cost when a wave writes the current estimate. A shared tape gives a much smaller score.](signedhistory.png)

At 64 bins the ideal estimate gives a score of 0.1324. The [controller with a complete list](freshnoise.md) gives 0.0204. The gap measures how well an earlier recording anticipates changes in the prediction beyond what was known from the earlier reports. Any controller that keeps the writing cost bounded at ever finer resolution must develop this kind of advance information if it retains the reference law and calibration.

The line measurement is an extra resource. Its errors must average to zero even when sorted by the entire report string. Independent noise can pass this test. A reader that takes its errors from the list of answers can fool the score. If the full noiseless waveform is available, integrating its spectrum gives the actual action directly. The linear comparison is useful when squaring a noisy trace would introduce a large bias.
