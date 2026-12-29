# 39C · A successful step can leave a wave out of focus

[Short guide](one-signal.md) · [Frozen comparison](focus-protocol.md) · [Phase prediction before calculation](focus-prediction.md) · [Proof](focus-proof.md) · [Test and code](focus-check.md)

Think of a receiver wave made of many arrows, one for each starting momentum. We want the whole wave to move one momentum step forward. First check which arrows made the move. Then see whether they still point the right way relative to each other.

The [linear sweep](chirp.md) is excellent at getting a common fraction of the arrows across. It reaches each momentum at a different time. Some parts of the wave therefore spend longer moving with their original momentum. That leaves a curve in the phase across the wave.

## What reaches a second instrument?

A second instrument accepts one specific wave shape. Compare against an ideal instantaneous step at the start, followed by the same free motion for the full duration. Try sliding the output along the receiver coordinate. Then try letting it move freely for a calibrated extra time and shifting it back into alignment. Free evolution changes the phase in proportion to the **square** of momentum.

| At strength 1/64, out of all launches | Calculated probability |
|---|---:|
| One step, any shape | 48.31% |
| Target shape after the shift set at the center | 0.64% |
| Target shape at the best shift in a numerical scan | 0.88% |
| Target shape after the quadratic correction | 47.43% |
| Target shape after undoing the measured phase at every momentum | 47.73% |

This receiver takes one photon as given. There is no selection of good trials before counting. For a longer and weaker sweep at the same control budget, **even the best possible shift loses the shape**. A quadratic correction recovers most of it. At short times the correction can make the match worse.

![The transfer rate approaches one half while translation alone loses the target. Opposite momenta have a residual phase difference accurately predicted by including the next photon level.](focus.png)

## The surprise in a backward step

Try two equally spaced starting momenta on opposite sides of the center. Remove the known shift. If only the two main states were involved, the phases would agree exactly. In the full calculation a small difference survives even as the probability of ending up farther back goes to zero.

At offsets −0.20 and +0.20, the long-sweep difference tends to **0.121 radians**, about seven degrees. A higher energy state can change the oscillation frequency very slightly. The longer pulse gives that tiny difference time to accumulate. The [calculation in advance](focus-prediction.md) predicts the effect from just the extra state directly connected to the initial one.

A holographic comparison with a reference can expose that phase. The [instrument note](focus-check.md) distinguishes measuring a phase profile from projecting a single coherent packet. Simply counting photons or momentum steps misses it. The effect is standard wave interference in a postulated quantum system. Neither the phase nor the hit rate explains why an individual detector records one permanent outcome.
