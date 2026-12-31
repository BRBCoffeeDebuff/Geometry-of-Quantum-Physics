# 56Z · When a brighter pulse tells us less

[Proof](brightlimit-proof.md) · [Checks](brightlimit-check.md) · [Literature and protocol](brightlimit-protocol.md)

If a display reads **two or more**, a pulse with a mean count of twenty is unlikely to produce any other reading. The chance of seeing zero or one is $21e^{-20}$, about one in 23 million. It takes about **69 million independent gates** for a 95% chance of seeing even one such miss. A small change in detector recovery could overwhelm this effect.

That matters for the proposed noisy surface. Once the controller stops, the remaining fluctuations can spoil the final reading. To make misses as rare as the exact count law demands, the controller has to steer the record farther into the region labeled two or more. It still has to do this even when the display has almost stopped changing.

![The writing cost per count levels off for a two-count display and grows for a display with a wide range. Seeing just one miss becomes costly in trials.](brightlimit.png)

## Three display ranges

Assume positive background, and that a quarter of the noise variance enters after control stops. Increase the mean count $\lambda$.

* **Stop at two.** The least cost of exact imitation divided by the mean approaches one third. Approach to that limit can be slow.
* **Raise the cap with brightness.** For a cap near $\lambda/\log\lambda$ the same ratio approaches three. Above this rate of growth the required budget per count becomes unbounded.
* **Keep every count.** The ratio grows like four thirds times the natural logarithm of the mean. Here the important threshold grows with brightness.

The controller can be designed for the specified blank and pulse. This is a comparison of exact probability laws. If we tolerate a fixed absolute error and hold the display range fixed, even a **bounded total cost** can approximate arbitrarily bright inputs. That defeats using the limiting result alone as a laboratory test.

For an actual comparison prefer the [weak pulse and three bins](allthresholds.md). They make appreciable use of the whole display. The conventional calculation needs the Poisson law and a saturation rule. Our analysis asks what a more complicated surface would have to do to imitate that calculation. It does not identify a physical carrier of one count.
