# 40H · How accurately must we look for the cost of a push?

[The phase that survives](anglecost.md) · [Screen and tests](accuracy-protocol.md) · [Proof](accuracy-proof.md) · [Experiment](accuracy-check.md)

**Make a push ten times weaker in mean photon gain. To keep seeing the same limiting requirement on the controller, measure its effect a hundred times more accurately.**

Split a single photon between two paths. Give one path a push of fixed strength but random direction. Bring the paths back together. Arrange that one exit would stay dark without the push. Count the event in which there is just one photon in total, in that exit. Use every launch in the denominator.

Even with a random push, the two alternatives can interfere when the number in the pushed arm stays unchanged. Imagine a controller that starts empty nearly every time. On empty starts it can take a photon but cannot add one. On stocked starts it must make up the difference. The two alternatives can then leave different traces in the controller. Their imperfect cancellation makes the dark exit brighter.

![The minimum supply at fixed relative error and the two bounds approaching each other as the push weakens](accuracy.png)

## One calculation

Call the average photon gain $t$. The error $\epsilon$ is the largest allowed change in a measurement probability, including measurements with a reference. For an ideal push with $t=0.05$, the probability of our dark event is about **0.000595**.

Allow $\epsilon=t^2/16=0.00015625$. An independent controller conserving total occupation needs at least **0.304** quanta ready on average. A design using **0.324** suffices. Just getting the two count distributions right costs only 0.098. An exact match of the whole operation takes 0.538. The [full table](accuracy-data.csv) shows the gap between proved bounds at finite strength.

As $t$ tends to zero with that accuracy rule, both bounds approach **0.276393**. If the permitted error shrinks much faster than $t^2$, the limit is half a quantum. If it shrinks much more slowly, the limit is zero. There is no mandatory half-unit deposit. These numbers average the supply **before** a run. The constructed supply has an integer value in every run.

## What geometry explains

In a plane, draw one vector for each alternative. Use one coordinate for an empty controller and the other for a stocked controller. Their lengths follow from the probabilities of no change. The best possible interference is a dot product. The dark probability is one quarter of a squared distance. This is ordinary amplitude geometry. It replaces a search over all apparatus states with a calculation about two lengths and an angle.

A real laboratory would need a calibrated reference, photon-number resolution and a good account of stray light. The [proposed test](accuracy-check.md) uses three kinds of launch. No experiment has been run. The calculation assumes the action ladder, probability rule and conservation law. It cannot explain why there is a ladder or what fixes a lasting record.
