# 44N · How much does noise change the classical explanation?

[Plan](../RESEARCH_PLAN.md) · [Prior work](contrastcost-protocol.md) · [Proof](contrastcost-proof.md) · [Checks and proposed measurement](contrastcost-check.md)

Imagine the ideal qubit answer mixed with an occasional fair coin toss. At 95% visibility a perfect match becomes 97.5% yes. A 70% yes rate becomes 69%. How much information would a classical record have to retain to reproduce the less distinct pattern?

The [ideal construction](bias.md) sends an arrow in the hemisphere facing the input. At imperfect visibility it becomes economical to send an arrow on the far side occasionally. The receiver can keep the identical decision rule. The [calculation](contrastcost-proof.md) gives a smooth probability density for choosing the arrow and a matching information bound over all records.

![Minimum information curves and optimal record distributions for different visibility](contrastcost.png)

For a uniform sphere of preparations at 95% visibility the least mutual information in the classical record is about **1.0725 bits**. Simply diluting the ideal arrow with uniformly random arrows uses about 1.0859 bits for the same answers. The exact minimum crosses one bit near 92.67% on the sphere and 94.68% on the circle. These thresholds say when one bit is insufficient. They do not supply a one-bit protocol below the crossing.

A conventional quantum calculation replaces the Bloch vector by a shorter one and immediately gives the noisy probabilities. The geometric optimization addresses a different question about the least classical information needed to reproduce all those answers. No measurement of the contents of a photon follows.
