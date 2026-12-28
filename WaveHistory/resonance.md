# 27J · Does a vibrating absorber know the size of one step?

[Research index](README.md) · [Prior work and frozen test](resonance-protocol.md) · [Proof and instrument](resonance-proof.md)

Strike a tuning fork gently. Strike it harder. The pitch can stay the same while the stored energy changes. That is already a counterexample to the idea that repeating a motion at one frequency specifies how much energy a push can supply.

Here is a harder test. Suppose the fork is already vibrating in some unknown way. Can we tell if its measured energies line up in steps without measuring that starting vibration?

**Use three possible pushes.** After preparing the oscillator, choose at random. Half the time leave it alone. The other half, push in either of two opposite directions with equal chances. Calibrate the push so it would give a classical oscillator at rest one quarter of a proposed energy step. Take one final energy reading. Repeat with fresh preparations.

![The three pushes, the energy dial for a classical oscillator at rest and the measured average arrow lengths](resonance.png)

## Turn each reading into an arrow

Wrap an energy ruler around a dial so that one proposed step makes a full turn. Each reading gives one unit arrow. Average the arrows, then take the length.

* **A ladder of energies.** Every rung gives the same direction, even if the bottom rung is unknown. The ideal length is 1.
* **A classical oscillator initially at rest.** With no push the arrow points right. Either push gives a quarter turn. Their average with the stated probabilities has length $1/\sqrt2$, about 0.707.
* **Unknown initial vibration.** The final energy can be higher or lower, depending on whether the push helps or opposes the motion. These changes have opposite signs for the two pushes. The [geometry of the sum](resonance-proof.md#three-final-energy-readings) shows that no distribution of starting positions and velocities can lift the classical average above 0.707, provided the choice is independent and the meter faithfully reads continuous energy.

There is no measurement of three incompatible futures on the same launch. Each launch supplies one arrow. A fixed error in the zero of energy rotates every arrow together and leaves the length unchanged.

## What could fool us?

In 12,000 synthetic launches per mechanism the quantum oscillator scored **0.932**, a classical oscillator at rest scored **0.658**, and a classical oscillator with random initial vibration scored **0.145**. A classical meter that rounded each reading to the nearest rung scored **0.932**. A source allowed to know the push in advance also beat the limit. [Complete comparison](resonance-test.csv).

Counting integer labels produced by a spectrometer would build the effect into this test. It requires independent evidence about continuous energy response, drive calibration and hidden feedback. The result concerns the combination of motion and readout. It cannot locate which part supplies the steps.

## What one push tells us

An oscillator initially in its ground state and driven by the specified force gains **one quarter of a step on average** under the conventional model. About 77.88% of ideal final readings show no increase, 19.47% one step and 2.65% two or more. A classical oscillator at rest always gains a quarter step. The average alone misses the difference. With a different starting ensemble even the variance can agree. [Energy changes](resonance-energy.csv).

The free classical and quantum motions have the same measured frequency. A classical force drives both. The conventional calculation inserts a ladder with spacing $\hbar\omega$ and a rule for measuring energy. The dial needs a candidate spacing chosen independently. Its angle is a way to display data. It is neither the oscillator's phase nor a physical direction through which light travels.

**Verdict.** Resonance fixes the response to a push in this model. It fails to set the size of an individual energy step. A calibrated dial could test the continuous-energy explanation. Since an untrusted meter can fake the effect, the next question is whether a second reading can expose the deception.
