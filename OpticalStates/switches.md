# The dial can look like a wave even when the hidden response switches

[Plan](../RESEARCH_PLAN.md) · [Earlier obstruction](localdial.md) · [Proof](switches-proof.md) · [Checks and experimental design](switches-check.md)

Take the three-receiver experiment and replace two launches out of every hundred on average with three independent fair signs. This small change lets us build a fully local explanation of **every** equatorial measurement in the experiment, including arbitrary independent choices at the three receivers. The [two-setting test](twodials.md) still rules out the projected-arrow explanation.

## A recipe that works

A source picks a row from a [list of 82 possibilities](switches-rules.csv). It shuffles the three numbers on the row and sends one to each receiver. Each number names one of twelve directions. Each receiver privately chooses an angle close to that direction, using the same rule no matter where the analyzer points.

Now each person turns their own dial. If the private direction lies within a quarter turn of the dial, they report plus. Otherwise they report minus. No one needs to know what the other receivers chose.

![Each receiver gets a direction and privately chooses a nearby angle. The averaged private response has flat shoulders. The shaded range of noise permits this local model while excluding projected arrows.](switches.png)

An individual sign switches abruptly. With one fixed instruction the average has a flat top. Yet averaging over the shared list produces all the smooth quantum fringes. Even the correlations among all three signs agree exactly. There is a reason the first test still works. One local instruction can be certain of plus for **two distinct nearby settings**. A projected unit arrow could give certainty along only one.

## What changed?

An exact zero was crucial in the [ideal finite-memory obstruction](localdial-proof.md). Now that previously dark triple appears on one launch in 400 before losses. Nothing in that obstruction forbids the short list here. The proof does not decide whether an unlimited supply of shared randomness suffices without noise.

The two models cost different things. Conventional quantum optics uses a three-qubit state, a noise level and a measurement rule. This classical construction replaces that calculation by a large probability table, twelve local responses and independent random draws. It resolves a logical question about locality. It provides no simpler origin of quantum physics and no reason why the detector registers a unit of action.
