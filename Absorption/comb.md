# 30I · How fine must the clock be?

[Research record](README.md) · [Prior work and frozen test](comb-protocol.md) · [Mathematical argument](comb-proof.md)

Two colors equally far above and below the carrier pick up the same extra phase in our model of glass. [An exact mirror](chirp.md) works even if nobody tells the reader how thick the glass is. But a clock with a finite menu of energies can almost never match the mirror exactly. What changes if the reader can occasionally be wrong?

**A finite clock can get close.** For a fixed useful advantage and a fixed positive error allowance, the number of distinct clock energies required grows in proportion to the range of unknown quadratic phase. This is a growth law. It leaves room for better designs and constants.

## What the surface compares

Try eight equally weighted clock energies in a range of .75. Their spacing is .09375. At total energy 6.39, the clock energies .140625 and .609375 can accompany signal energies 6.249375 and 5.780625. Both sums are exact. The offsets +.249375 and −.219375 miss a perfect reflection by .03. The phase difference left by the glass is the difference of their squares times the dispersion coefficient. At 256 this is 3.6 radians. That is enough to reverse a good comparison.

A finer clock can get the offsets closer to equal and opposite. At every total, pair each occupied clock level with the available reflected level on the chosen grid diagonal. Attenuate the stronger contribution to match the weaker one. Combine the two paths. Keep every unmatched, attenuated or inconclusive part in the accounting.

![A finer clock restores the score. Pairing at one fixed midpoint or erasing clock coherence leaves correct and wrong reports almost equal.](comb.png)

The dashed height is the continuous mirror design. The curves show this particular finite approximation. In the right panel the failed fixed pairing actually produces **more correct reports** than the fine matched design. It also produces nearly as many mistakes. Counting only the good reports conceals the failure.

| Clock energies | Correct per million | Wrong per million | Blank per million |
|---:|---:|---:|---:|
| 8 | 76,631 | 78,054 | 845,316 |
| 128 | 109,475 | 1,064 | 889,461 |
| 1,024 | 110,238 | 17 | 889,746 |
| 4,096 | 110,256 | 1 | 889,743 |

These are independently rounded **predicted means** at coefficient 256. [All settings and precision checks](comb-data.csv). More levels allow a sharper comparison. Most launches still give no label. Increasing the unknown phase without limit at any fixed clock size washes out this design's advantage.

## What an instrument could test

Prepare one excitation with the [rounded spectrum](roll.md) and equally probable times separated by $\tau$. Energy units are $2\pi\hbar/\tau$. Randomize the phase coefficient independently by adding two uniforms on [−128, 128]. Hide it and the time key from the device. Require vacuum in the outgoing signal, one meter gain of 5 and the other unchanged. Score a valid correct label +1, a valid wrong one −1 and everything else zero. Keep all misses, doubles and invalid payments. Compare a coherent 1,024-level preparation with **any** independent reference initially occupying at most three distinct energies. The latter can average at most .07711. The specified large device guarantees at least .10991 in the model.

A signed sum of **6,200 or more in 65,536 independent launches** challenges the three-energy restriction. With .003 adverse mean error the [size is below .0011 and power above .993](comb-cost.csv). Characterize pulse timing and spectrum, modulator dispersion and isolation, clock populations and coherence, meter response, recovery and loss independently. Extra timing references or a leaked setting could defeat the comparison. Withdraw it if the error budget cannot be supported. A low score alone cannot count the clock energies.

## What remains unexplained

The fixed reader uses up to 512 orthogonal internal alternatives per label at a single total in the 1,024-level example. The two lamps do not show them. It also requires a continuous range of residual energies, calibrated phases and a specific conserving interaction. Whether such an interaction can be implemented locally in a given time is open.

Ordinary quantum theory gives this calculation directly. Classical waves also give the cancellation of the phase difference. The model supplies the excitation, the energy unit, the meter gains, the exclusive report sectors and the probability rule. It explains a limitation on a timing comparison. It does not derive a single outcome from the light taking a shortest path.
