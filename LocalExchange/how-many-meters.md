# How many meters share the wave?

[One pulse](../ONE_PULSE.md) · [Original experiment](../PhaseRouting/README.md) · [Previous guide](testing-the-square-root.md) · [Plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A moving central oscillator can hand its signal to several receivers. Each receiver has its own pitch, set by a hidden input and a known gain. The slow sweep favors the lowest pitch. Two almost identical pitches are hard to tell apart before the coupling turns off. Sometimes both receivers take sizable shares.

**Which pair?** Imagine three meters with nominal probabilities 60%, 30% and 10%. Before running the sweep, try to guess how often the two weaker meters will be the ones to share.

| Meters | Multiply their probabilities | Divide by the sum, .27 | Simulated counts at duration 512 |
|---|---:|---:|---:|
| 1 and 2 | .18 | 6/9 | 425 |
| 1 and 3 | .06 | 2/9 | 145 |
| 2 and 3 | .03 | 1/9 | 77 |

The third column is a slow-limit prediction. The last column counts the two largest readings when each reaches 20% and neither exceeds 75%. Of 16,384 quadrature inputs, 647 passed and 15,737 did not. Keep both groups. Five in the first group also had a third reading at or above 20%. The center was measured separately.

![The fraction sharing drops sharply but the proportions among the three pairs vary little.](sharingpair.png)

## One geometric picture explains several rates

Represent the three hidden shares as distances to the sides of an equilateral triangle, in units of its height. Their sum is one. Dividing each share by its nominal probability gives three scores. Equal lowest scores form line segments. All three scores agree at one point, where the shares equal the probabilities.

How much of the triangle lies close to these ties? A strip has area proportional to its width. A small region around the common point has area proportional to the **square** of that width. In this model the switch itself sets the width. For the original pulse it shrinks like duration to the power $-4/5$. Doubling the duration eventually leaves about 57% of the two-way rate and 33% of the three-way rate. A different switch changes both exponents.

* [Why multiply probabilities?](twolow.md) Nearly tied pairs have a different distribution from first and second place on all runs.
* [Why trust the actual meters?](sharingpair.md) The full evolving star approaches a common two-mode response near almost every tie. Other close frequencies are included in the bounds.
* [How rare is a third large reading?](threemeters.md) A proof covers any fixed number of branches. A second simulation places extra points near the three-way tie and restores their correct weights.

The reader can check the rate calculation without seeing a hidden score. Record the individual action deposits and center remainder on every attempt, before combining them or converting them into yes/no records. Calibrate the total action independently. Compare several sweep durations with the same pulse shape.

## How far this takes the original idea

This is a useful place for geometry. One strip width and the number of independent ties predict many rates without separate fits. The triangle is a space of **possible inputs**. The sweep time is a control setting. Neither identifies a shorter physical route through time.

Ordinary coupled waves give the same readings. In a one-excitation quantum experiment those fractions instead give probabilities for which ideal counter fires. A continuously adjustable initial action, a programmed pitch rule and hidden random shares are still premises. We have a testable account of partial transfer in the proposed apparatus. We still need a physical reason for a fixed amount and a single irreversible record.
