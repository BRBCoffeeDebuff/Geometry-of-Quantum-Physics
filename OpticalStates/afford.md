# 39M · The same two levels work better in one order

[Short guide](one-signal.md) · [Screen and fixed test](afford-protocol.md) · [Proof and numerical bounds](afford-proof.md) · [Instrument and data](afford-check.md)

**Start the return strongly, then ease off.** After a unit positive pulse, send a negative signal for exactly as long. Its signed area must cancel the positive part. Give the entire waveform an energy allowance of 2.25, just 12.5% above the least energy needed.

One simple program uses level $-1.8660$ for the first quarter of the return and $-0.7113$ for the remaining three quarters. Reverse the order and the total energy and signed area stay exactly the same. The action changes.

| Return | Energy | Total action |
|---|---:|---:|
| Strong first | 2.25 | 0.80489 |
| Strong last | 2.25 | 0.97457 |
| Flat | 2.00 | 0.88254 |
| Best possible under this allowance | 2.25 | Between 0.78732 and 0.78746 |

![Two return levels in opposite orders, an optimized 128-step return and action against the energy budget.](afford.png)

Why does order matter? A slow oscillation barely notices two close, opposite pushes. Separate the pushes and the slow part sees more of the signal. The distance on our [time sheet](clock.md) gives extra weight to slow oscillations. This explains the direction of the change. The [proof](afford-proof.md) makes it exact by pairing the later and earlier portions of the return.

## How close are two levels to the best imaginable shape?

Even a controller with complete freedom over the shape could improve the early strong return by at most 0.01757 in these units. We checked this by measuring how far a fine staircase is from satisfying the optimality equation **between** its time steps. This bounds the error against every finite-energy waveform, including ones smoother than any staircase we tested.

[Without the energy limit](ending.md), the best action could only be approached by ever more expensive pulses. With the limit there is an actual unique minimizing signal. Two levels come close, and they require only one switch inside the return. A tight cap on peak power could change the choice.

This is a useful rule for shaping a prescribed wave. Standard wave analysis already predicts the same result. We have to choose to minimize this particular cost and supply the energy constraint. Neither follows from a law saying light chooses its own ending.
