# 31E · Turn the pad and leave the rest alone

[Research record](README.md) · [Literature and test](advance-protocol.md) · [Proof](advance-proof.md)

We left two sealed receivers on the table. On a successful capture, one keeps the entire unit in its pad. The other keeps .985 and sends .015 elsewhere. Their [exit alarms](escape.md) have exactly the same statistics.

Now imagine a clock with two alternatives that can interfere. In one we give the marked pad a little extra time to evolve. In the other we turn a reference by the angle expected for one unit. Bring the alternatives together. If the turns match, the alarm is quiet.

**Which part gets the extra time matters.** Turn the entire box, including the escaped wave, and both receivers have a total of one. Turn just the pad for 50 cycles of the incoming wave. The second pad falls behind by three quarters of a cycle. Its alarm has a 50% chance of lighting. A 2% loss would put it a whole cycle behind, making it look perfect again.

## How long should we wait?

Change the duration unpredictably between launches, favoring the middle of the allowed interval. A [known result by Logan](advance-protocol.md) gives a precise answer for one such comparison. To catch **every error of 1% or more at least half the time**, even if very large energies are possible, the shortest possible upper limit is **50 cycles**. The average is 25 cycles. This limit is specific to the single compensated clock measurement. It does not bound a photon's travel time.

![A fixed delay has blind spots. The randomized test covers every error at and beyond 1%. Turning the whole receiver misses the small loss.](advance.png)

With this schedule the 1.5% diversion lights the alarm **70%** of the time on a correctly marked capture. The average score over [all simulated launches](advance-sample.csv) is .065 for the first receiver and 1.383 for the second. Silence and double reports count against the test. Passing under the stated assumptions would certify that over 87% of launches have one mark with energy within 1% of the reference step on the marked pad.

## How much of this comes from geometry?

Two arrows turning at slightly different rates make a small discrepancy visible. That picture and the standard quantum calculation give the same result. The distance is between two phase directions. We have yet to explain why a pulse should take one route or deliver one exact unit. The experiment supplies a coherent control that acts on the pad alone, and assumes that energy sets phase speed with the same conversion for the reference and pad.

An ordinary extra wait advances both alternatives together and reveals nothing. Even a successful controlled comparison can be fooled by a [miscalibrated turn](advance-controls.csv) or a powered lamp. In the latter case the pad really is paid, but the battery supplied the energy. The test is a proposal for a controllable quantum memory. We have no evidence that a warm, amplifying detector can be manipulated this way.
