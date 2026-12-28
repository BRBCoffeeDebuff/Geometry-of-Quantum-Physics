# 31B · What if the two paths reach the same screen?

[Research record](README.md) · [Literature and planned test](gate-protocol.md) · [Mathematics](gate-proof.md)

Split a pulse in half. Send one copy the long way round so that it arrives one beat behind the other. At the screen, one exit adds the waves. The other subtracts them. Watch only the difference.

**How little could the meter see if we wait for every part of the wave?** If we can send two independently shaped waves, they can arrive in perfect agreement. The meter reads zero. All the energy leaves by the other exit. If the two waves have to be delayed copies of one short pulse, they cannot agree everywhere. The first part of the pulse has nothing to cancel it.

## Try a pulse three beats long

Play the same little wave three times, making it stronger each time. For the first three beats use amplitudes .328, .591 and .737. At the difference exit, each amplitude has the previous one subtracted from it. The two splitters divide the answer by two. Squaring gives energy. In the fourth beat the late copy arrives alone.

| Beat | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Watched exit | 2.69% | 1.73% | .53% | 13.58% |
| Other exit | 2.69% | 21.11% | 44.09% | 13.58% |

After three beats the watched exit has delivered **4.95%**. Waiting for the echo brings this particular pulse to **18.53%**. If we know in advance that the meter will wait, a different pulse with amplitudes .500, .707 and .500 can hold the total down to **14.64%**. [The calculation](gate-proof.md) proves that no shorter or differently shaped pulse within the same three-beat window can do better at that deadline.

![Two arrival histograms and the guaranteed energy as a function of when we stop listening.](gate.png)

The abrupt steps in the green curve have a price. Allow a pulse designer to fit three very narrow spikes just where a closing gate will miss the final echo. Even stopping a little early can matter. A fixed pulse has a continuous cumulative energy curve. The sharp jumps belong to the guarantee over **different** pulses without a bandwidth limit. A [coarse grid](gate-edge.csv) can miss the hardest example entirely.

## Why this matters for geometry

A map of distances tells us when each wave can arrive. The meter also needs to know **which combination** of waves reaches it. Measure both exits for the whole time and the energy accounting is automatic. A single projection of a surface can lose information, even if we know every travel time. With a known input restriction, the size of this loss can sometimes be bounded.

Ordinary wave optics and the single-photon calculation give the same answer here. A model in which a particle simply takes one route and independently chooses an exit gives at least 25% by the third beat. A model keeping only the shorter wave misses the interference altogether. The [test](gate-proof.md#test-and-replay) can challenge those specific rules. It supplies no evidence for a new spacetime direction, and no law giving a fixed amount of action to the lamp.
