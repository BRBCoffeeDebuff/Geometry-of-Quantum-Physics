# When a finite list of angles is enough

[Plan](../RESEARCH_PLAN.md) · [Sources](finiteclock-protocol.md) · [Proof](finiteclock-proof.md) · [Checks](finiteclock-check.md)

In the model, a finite list of forward clock turns can force the right amount of energy to be in the right place. This works even if energy moves during the hold. It requires a known limit on average energy, no exchange between total energy levels during the control, and ideal agreement in probabilities.

**The reason is that the error we fear also limits how much the response can bend between settings.** When little energy is misplaced, most of the wave already turns almost as it should. We remove the expected turn and estimate the remaining slope from a single setting. The amount of hidden error then bounds the remaining wiggle. With enough samples, the wiggle can account for only a fraction of that very same error. Perfect agreement leaves zero as the only possibility.

![The proof needs many settings. Two examples show that increasing their number does not always increase the failure rate.](finiteclock.png)

## A warning about simplicity

For 49 paths our sufficient example uses **one trillion possible angles per pattern**. They fit in a tenth of a radian. The proof makes no claim that the number is close to necessary. One could draw settings at random, but a small sample with no failures would have very little force. A millionth of a turn is already enormous compared with this grid spacing.

In the example tuned to pass at exactly .1 radian, testing just ten angles reveals a theoretical failure rate around 171 per million. For another device, tuned to pass at a quarter turn, using more settings actually lowers the miss rate. Neither comparison at the fine grid reaches the assumed precision. For a real design we should reconsider the [choice of patterns](anchorpaths.md) before attempting extraordinary resolution.
