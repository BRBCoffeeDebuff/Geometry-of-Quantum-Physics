# What would an early clue tell us?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-many-questions.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine trying to guess the outcome of a test from the energy already at each detector. Write down both guesses before learning which question will be asked. A geometric controller can be built to make the guesses perfect. Can it still give the right answers if we quietly switch the input?

**The cleanest test uses one target, four checks and two possible questions.** Each check has a certain answer to one question. The receiver never learns which input it has except by interacting with the incoming two-level system. Add the chance of predicting the target incorrectly to the chance of answering a matched check incorrectly. Within ordinary quantum theory this sum is at least **7.612%**. The best compromise makes equal errors.

![Calibration error versus wrong prediction, with the best possible tradeoff](oneblind.png)

This is a statement about an accessible early record. A hidden coordinate that supplies no such record escapes it. So does a device told which input is coming. Any claim based on an experiment has to specify which other signals could carry that information.

## Three different questions

| What is held fixed? | What follows? |
|---|---|
| One hypothetical point supplies the answers and the builder may select the wiring. | [81F](splitfilter.md) rejects many four-question designs by counting the required stores, before choosing angles. Four questions remain undecided. Five work. |
| Two stores are read before the setting, and a calibrated qubit supplies the final answer. | [81G](priceofchoice.md) shows why the correct rates and perfect payment need at least 1.7071 spare pulses. A switch driven by the balances can manage with one. |
| The incoming qubit alone is trusted. The receiver can consult the stores again. | [81H](oneblind.md) gives the prediction test above. A single pure target suffices to constrain the device on every input. A third input level can invalidate that conclusion. |

## Where the geometry helps

The sphere picture makes the best compromise easy to remember. Turn each measuring direction halfway toward the direction that makes your early guess certain. Turning a little improves the guess at a small cost on the check signals. The [proof](oneblind.md#technical-appendix--an-exact-noisy-comparison) shows why no auxiliary memory improves the compromise. The half-angle refers to the sphere of states. It says nothing about light cutting a shorter path through space.

For the observed rates alone the ordinary projector still needs fewer assumptions. The controller also needs an initial balance, a preparation-dependent rule, a prescribed payment size and, for a sequence, a physical way to reload. No fixed unit of action emerged. No experiment was performed. The immediate practical question is how much a weak extra signal identifying the target could change the prediction test.
