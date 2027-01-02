# What is the price of one more digit of reliability?

[Proof](clockrate-proof.md) · [Checks](clockrate-check.md) · [Literature and protocol](clockrate-protocol.md)

Read a freely running periodic clock and save its reading. Someone then gives you a list of evenly spaced positions around the dial. One of them is the true position. The whole list rotates unpredictably from trial to trial.

With two positions, how much energy would it take to make errors extremely rare? For a clock with equally spaced levels starting at zero, the least possible mean excitation grows in proportion to the number of reliable digits. The leading cost per decimal place is $\log(10)/(2\pi)$, about **0.366 level spacings**. This is a statement about the ratio at high reliability. It gives no exact price for the next digit on a small device.

![Several brightness patterns approach the best leading energy cost at very different speeds](clockrate.png)

The idea is to put almost all the brightness on the correct piece of the dial. The two sides of the dividing line are linked by the disk geometry. Even light at the very middle of the correct arc pays for the dimness on the wrong arc. That cheapest possible separation sets the rate. A family of increasingly concentrated patterns approaches it, provided the rest of the correct arc also keeps a little light.

If the list is given first, two levels can suffice for perfect discrimination between opposite times. And a device programmed to turn two phases in opposite senses can [succeed at finite cost](halfwave.md) even with late disclosure. These are different ways of encoding time.
