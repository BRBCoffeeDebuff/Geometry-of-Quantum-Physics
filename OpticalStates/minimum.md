# 36J · When emitting as little as possible fixes every count

[Previous question](emission.md) · [Literature and design](minimum-protocol.md) · [Derivation](minimum-proof.md) · [Tests](minimum-check.md)

A clock change can amplify one part of a wave while shrinking the part a quarter-cycle away. Look at just one of these pairs. A device stretches one component by about 27% and shrinks the other by about 21%. It can draw energy from a pump. You can measure these two gains with weak signals.

Now switch the signal off. **What can you predict about individual readings from the gains and the average number of photons?**

## When a mean is unusually informative

The [previous study](emission.md) found a minimum mean number of photons. At exactly that minimum, the device has used up all the freedom it has to add fluctuations to an empty input. The output must be the usual squeezed vacuum. This is a specific state with photons appearing in even groups. For our example, the mean is .0576 photons per launch. **About 2.76% of launches contain light.** Assigning one photon to each of 5.76% of launches gives the same mean but fails the other constraints.

A useful picture is to undo the ideal stretch. Any leftover light is evidence that the output was wrong. We can bound how much light would remain from the two measured gains and the original mean, even without building the inverse device. If the mean is .0580 at the stated gains, the chance of any light before undoing is between 1.99% and 3.66%. Nearby values of the mean yield nearby distributions.

## Why the same test can miss a broken device

![As the empty-input error falls, the range of allowed lit rates closes while the number returned on a two-photon input grows.](minimum.png)

Test an even stronger claim. Suppose we know the **average waveform for every coherent input** exactly. At the exact vacuum minimum this identifies the whole operation under the assumptions in [the proof](minimum-proof.md). The reason is that one correct step from empty to one excitation forces the next step, and so on.

At any nonzero tolerance the conclusion can fail spectacularly. A mathematical device with an internal memory can hide a tiny amplitude at a very high energy. The high level more than compensates for its small amplitude when measuring the field. In one example the extra emission on an empty input is about one millionth of a photon on average. The mean field is right on every wave. Yet if two photons enter, undoing the intended stretch gives **2,097,154 photons with certainty** instead of two.

That device would need a very large power supply. An independent bound on its output energy restores a convergence guarantee. The simplest check against this particular failure is to try two incoming photons.

These are predictions inside conventional quantum optics. The geometry helps reveal when fluctuations are tightly constrained. The argument already uses the quantum relation between a field and a count. It explains neither the size of Planck's constant nor which launch gives which result.
