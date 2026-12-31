# 47Q · A wave shaped by the cost of a wrong reading

[Protocol](softmeter-protocol.md) · [Proof](softmeter-proof.md) · [Checks](softmeter-check.md)

Imagine preparing a meter needle before an unknown force moves it one division either way. You will say right if the reading is positive. The meter itself adds a little random blur. Where is it most dangerous for the needle to start?

Right near the edge, a small fluctuation can change the answer for one of the two forces. Far outside, you already get about half the signs wrong. That gives a simple way to design the wave. **Convert the chance of an error at each starting point into a height.** Add these heights to the usual oscillator bowl. Find the lowest vibration and turn up the heights until its preparation uses the available energy.

![Densities and sign errors for a squeezed wave, a confined wave and one shaped for a detector noise of 0.2](softmeter.png)

This is a mathematical way to choose the starting wave. No extra field needs to act during the reading. With blur .2 and [the same budget as before](wavecall.md), per ten thousand attempts the expected wrong signs are approximately

| Initial wave | Errors |
|---|---:|
| Fits exactly between two edges | 47 |
| Best squeezed Gaussian | 38 |
| Shaped for the instrument | 31 |

At the specified energy no other seed improves this single-threshold reading. For the winning seed even a complicated decision map cannot improve the answer. A different seed paired with a complicated classifier remains a separate question.

**A control that reverses the result.** Keep this wave but double the actual noise. Now the squeezed wave wins. Building an exact edge also works better at very low noise. The assumed detector response matters. The registered experimental precision is insufficient to resolve the predicted improvement.

The shortest conventional calculation is the same one. Average the two normal tail probabilities, weight by the position density, then minimize with a multiplier for energy. The picture shows how the ordinary energy law prices changes in shape. It takes the squared amplitude probability and the fact of a position reading as given.
