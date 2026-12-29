# 36O · A test with a single attenuator

[How the missing area arose](area.md) · [Prior work and design](attenuate-protocol.md) · [Proof](attenuate-proof.md) · [Calculations and apparatus](attenuate-check.md)

Two sources give the same chance of silence at every setting of a reference wave. Send them separately through a splitter that keeps half the power, with the other input empty. Ignore the discarded output.

**Must their quiet curves still agree?** If the original scan captured everything this device needs to know, they must. An overlooked pulse shape can break this expectation.

![The same incident curve for two mixtures becomes two distinct curves after a single half-power pass](attenuate.png)

In the [two-mode example](area.md), the meter responds to a second pulse shape beyond the reach of the reference. We can make two mixtures whose original curves agree exactly. After one pass their quiet fractions at zero reference are **32.22% and 27.89%**. Even though less light reaches the meter, a distinction has become visible. Conventional optics predicts this failure.

## What if equality always survives?

Suppose every pair with identical scans stays identical through this one device. Suppose also that repeated passes bring every fixed input back to the empty response, that displacements behave as expected and that we can use independent mixtures, splitters and conditional preparations. Then the integrated area under **every** single-port curve is fixed by the blank. This is just the calibration that was missing for [the reconstruction using only on/off detectors](silent.md).

The trick is to find a way to compare unequal areas using two curves that are exactly equal. Add random wave noise to the unknown signal. An ordinary random wave can imitate the resulting shape up to an overall factor, the unknown area. Make two copies of the recipe. Move the noisy part a little in the first recipe and move the ordinary part instead in the second, weighting them so the curves coincide. After repeated passes, both parts must approach the same empty response. The two recipes can keep agreeing at every setting only if the original factor was one.

This removes the need to assume the area formula directly. It replaces it with an assumption about what the attenuator can distinguish. It does **not** prove that all physical detectors are complete. Even one incompatible pair would reject the new assumption for that apparatus. Checking a finite set of agreeing curves cannot establish it for every preparation.

The argument fixes relative areas in calibrated units. The value of the unit, the origin of a particular click and the extension beyond this optical setting are still open.
