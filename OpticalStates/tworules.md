# 57N · A reader with only two kinds of decisions

[Proof](tworules-proof.md) · [Checks](tworules-check.md) · [Literature and protocol](tworules-protocol.md)

The [86.6% theorem](fourforces.md) promised a way to read a point on a globe for **any** finite two-path analyzer at that visibility. Here is a simpler way to carry out the promise.

After the analyzer is specified, choose a recipe from a finite list with assigned probabilities. Each recipe may simply report a fixed label. Otherwise it uses one of two operations.

1. **Two labels.** Draw a great circle and report the label on the side containing the stored point.
2. **Four labels.** Project four marked directions onto the stored direction. Take the two with the highest projections and choose fairly between them.

For $m$ output lamps, at most $4m-3$ recipes are needed in the list. That counts choices at the reader. The original stored direction is still continuous. Its distribution is fixed before the analyzer is known.

![The two kinds of decision plus fixed labels reproduce four different noisy analyzers on fresh inputs](tworules.png)

For the tetrahedron use the four-label rule about 90.23% of the time. Otherwise just choose a uniform lamp. The [saved recipes](tworules-library.csv) include two uneven four-lamp arrangements and the three-lamp triangle. They reproduce the noisy probabilities while using the very same preparation rule.

This gives a clearer account of how far the classical picture works. Conventional quantum mechanics still calculates a rate more directly, by taking a dot product. The recipes depend on the target analyzer and use externally supplied randomness. They do not explain an indivisible transfer, nor do they reach the perfect three-lamp result.
