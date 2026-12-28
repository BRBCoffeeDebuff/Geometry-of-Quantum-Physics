# 32L · How much light would miss the return?

[Research record](README.md) · [Known distance theorem and design](returngap-protocol.md) · [Derivation and checks](returngap-proof.md)

Leave the time of the decision open. Look at one surface across three light paths. Give the model any waves it likes at that surface, even pulses with different energies or a mixture of polarizations. Only afterward choose at random what the light will encounter.

* **Direct.** The model must gather the energy at a brightest pad. Measure how much the two blue pads gain together.
* **Return.** Reverse the optics for one specified reference wave. Measure the energy in the two exits that should be dark. This is light that missed the return, even if it made no visible spot.

Send a photon in the reference wave. It has a 21.13% chance of reaching a blue pad. Run the optics backward instead and it returns perfectly. What wave could make a blue pad brightest and also return?

![The closest wave to a blue win and the optimal test strength](returngap.png)

## Equalize the two closest rivals

For the reference, each blue pad receives 10.57% of the energy and orange receives 78.87%. To see the shortest way to a blue win, draw the **amplitudes**, the square roots of those three shares. Move the tip to the plane where a blue amplitude equals the orange one. The nearest point averages those two amplitudes. Scale back to unit length. That gives the green bars.

Even this best possible blue winner leaves **15.85%** of its energy outside the matched return. Enough blue payments to reproduce the ideal photon rate would cost at least **3.35% of one reference unit per launch** on average. The result applies to mixed waves and arbitrary earlier changes in their energy distribution. We cap both energy readings at one unit so very bright pulses cannot dominate the conclusion.

The square-root bound is [known in a different setting](https://arxiv.org/pdf/2008.07230#page=10). In a classification problem it tells how far the input has to move before the winning label can change. Here it tells a calorimeter how much energy to look for. This is a shortest distance in the space of wave descriptions. Nothing has traveled along that shortest curve in physical time.

## What made this test fail

An instrument that reports only the brightest return exit can hide **all** the missing energy. The green wave still sends 84.15% to the right exit. A receiver that gathers that pulse back onto the brightest exit makes the return look perfect. We need a calibrated energy reading before such a second transfer, or a different optical test. [Failure controls](returngap-control.csv) also include a lossy meter and advance knowledge of the switch.

In [simulated photon records](returngap-test.csv), 6,663 of 32,768 direct trials paid the blue side and none of 32,768 inverse trials reported residual energy. Losses and rare dark events were included. That result tests the proposed comparison under the stated instruments. It is no measurement of a real departure from quantum mechanics.

This version removes the [earlier division of pulses into timing classes](deadline.md). It assumes the final payment rule on the direct side and a trusted energy response on the return side. Both accounts still need a reference energy and calibrated optics. The ordinary photon calculation gives both predictions directly from a specified state and its inverse.
