# 45U · A fourth route for the light

[Plan](../RESEARCH_PLAN.md) · [Literature](onewatch-protocol.md) · [Proof](onewatch-proof.md) · [Checks and limitations](onewatch-check.md)

The [last test](pulsebudget.md) needed a bound on how bright the pulses could be on average. Rare bright pulses are difficult to measure. Try a much simpler question. **How often does an ordinary weak counter answer?**

After the source commits to a pulse, choose one of four routes at random. The first three still direct light left, right, or equally between two receivers, with independent random phases. The fourth sends everything to a separate trusted counter that detects about one photon in ten. Keep every result. No launch needs to take two routes.

![The rising probability of a report on the monitor bounds the useful advantage of very bright pulses. An optical mode invisible to the monitor defeats the test.](onewatch.png)

Let $r$ be the average full rate, $C$ the balanced double rate and $M$ the new monitor rate. Under the [calibration and phase conditions](onewatch-proof.md), every classical mixture of coherent pulses must satisfy
$$
 r-C-0.55M\le .502 .
$$
The original two receivers can even share a quantum memory. A source of single photons observed with 80% efficiency in the main experiment and 10% at the monitor scores .745 before backgrounds. The [prospective design](onewatch-check.md) uses 1,600 launches under specified conditions.

The fourth counter does its job by saturating. So does the advantage of sending very bright light. Once the monitor almost always answers, we do not care how much brighter a flash was.

**A limitation worth keeping.** The monitor must see the same optical modes. A bypass gives a concrete false positive. If one trusts that counter at two different attenuations, an ordinary two-setting comparison is already shorter. The next question is whether the geometry of the difference between full and half pulses can remove the independent phase controls.
