# 30V · What the two surfaces can read

[Research record](README.md) · [Screen and frozen comparison](surface-protocol.md) · [Derivation](surface-proof.md)

A first screen takes a small sample of a pulse. The rest travels to a second screen. Each screen mixes its wave with a reference to read one component. Turn the references between trials to reconstruct the joint pattern. The pulse leaves a measurable trace at the first screen before reaching the second.

We can send a known change forward and measure how much it turns. We can also measure how much each reading fluctuates when nothing is changed. **The turn and the noise tell us different things.**

In this example the first splitter transmits 64% of the intensity. The transmitted arrow is 80% as long, and rotates by .73 radians. A wave entering the other port also contributes to both readings. Undo the rotation in the choice of reference angle. Take .8 times the early reading and .6 times the late one. The original signal cancels perfectly, leaving just that other wave.

## One curve, two possible scales

Suppose the isolated wave has a bell-shaped distribution of variance .50 in calibrated units in every direction. A quantum oscillator with action step one can give exactly this curve in its ground state. An oscillator with a step of one half can give it with a mean occupation of one half. Even the full set of two-screen quadrature histograms agrees when the other input is matched as well.

![Identical quadrature curves from different assumed action steps. The number distributions on the right are inferences, not measured counts.](surface.png)

The green curve shows a different intervention. Add more fluctuations at the spare port, taking its variance to .85. The height and width change. The turn of a controlled pulse stays exactly the same. The [designed test](surface-proof.md#what-an-instrument-could-reject) distinguishes these noise levels. No number of such observations separates the two overlapping curves.

## What the geometry earns

The pair of rotations makes it easy to follow the useful wave, isolate the unused input and see why an earlier reading is unaffected by a later adjustment. A calculation that pairs a wave history with a second variable enforcing its forward evolution gives the same result. It involves a stationary point with both rising and falling directions. Reading that construction as light choosing a shortest path would be a mistake.

The [prior result on Gaussian states](surface-protocol.md) explains the ambiguity. A noisier state can hide a smaller action scale. Certifying that a particular input really is in its ground state would change the inference, at the price of an extra physical assumption. The model also needs an independent reference and calibration. Classical fluctuating waves reproduce these measurements exactly.

Here and below, varying the action step means comparing mathematical descriptions compatible with a restricted record. The accepted physical value of Planck's constant is not being varied in a lab. A scale inferred inside the quantum oscillator model would still leave open why a detector should make a single discrete payment.
