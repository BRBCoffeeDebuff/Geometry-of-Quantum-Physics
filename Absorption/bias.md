# 30T · Random thresholds still remember the later switch

[Research record](README.md) · [Literature and frozen test](bias-protocol.md) · [Proof and instrument](bias-proof.md)

A simple repair suggests itself. Suppose one lamp has an invisible head start on each pulse. Sometimes A is a little easier to light and sometimes B. Keep the [distance between two lines of events](routes.md), and choose whichever history is cheapest after allowing for those head starts.

First send widely spaced pulses. We can choose the random advantages so that **every** split gives the right independent photon probabilities in this calibration. Now bring the pulses closer together without changing the random mechanism.

## A test with three settings

1. Give A only 15% on each of two widely spaced pulses. Ordinary independent photons both go to A on 2.25% of runs.
2. Give B only 15% on each of two widely spaced pulses. Both go to B on 2.25% of runs.
3. Give both lamps equal shares on two closely spaced pulses. How often does the same lamp win twice?

Ordinary independent photons give **50%**. The minimum with local head starts allows **at most 4.5%** if it matches the first two numbers. Matching all long-gap settings gives **3.125%** here.

![Same-winner probabilities and the remaining dependence of the earlier result on a later setting when the first split is held at 55/45.](bias.png)

## Why the test works

On the close pair, using opposite lamps saves so much distance that the only way A can win twice is if both of its head starts are unusually large. Such large head starts would also have made A win twice in the first, unfavorable setting. Likewise for B. The two rare control events put a ceiling on the third. The logic even allows the two head starts to be correlated. It only requires their joint distribution to stay the same across all three settings, with each head start applied to its own mark.

There is also a separate failure. Keep the first split at 55/45. With the fully calibrated random advantages, changing the later A fraction from 10% to 90% changes the model's **unconditional** first A rate from **49.398% to 57.039%**. A locked first detector record cannot depend on a subsequently generated independent setting. Averaging over hidden costs softened the failure of 30S and left it observable.

[The proposed count](bias-proof.md#what-to-record) retains missed and double reports. The measure of distance along time must be specified independently. These are predictions of a mathematical model. No backwards effect has been measured.

**Where the argument stops.** Changing the distribution of advantages with the interval can defeat the three-setting comparison. So can giving each complete history its own random cost. Neither is the rule tested here. Independently allocating a particle on each pulse is still shorter and gives the same counts as conventional quantum theory in this experiment. The geometric calculation assumes the whole action payment at the outset.
