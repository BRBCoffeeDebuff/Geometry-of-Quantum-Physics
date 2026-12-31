# 37J · Can a wave's average energy tell us its possible readings?

[The route from a pulse to a pad](chain.md) · [Proof](forms-proof.md) · [Instrument and checks](forms-check.md) · [Earlier work](forms-protocol.md)

Take a light wave of any brightness and phase. Its average energy is proportional to the square of its amplitude. Imagine checking that law perfectly, on **every** ordinary coherent wave. Does it force the familiar equally spaced energy readings?

**No, even if the energy measurement is sharp.** In quantum mechanics a sharp measurement reads one of the spectral values of a definite observable. It need not give the same answer on repeated fresh preparations of a state that mixes different energies.

## A worked example

Take the first excited pattern of the usual oscillator. The usual energy measurement always returns one in our chosen units. An alternative sharp measurement has the **same mean of one**. In a large finite calculation it returns about .410 with probability 77%, about 1.662 with probability 19%, and occasionally much larger values. The difference in readings persists as the calculation grows.

![The usual energy has one peak. The alternative has several peaks. Its mean is constant while its variance grows without bound.](forms.png)

The surprise comes from the infinite range of possible energies. Some wave patterns have finite total probability but would cost infinite energy under the usual rule. The alternative admits one more such pattern at finite cost. It changes the energy readings while keeping the usual mean on all the original finite-energy waves. No new physical mode was added. The [mathematical construction](forms-proof.md) also shows why simply truncating the usual rule to a fixed list would miss this possibility.

## What would settle the question?

For a sharp energy observable on this one oscillator, there are two particularly simple additional premises. Either will do together with the mean calibration.

* Require the entire energy distribution to stay unchanged when we turn the phase on **any** preparation. Then each number pattern has a fixed energy. Its known mean fixes that value.
* Require a finite variance on one independently phase-randomized wave of positive brightness. Every number pattern occurs with some weight in this mixture. The alternative fails because its rare large readings give an infinite variance.

A finite data set cannot prove a variance is finite. There is a more direct comparison. Turn each measured energy $Y$ into $1/(1+Y)$ and average. On the chosen calibration mixture the usual rule predicts **.63212** and the alternative predicts **.69060**. The transformed reading always lies between zero and one. Given the complete mean calibration, exact equality at the lower value even fixes the reported probabilities for a noisy meter.

The alternative is a mathematical counterexample, with no evidence that a physical oscillator has that energy. Conventional quantum mechanics gets the familiar ladder more directly by identifying the Hamiltonian that generates the measured phase rotation. Our argument isolates the assumption needed when starting only from the classical wave energy. It still needs a scale in joules, a reason it is shared, and an explanation of what happens on an individual launch.
