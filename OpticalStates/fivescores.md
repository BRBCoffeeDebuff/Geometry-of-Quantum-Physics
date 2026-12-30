# What to count when a reader misses

[Proof](fivescores-proof.md) · [Experiment](fivescores-check.md) · [Screen](fivescores-protocol.md)

Give the source one unknown qubit prepared at one of four diagonal phases. After the point where an early measurement would have been made, choose whether all three dials check the horizontal or the vertical component of phase. Every launch counts.

| Record | Sign used | Weight |
|---|---|---:|
| Three agree | Common sign | 1 |
| Two agree, third missing | Common sign | 1 |
| Only one sign | That sign | 4/5 |
| Three signs, split vote | Majority | 1/8 |
| Two opposite or all missing | None | 0 |

The striking case is one surviving sign. It deserves more weight than the majority of a split vote. Two readers who disagree have already told us that this was an unusual draw. In this channel the majority on those draws says little about the input.

For weight $w$, score $\sqrt2 w$ for a match with the actual input component and $-\sqrt2 w$ for a mismatch. Subtract $\sqrt{1+w^2}-1$ in either case. Blank records score zero. Average over **all launches**. A record extracted by one earlier measurement has average at most .292894. The channel predicts .319709 at .80 registration and .995 input visibility.

![Three readouts compared at three registration probabilities, with a shaded calibration margin](fivescores.png)

The grey strip covers the .010 combined calibration allowance. These are forecasts. This test checks when quantum information could have been replaced by a classical record. It assumes that the incident system is one trusted qubit, and leaves the origin of discrete detection unexplained.
