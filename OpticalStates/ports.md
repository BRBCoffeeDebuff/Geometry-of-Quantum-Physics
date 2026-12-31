# 37G · Who got the credit for the energy?

[The argument so far](chain.md) · [Proof](ports-proof.md) · [Measurement and checks](ports-check.md) · [Prior work and protocol](ports-protocol.md)

Imagine two identical detectors with the cables to their displays crossed. A pulse always produces exactly the right total. A meter that adds the two signals will pass every test of that total.

Take two independently phase-randomized light inputs of the same color and brightness. First measure both as they are. Next turn the first down to half power and the second to three eighths. Now the first port should more often be the only one to report a single step. A complete swap reverses that difference. This simple check needs about **5,950 launches** under the proposed error budget.

## Can the same two settings test more than a swap?

Give a reported step on the first port a score of one half and a step on the other a score of three eighths. Multiply the scores of all reported steps. A blank earns 1. One step on each port earns three sixteenths. A missing record gets a separate negative score. The filters change the chances of the possible inputs by exactly those factors, up to the same known multiplier.

This lets us calculate the **average squared error in the score** from two measured averages, without knowing what went into either detector on any one trial. Every pattern of steps has a different score. For raw continuous readings we also measure how far the displays are from the proposed steps. Otherwise fractional readings on the wrong port can slip through. For coarse instruments we can test whether the readings fall in the right windows.

![One unit in total can give several different first-port probabilities. The closest scores crowd together as the range increases.](ports.png)

Suppose one excitation meets a 70/30 splitter. Ordinary quantum optics squares the two output amplitudes and gives 70% and 30%. Interchanging the labels gives 30% and 70%. Let the detector mix a little light from each arm before reading it and the first probability can vary between **60.50% and 78.71%** as we change the relative phase. Each device still reports one whole unit.

Exact agreement would force the correct joint probabilities, given the optical preparation and measurement rules. Finite samples support a much narrower statement. The general score is a costly way to test a simple swap. Very large signals can have almost indistinguishable scores. And a correct display alone cannot tell us whether the light was absorbed, passed through or diverted into another device. That question needs an independent measurement of the outgoing light and the receiver.
