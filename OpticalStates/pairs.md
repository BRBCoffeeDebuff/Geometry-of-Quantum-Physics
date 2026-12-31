# 39H · Six possible receivers, two at a time

[Short guide](one-signal.md) · [Prior work and fixed test](pairs-protocol.md) · [Proof](pairs-proof.md) · [Experimental controls](pairs-check.md)

**Imagine writing six yes-or-no answers before knowing which two will be read.** If two yeses are ever on the same list, we might pick them together. So if two yeses never turn up together, every list has at most one. A randomly selected entry can say yes at most one time in six.

Here is a physical reason to try the list. Split a laser pulse in two. Send the halves to a randomly chosen pair among six stations. Each station would get the same half-pulse whenever selected, regardless of its partner. On laser light a splitter makes two separate coherent waves. With separate receivers we can simulate each potential response using the incoming amplitude and local randomness. That gives the list even if the stations differ wildly and a brighter pulse sometimes makes a station **less** likely to fire.

Now inject one photon. In the ideal [swept receiver model](poisson.md) we expect the following per 100 launches.

| Neither | Left alone | Right alone | Both |
|---:|---:|---:|---:|
| 50.90 | 24.55 | 24.55 | 0 |

One selected station responds about 24.55% of the time. That exceeds one in six. Even allowing occasional double clicks, [a common list would require at least 3.15%](pairs-proof.md) at that rate.

![Pair statistics for a six-station bank, and the maximum rate allowed with no coincidences as the number of available stations varies.](pairs.png)

**Where the geometry enters.** Put the average single-station rate on one axis and double clicks on the other. Each possible number of marks on a list gives a dot. Alternating among lists fills the polygon between those dots. The predicted photon point falls outside. Five stations suffice here. With four, some list does fit. A six-way split sending a sixth of the pulse to every station would give much weaker clicks and lose the effect.

## What we gained and what it costs

The experiment counts two bits. No trusted photon-number meter or reference source appears in the inequality. A fixed matched pair is cheaper if its matching is already established. Random routing replaces that assumption with a stronger demand on **how** each wave arrives. A station must have no clue about which output port or partner it was assigned. [A port label alone can fake the entire table](pairs-check.md), even when the observed click rate is the same for every partner.

Anticorrelation is [well established experimentally](pairs-protocol.md). The six-station proposal applies familiar probability geometry to a different set of instrument assumptions. These results are calculations. A violation would challenge a common list of local responses, including the specified coherent-light model. A single mechanism told which pair was chosen could still choose one winner. This test neither derives a fixed amount of action nor distinguishes quantum mechanics from itself.
