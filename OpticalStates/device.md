# 36B · Put the device first, then the reference

[Proof](device-proof.md) · [Failure cases and test](device-check.md) · [Literature](device-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

Send one member of a pair through a device. Reserve the other as a reference. Both observers see a plus sign on half the launches. Can we conclude the device is an ordinary local quantum process?

**No.** In one counterexample the device leaves every isolated pure input unchanged. When it receives part of a particular entangled pair, it reverses the relative phase. The two separate plus rates stay exactly at half, yet the chance of seeing **two pluses falls from 46.65% to 3.35%**. A conventional fixed phase plate could also change the joint rate, but it would fail the isolated input checks.

There is a way to expose this rule. Read the reference first and keep its outcome. In each branch the other member now has a known pure preparation. The proposed device leaves that preparation alone. The two-plus rate comes back to 46.65%. The two orders no longer give the same joint records.

![Separate plus frequencies remain fixed while joint frequencies change under an order-dependent rule. High-level phase changes are hard to see on a single reference source.](device.png)

## A stronger idea of acting locally

Suppose we can interchange a reference test and the device with the same joint results. Also suppose that when the reference test prepares a known input, we can replace it by another preparation of the same state without changing the device. That last condition concerns what the device can learn about how a pulse was made.

Under those conditions the [geometry of optical states](rays.md) leads to the usual linear quantum rule for a device, including the probabilities and outgoing states for each of its recorded outcomes. Earlier [theorems on local operations](device-protocol.md) already make this link. Our calculation identifies what one calibrated reference source can establish and how it can fail at finite precision.

## One excellent reference still has blind spots

Use a pair with a half chance of zero units in either arm, a quarter chance of one, an eighth of two, and so on. Every level occurs and the mean in each arm is one. Consider a device that changes the sign of just the 32-unit contribution. The biggest change in an event probability on the pair is about **0.00216 percentage points**. A different input of the same mean can reveal a change of **34.80 percentage points**. A small chance of a large pulse matters when it interferes with the empty alternative.

This is an example within conventional quantum theory. Perfect knowledge of a reference experiment can determine a process while practical measurements leave it badly constrained. The argument does not say which device nature builds, how its records become lasting, or where the calibrated action unit originates.
