# 38A · How much of the action can arrive by now?

[The research story](chain.md) · [Earlier mathematics](earliest-protocol.md) · [Proof](earliest-proof.md) · [Experiment and calculations](earliest-check.md)

**The rotating memory is as early as possible at fixed phase calibration.** This statement has a precise scope. Feed each real waveform to a causal receiver. Suppose it preserves the total action as the sum of squares of its readings. Suppose comparing two sets of readings at the same time, with no amplification, gives a fixed fraction of the correct oriented area after summing over time. Require that same fraction on every pair of waveforms.

Under these assumptions no other receiver can accumulate more by any deadline on any input than the [two readings of 37Z](spiral.md). A receiver can be slower. It can even have the exact same final results and simply wait half a pulse longer.

![The maximum possible early fraction falls with the required phase score. Minimizing over possible continuations converges from above to the same maximum.](earliest.png)

For example, play +1 for one second, then −1 for one second. Fix the comparison at 95% of the full signed area before calibration. By the end of the first second the most the receiver can have tallied is **30.57%** of the total. A half-second delay leaves **7.64%**. With only a requirement on the distance, a simpler meter can already have **72.13%**.

## Where the minimum comes from

Keep the recorded past fixed. Imagine possible ways the first signal could continue. Also allow a second signal that was completely silent until the deadline. A receiver cannot put any of that second signal into the record that already exists.

Compare the two complete records after a quarter turn. The part they can match lies entirely after the deadline. Therefore the unmatched cost of the pair has to cover everything the receiver already recorded. **Each possible pair gives an upper bound. The smallest of those costs is attainable.** The proof constructs a continuation that cancels the later part of the comparison exactly for the rotating memory.

The receiver never needs these possible futures. It computes the answer just from the past, by letting the weight of each sample shrink and turn as it ages. The minimization is a way of proving what is possible. It gives no evidence that light receives information from the future.

The second signal matters. With only one real continuation we recover the older 72.13% bound and lose the phase dependence. With gain, with only a few pairs calibrated, or with a receiver that has advance knowledge, the stated maximum need not apply. A photon count or a displayed trigger is a different observable. A law for the squared signal in the channels does not by itself tell us when a detector clicks.
