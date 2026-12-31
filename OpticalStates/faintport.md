# 58L · The third port matters

[Proof](faintport-proof.md) · [Checks](faintport-check.md) · [Literature and protocol](faintport-protocol.md)

Take one wave and let it spread into three outputs. Attach identical gain meters. Each meter can stretch or shrink its component, after which we restore total squared length to one. A meter can see only its own current share when choosing a gain. It must still be capable of acting on arbitrarily faint inputs.

Operate the first meter and forget its result. If the second meter's report frequencies never change, what does that tell us about the noise?

**Within this model it determines how the chances must depend on the wave.** The chance of a gain lies on the straight line between its empty-port and full-port frequencies. A stretch by two must occur four times as often on a full input as on an empty one. With repeated informative probes, one port approaches the whole amount. Its chance of doing so is the squared length of its part of the original wave.

Two ports would have missed something. With only two, we can square both original shares again and renormalize them. The modified instrument passes every untouched-neighbor check. At a split of 30% and 70% it selects the first port only about 15.52% of the time in the limit.

![Two outputs conceal changes of the probability rule. With a third, the fourth-power rule increases the second stretch rate by 9.48 percentage points at equal shares.](faintport.png)

The third port takes up the balance, so we can keep the second input fixed while making the first as faint as we like. These small disturbances restrict the response to a family of power laws. Larger disturbances leave only the ordinary squared-amplitude law. A meter that switches off completely below a threshold can evade this argument.

This is a conditional reconstruction. It starts with a squared norm, a particular way to adjust and normalize a wave, informative random reports and an exact invariance principle. Standard quantum mechanics already gives the same gain probabilities for a suitable weak probe. Why light would implement this normalization or transfer a particular amount to a permanent record remains open.
