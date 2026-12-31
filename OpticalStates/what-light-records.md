# What can light remember about a path?

[Research plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Earlier tests of a deposit](what-a-clock-weighs.md) · [Reproduce Notes 47A–47J](README.md#replay)

Imagine a particle taking two possible paths through an interferometer. Each path makes a little transmitter emit a different pulse. Bring the paths back together. Do the stripes fade? If they do, can somebody far away tell which path generated the pulse? If a hundred people receive signals, are there a hundred independent records?

**In a warm field, fading stripes can tell us very little about what the listeners know. Shared noise can also make many listeners repeat the same mistake.** That is the main lesson of these ten studies. None requires a change to quantum mechanics.

## The useful distance in time

Start with the difference between the two waves. Record its signed amplitude as a function of time, at the same observing surface. Think of the recorded amplitude as the speed of a pen. Trace its accumulated displacement on the edge of a sheet. Hold the edge fixed and let the rest of the sheet settle to minimize the integral of squared slope.

The minimum measures a squared distance between the two histories, in units of action. In an ordinary frequency calculation each band contributes the energy in the **difference wave** divided by the band's angular frequency. This is the energy of subtracting the fields first and squaring afterwards. Two opposite pulses can have identical energies and a large distance.

Given two coherent radiation states in vacuum, standard quantum optics gives the surviving contrast directly as the exponential of minus this minimum divided by $2\hbar$. The sheet offers a way to solve a different question. With limited time and energy, how far apart can the pulses possibly be?

![Different endpoint conditions select different optimal wave histories](softrecord.png)

[47B](softrecord.md) proves a sharp answer. For pulses that balance in area, the minimum surface cost can reach about $0.24923745\,E_\Delta T$, where $T$ is the pulse length and $E_\Delta$ the energy of the difference pulse. If the time-weighted area must also vanish, the best possible cost falls to $0.14478759\,E_\Delta T$. At $E_\Delta T=8\hbar$ that raises the least surviving contrast from 36.9% to 56.0%. Both figures concern allowed waveforms. [47C](onesky.md) shows why one returning charge at a fixed positive radiation budget cannot simultaneously reach the second optimum in all viewing directions. The same motion looks differently timed from different directions.

The [mathematical result](softrecord-proof.md) also proves that the scalar modes alternate in symmetry and have no repeated positive eigenvalues. It covers a specific mixed boundary problem on a half-plane. Its [literature record](softrecord-protocol.md) identifies the question in the earlier work. No claim is made about priority or general domains.

## A surface with two possible far edges

For ordinary independent thermal oscillators the same problem lives on a strip. Time runs along its edge. Temperature sets the width.

| Question | Boundary condition on the far edge | Standard oscillator calculation |
|---|---|---|
| How much source interference survives? | Pin the edge at zero. | Multiply each squared displacement by the thermal noise factor. |
| How different are the two outgoing fields available to the listener? | Let the edge move freely. | Divide by the same factor to calculate root fidelity. |

[47D](warmstrip.md) proves that the two optimizing pulse shapes cannot be identical under the given finite-time constraints at positive temperature. A worked example leaves 1.6% contrast while any reader of the field alone gets at least 15% of the signs wrong. Including the field's purifying partner changes the accessible information.

Here **holography** has a precise, limited role. Boundary data specify a minimum in an auxiliary interior once its equation and far boundary condition are fixed. The time axis belongs to the recorded history. We have no evidence that light takes a shortcut through a second physical time coordinate. [Earliest arrival](../TemporalPaths/minimum.md) fails as a general rule for choosing an output. [Holographic imaging](../WaveHistory/hologram.md) and [gravity](../WaveHistory/window-proof.md) require additional physical inputs.

## How many copies of the answer?

Suppose two listeners must each read a sign correctly about 84 times in 100 and the source must retain at least 13.5% contrast. For independent thermal oscillators the cheapest signal costs 1.24645 units of thermal energy. [47E](copyheat.md) proves the frequency optimum. With opposite noise a strong adjustment saved signal energy and lost more than the saving in preparation. [47F](softnoise.md) finds a weak adjustment that saves 1.38% overall under reversible control.

![The value of pooling many readings depends on their shared errors](onenote.png)

[47G](onenote.md) asks the same question for an arbitrarily large array. In one design, the sign shifts just one diagonal coordinate of the whole array. Squeezing its conjugate variable keeps interference alive. Quantum uncertainty forces the readings to share an error. In a simulated 64-receiver array, combining every measured position still leaves about 2.28% error. One percent of thermal noise added locally before the interaction eventually destroys this effect. This is an engineered preparation.

## Three tests to keep separate

| Goal | Measurement | What could fool it? |
|---|---|---|
| Locate an energy deposit | [47A](randomgroups.md) randomly divides receivers and checks the returning light. A specified 49-port error becomes visible in a design with 925 launches. | A decoding circuit that learns the chosen switches by another route. The guarantee for arbitrary errors is much weaker. |
| Bound entanglement depth | [47H](depth.md) measures noise power along one diagonal and two local noise budgets. The 16-mode example requires at least six modes in an entangled group. | Replacing the noise reading by a Gaussian fringe formula. Four receivers sharing a random excitation number defeat that shortcut. |
| Test small groups by interference | [47I](thinfringe.md) uses one known translation and a local noise bound. The 64-mode example tests depth at most eight with 55,100 starts under the stated calibration. | Extra conditional operations or uncontrolled preparation and phase drift. This test tolerates non-Gaussian joint noise. |

These are alternative, calibrated proposals. No experimental data have been collected.

## A simple law with a subtle assumption

[47J](boxfringe.md) lets the receivers share any correlations consistent with a largest entangled group of size $k$. Every receiver must start with the exact thermal state of one oscillator. For fixed $k$ and many receivers, the largest possible contrast obeys

$$
 -\log V_{\rm best}\ \sim\
 \pi\sqrt{\frac{N}{k}\frac{E_\Delta}{2 k_{\rm B}\Theta}} .
$$

Here $E_\Delta$ is the difference energy at **each** receiver and $\Theta$ is absolute temperature. The square root balances the rarity of a very broad packet against the loss caused by shifting it. The first standing wave on an interval supplies $\pi$. The [proof](boxfringe-proof.md) includes mixtures that change the grouping on every trial. With only a local variance budget, the best separable contrast can instead be of order $1/N$. Thermal tails are doing real work. The leading rate alone gives no finite-sample decision.

## Assessment and next step

* **Proof.** We have sharp conditional limits on radiation, thermal records and interference. The strip and the confined wave make the optimizations easier to see. Direct quantum calculations remain shorter for most forward predictions.
* **Physical assumptions.** We still supplied the source coupling, quantum state space, thermal weights, phase controls, measurement rules and action scale. The cancellation of $\hbar$ from the last formula in energy units does not derive it. Neither the first standing wave nor the minimum surface chooses one irreversible detector outcome.
* **Prediction.** There is no observed effect and no disagreement with standard quantum mechanics. The proposed experiments discriminate preparations or implementations. For the original destination question, the [finite routing work](../PhaseRouting/FollowUp/README.md) remains separate from these tests of accessible records.
* **Next falsification attempt.** Give each receiver two different frequencies, keep the energy of its difference pulse fixed, and move that energy between the tones. Test the shortest energy-only law against the full oscillator calculation. Distinguish a receiver in joint thermal equilibrium from two individually thermal readings. A physical derivation of the coupling and a universal deposit remains the larger question.
