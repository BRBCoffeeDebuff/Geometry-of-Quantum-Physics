# 55A · What entered the splitter?

[Proof](blindtriple-proof.md) · [Checks](blindtriple-check.md) · [Literature and protocol](blindtriple-protocol.md)

If a meter lights exactly once, did the source send one photon? A bright pulse split between three sites can give almost exactly one report when only one meter works. Even a test with the source off misses that fault.

Keep nine meters in place. Secretly select three on each launch and send equal parts of the pulse to them. Make the three phases independently random and inaccessible to the meters. Score the number of lights **among the three**, keeping all launches.

| Lights | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Error score | 1.25 | 0 | 0.75 | 3.5 |

In the specified quantum model the probability that exactly one photon entered is at least **one minus eighteen times the mean score**, or zero if that bound is negative. A true mean score of 0.005 would certify at least 91%. Include statistical and calibration uncertainty before using a measured mean.

![A bright pulse fools a fixed group if one site works. Changing the group creates a uniform error floor for every photon number other than one.](blindtriple.png)

Why change the group? The sites can agree beforehand that one particular lamp will respond. It will often be left out. They could instead try deciding by how much light each receives. With one photon, exactly one site gets something. With many, the three random shares fluctuate around a third. Three numbers can add to one perfectly. Turning each into a yes or no without comparing them incurs errors. Even entanglement shared between the meters cannot remove the gap under these conditions.

This test still assumes the usual quantum description of light and one admitted optical mode, which may contain arbitrarily many photons. It does not explain why light comes in quanta. A separate ordinary particle model that assigns independent random routes gives the same occupancy statistics.
