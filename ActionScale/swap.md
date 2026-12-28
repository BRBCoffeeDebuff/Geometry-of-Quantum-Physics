# 33D · What if we can make two ordinary thermal samples?

[Index](README.md) · [Frozen design](swap-protocol.md) · [Proof and instrument](swap-proof.md)

Two devices have exactly the same thermal traffic. Inside one, every upward change costs one unit. In the other, crossed routes cost half a unit or one and a half. The [previous comparison](mirror.md) used a delicate coherent state linking two copies. Can ordinary independent samples reveal which routes the device uses?

**Yes, if we can compare the copies by exchanging them.** The experiment estimates a distance from three averages. The distance is zero exactly when every active transition has the proposed energy step. This is a conditional result about a thermal system with known preparation and reversible calibration. It does not give the value of the step without input.

![A shared label can give a false signal and a warmer copy a negative score. Exchanging spectator states shrinks the crossed signal below the decision threshold.](swap.png)

## A small cancellation

At inverse temperature $\log4$, the four state probabilities from lowest energy to highest are $8,4,2,1$ divided by 15. Pair each lower probability with the upper probability it feeds. Divide the lower probability by four. A true one-unit step means they now match.

* Straight routes pair 2 with 2 and 1 with 1 in these fifteenths. The squared differences sum to zero.
* Crossed routes pair 2 with 1 and 1 with 2. The sum is **$2/225$**, about .00889.

In a classical table where those hidden labels are fully accessible this is easy to calculate. A quantum swap measures the relevant overlap without reading the labels themselves. Three batches ask whether the systems are symmetric or antisymmetric under exchange and whether the transition succeeded. Changing the order of those operations reveals the pairing. Every failure contributes zero to the average. One must keep its place in the trial count.

## The price of replacing the coherent pair

The [simulation](swap-test.csv) used 4,194,304 pairs in each of three batches. With the threshold .004 the estimates were .000250 for straight routes and .008625 for crossed ones. These are signed estimates of a squared distance. A small negative estimate can come from sampling noise.

Two failures are more serious. With probability .1 give the copies the same thermal label and otherwise prepare them independently. The marginals are exactly correct. The straight map now gives **.025**, a false rejection. Independently append four equally likely labels to each system and leave them entirely untouched by the transition, but include them in the swap. The real crossed signal shrinks to **.00222**. Even a completely unrelated mixed subsystem matters.

Why not repeat a sequence on just one device? If we can use only the clock rotation, the unknown transition and its reverse, plus clock labels, no sequence can expose the hidden routing in this example. A change of basis within the high label erases the difference from all those controls. The [512 simulated paths](swap-words.csv) agree exactly up to roundoff. A separate mechanical energy measurement, or an independent way to address the hidden states, changes what is possible.

**Assessment.** This saves a shared coherent preparation and adds a collective measurement. Compared with [the one-mean check](mirror-proof.md), it remains expensive. Ordinary quantum theory gives all predictions, including the misleading controls. The next question is how little of a large system must actually be exchanged.

[Replay](README.md#replay) · [Code](swap.py) · [Scores](swap-data.csv) · [All instrument probabilities](swap-events.csv) · [Broken controls](swap-controls.csv) · [Figure code](swap_plot.py)
