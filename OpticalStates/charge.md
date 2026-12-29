# 40N · Can the free wave's symmetry survive a fixed payment?

[Two ways to wait](scaled.md) · [Prior work](charge-protocol.md) · [Proof](charge-proof.md) · [Proposed test](charge-check.md)

**A receiver that takes a fixed amount from light must break a symmetry that the freely traveling light can have.** This is a conditional impossibility result. It matters exactly what we keep fixed.

Imagine a pulse carrying two units, with a receiver ready to take one. A device can raise the energy of the light by ten percent without acting on the receiver. Try these in both orders.

| Order | What happens to the light | Light left if the receiver took one |
|---|---|---:|
| Pay first | Start at 2, leave 1, then raise it by 10% | 1.1 |
| Raise first | Start at 2, raise it to 2.2, then leave one behind | 1.2 |

The receiver may give **exactly the same report** both times. What comes out tells the two stories apart. The device raising the frequency supplies different amounts of energy in the two cases.

![A detector takes one unit on 70 percent of runs in both orders. The remaining light ends up in separate bands. Wider input bands can obscure the order.](charge.png)

## How much is proved?

Suppose the same interaction conserves the sum of light and detector energy. If doing it before or after scaling the light gives the same complete operation, that interaction cannot change the detector's energy at all. It could still leave a bit in two equal-energy states. A bit and an energy payment are separate claims.

In the example the starting wave is spread between 2 and 2.04. The detector takes one on 70% of runs in either order. With the receiver first, the total left in the light and detector is below 2.172 on 70% of runs. With the scale change first, it never falls that low. These two distributions can be compared on separate launches. There is no need to interfere the orders or know a hidden winning channel.

## What this changes in the original picture

The [geometry of the time history](../ActionScale/boost.md) explains why compressing a freely traveling pulse can preserve its action distance while increasing its energy. A detector with a fixed internal frequency is an additional physical reference. Extending that same scaling symmetry to the whole interaction would prevent the very payment we want to explain.

There is an important escape already in [the original routing model](../PhaseRouting/README.md). A separate reservoir can supply the detector. Then the balance experiment must include the reservoir. Changing only the light can leave the detector's gain entirely untouched. This moves the question of a fixed amount to the reservoir and the readout.

The proof concerns an additive conserved quantity. In an energy experiment the unit in the table is a calibrated energy gap. Taking one fixed **action** across different colors would generally mean taking different energies. The proof does not rule that out, derive a universal action scale, or turn a continuous transfer into a click. No experiment here differs from standard quantum mechanics.
