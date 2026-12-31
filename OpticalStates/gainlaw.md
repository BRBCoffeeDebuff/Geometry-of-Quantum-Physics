# 58J · What is hiding in the random gain?

[Proof](gainlaw-proof.md) · [Checks](gainlaw-check.md) · [Literature and protocol](gainlaw-protocol.md)

In the [plane model](fairplane.md) a port changes its gain, then all the wave directions are adjusted to form a perpendicular unit frame again. The chance of each gain must depend on what was already at the port. Can we explain that dependence?

Try a comparison at a meter reading of half. Sometimes send a balanced input. Other times randomly alternate full and empty inputs. Require the meter to use each gain equally often in the two preparations, without claiming that the whole outgoing waves are interchangeable. Repeat for all initial readings. Also require that the changes average to zero at each reading.

These two requirements force the usual weak measurement probabilities. A gain which multiplies the odds of occupancy by four must be reported four times as often for a full input as for an empty one. This is precisely Bayes' rule for updating a probability from noisy evidence. The new explanation still has to justify why the two input preparations should have identical gain statistics.

![Three gains hide a bias between calibration settings. Dropping the gain label conceals large discrepancies for nearly equal gains.](gainlaw.png)

**Keep the gain label.** In one example the mean reading passes every check at one quarter and three quarters. At one half it is off by only 0.0072. Looking just at the contribution of the unchanged-gain label exposes a discrepancy of 0.08. All trials, including other labels, enter the denominator. This comparison avoids amplifying tiny errors by trying to separate nearly identical gain factors.
