# What waiting costs

[One pulse](../ONE_PULSE.md) · [Previous guide](one-question-or-many.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose a detector reports which side of a plane an invisible arrow points to. The next detector can face any way we like. Can the first detector gently turn the arrow so that the next one sees exactly the frequencies predicted by a two-state quantum system?

Imagine a narrow strip around the dividing line. The first preparation puts about 1.27% of the arrows within one hundredth of the plane. After the first reading, just 0.01% should remain that close if the sign rule is to work for every later question. A smooth motion working for the same finite time on every launch has trouble clearing the strip.

## Three ways to treat nearby arrows

1. **Draw a fresh arrow according to the first sign.** The old model can do this perfectly. The rule jumps across the dividing line. It assumes the distribution it needs.
2. **Use a continuous update.** If we know the preparation, the [square-root rule](midline.md) works. Arrows starting very close on opposite sides must respond very differently compared to their tiny initial separation. No finite slope suffices, even for the mean outgoing height. [Five choices of a last direction](fivetilts.md) already test a specified limit on that slope.
3. **Let the arrow move smoothly for a variable time.** A [simple magnetic relaxation equation](relaxclock.md) gives a working example. Let the poles pull and wait longer when the arrow starts near the plane. The time cost has no upper limit. Delays chosen independently of the starting position cannot work, even when their histogram is exactly right.

![Waiting times depend strongly on where the arrow starts. Rare, very long waits are required.](relaxclock.png)

### One reading you could take

Tilt the last detector by .37 radians, about 21°. Count how often it disagrees with the first detector. Quantum mechanics gives the square of the sine of half the tilt, about 3.38%. The programmed wait gives the same rate. In a simulation shuffling the waiting times among launches gives 6.01%. That difference compares two controllers. It is not evidence about the motion of light.

The conventional formula is shorter. The arrow picture explains where a rapid response or a very long wait would have to enter. It assumes a hidden state, a sign reader, a speed law, a rule for stopping and a way to randomize the direction around the pole. None explains why action should come in fixed amounts. The immediate question is whether recording a clock alongside the two signs can distinguish the proposed update, even when its ordinary sign rates agree exactly.
