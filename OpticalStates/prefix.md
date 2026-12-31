# 39J · Can the mixer wait for the ending?

[Short guide](one-signal.md) · [Screen and proposal](prefix-protocol.md) · [Proof](prefix-proof.md) · [Instrument](prefix-check.md)

**Choose what happens in the final quarter only when the first three quarters are over.** Start one dial at a steady speed and leave the second at rest. Either let the first hand complete one turn or reverse it at three times the original speed. In the second case it ends exactly where it started. The reversing signal has zero net turn and belongs to the ordinary class of signals in our time geometry, in its finite-energy version.

The [previous escape](turns.md) was to treat a net turn separately and mix the oscillations in the usual way. That works on a recording. What could a live device have sent out before we picked the ending?

![The two signals share an identical start. After halfway the desired early response lies above what two closed outputs can achieve at the original energy.](prefix.png)

## A reading before the choice

Add the two signed output traces and divide by $\sqrt2$. Integrate up to the decision time in units of one turn. An ordinary balanced mixer gives **0.750**. A causal device that always brings both hands back to their starting angles without spending extra energy on the steady input gives at most **0.530**. We have allowed it to return with any whole number of turns, even none at all.

Why so little? To finish a whole turn with the available energy a hand has to travel at constant speed all the time. Then only one hand can move. Sending half the wave energy to each hand would leave both partway around. If both try to wind back to zero, there is too little time left to do it cheaply.

## How much delay is enough?

For the [specified family](prefix-proof.md), a quarter period is both necessary and sufficient. Hold back the start of the output for that long. If the input is still steady just after three quarters, a reversal that gets it back within the allowed input energy is no longer possible. The device now knows which story it is in. It can still turn its own output around halfway through its delayed playback.

This solution uses information that truly arrived before the relevant output. No influence from a future choice is necessary. It also uses a buffer and a longer deadline. Letting the mixer draw extra energy is a different escape. The exact statement is about an ideal waveform processor. Extending the original comparison of light histories to a physical compact dial and a steady drive remains a new assumption. No photon observation requires that extension.
