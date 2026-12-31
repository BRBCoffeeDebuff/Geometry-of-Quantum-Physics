# 43H · Longer sequences cost no extra energy assumption

[Proof](lowbands-proof.md) · [Numerical checks](lowbands-check.md) · [Prior work](lowbands-protocol.md)

In [43G](maxpair.md) we had to control preparations made by up to four probes to prove that the strongest possible coupling forces a particular spin theory. That extra assumption can now be removed.

Imagine taking energy out of a wave in steps. If every step removes at least one unit and only eight are available, a ninth step must give zero. The basic commutation rule of a single current turns that simple observation into a bound on the effect of a probe. It works even if the wave was first disturbed by **another** component.

Very slow waves seem to spoil the argument. Their steps can be arbitrarily small. But the strength of each low-frequency band also falls, and the bounds for successively lower bands have a finite sum. A separate check at exactly zero uses locality between channels. A permanent change in the second channel triggered by the first would violate the disjoint-interval premise.

![Energy lowering bound on two oscillators and the effect of a time-independent extra term](lowbands.png)

The payoff is a simpler statement. In a joint local quantum field on a line with positive energy and a unique vacuum, impose [43B's energy test](meanpower.md) **on each component separately**. This yields bounds on every fixed finite sequence, including mixed sequences. The measurements generate internal directions with a metric and a Lie bracket, the operation that describes how two successive changes depend on order. The bracket can close on more directions than the original two.

For two normalized components, zero order sensitivity gives independent waves. Maximal sensitivity gives the ordinary spin current. Intermediate strengths still leave many possibilities. The proof uses a shared quantum state space and a strict locality rule. It does not show that all of nature consists of these signals.
