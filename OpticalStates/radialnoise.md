# 56V · Can fluctuations carry a count?

[Proof](radialnoise-proof.md) · [Checks](radialnoise-check.md) · [Literature and protocol](radialnoise-protocol.md)

The answer changes if the source can turn up the fluctuations of the recording. Give it just two extra wave components. Their averages stay zero. Their common variance grows with the input pulse. Draw one point in this plane for each launch.

Here is one reader that works for every brightness. Draw circles with equal increments of **squared radius**. Count how many circles the point has passed. Suppose it passed three. Shuffle three cards with distinct numbers and turn them over in sequence. Count how often a new high appears, including the first card. In the order 2, 1, 3 there are two highs. Report two. If the point is inside the first circle report zero.

![Counting the rings alone gives the wrong distribution even though zero is correct. Counting record highs repairs the histogram. The required variance rises steeply.](radialnoise.png)

The random shuffle is a familiar probability trick. The reader never sees the brightness setting. With the right variance the output matches a Poisson counter **at every count and brightness**. The smallest variance compatible even with the chance of a single flash suffices for the entire histogram. At this minimum the radial probabilities of the shuffle rule are forced.

But look at the source. At background 0.04 and efficiency 80%, the variance relative to blank must reach 5.73 for a pulse of one action unit, 81.07 for four, and 2,027 for eight. A source that simply adds variance proportional to intensity fails. The geometric model has put the desired count rate into an expensive rule for preparing the recording and still needs a way to turn the rings into marks.

A conventional coherent pulse needs only the calibrated mean, loss and background to predict these counts. An ordinary intensity meter using the same assumed Poisson rule works too. From counts alone these three descriptions agree. A measurement of the two extra components would test the added hypothesis.
