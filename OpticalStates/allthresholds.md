# 56Y · Three bins make a stronger test

[Proof](allthresholds-proof.md) · [Checks](allthresholds-check.md) · [Literature and protocol](allthresholds-protocol.md)

Imagine a lamp that can show **zero, one, or at least two** marks. We send either a blank or the same weak pulse on each trial. We let a controller steer a spot on a noisy screen. The last quarter of the shaking comes after the steering stops. A detector sees only the final screen.

Suppose we ask the controller to imitate a coherent pulse with mean photon number one, 80% detection efficiency and a background of 0.04 counts per gate. Ordinary counting adds the means and uses a Poisson law. How expensive is it to reproduce the answers?

| What the display has to get right | Blank | Pulse | Least cost |
|---|---:|---:|---:|
| Any count | 3.921% | 56.829% | 2.164 |
| At least two | 0.0779% | 20.565% | 1.868 |
| Exactly one | 3.843% | 36.264% | 1.055 |
| All three bins together | Same blank | Same pulse | **2.667** |

Give the writer a budget of 2.3. Each yes-or-no question can be answered in a separate design. One device giving the whole record cannot do it. The trick of taking the largest individual lower bound misses the obstruction.

![The joint cost exceeds each threshold cost. The second bin adds more information than the third for the worked pair.](allthresholds.png)

## What the geometry simplifies

Even if the screen has many coordinates, an optimal design needs just **one line with ordered marks**. Read which interval the spot occupied, and sometimes randomize the report. We know exactly how to calculate the least cost for any pair of positive finite histograms. For blank and one pulse we can also take the limit of increasing the display range.

An interesting exception occurs with more background. At means 2.4 and 4.1, getting the upper bin right alone suffices at this noise level. The two lower bins need some deliberate random mixing. Simply reading the interval makes the first threshold fire too often.

These are model costs in units of half the integrated squared, noise-normalized push. No energy deposited in a material detector was calculated. A classical intensity meter given a Poisson emission rule predicts the same counts as standard coherent-state counting with much less machinery. Our calculation identifies an experimental limit for a particular noisy intermediary. It does not explain why one physical mark would always cost one quantum.
