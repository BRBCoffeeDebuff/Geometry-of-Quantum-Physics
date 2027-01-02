# 56H · What one dark click should cost

[Proof](darkweight-proof.md) · [Checks](darkweight-check.md) · [Literature and protocol](darkweight-protocol.md)

The [previous test](splitbit.md) compared two counters. It failed below 58.58% efficiency because an extra photon could hide a badly transferred message.

**Keep both click rates and the guarantee works at every positive matched efficiency.** A split photon takes two paths. The device acts in one. The other carries the reference. Recombine them and count how often each detector clicks, with all launches in the denominator. Include double clicks in both totals.

At 50% efficiency take the bright fraction, subtract **4.7913 times** the dark fraction and double the result. That is a lower bound, up to the displayed rounding, on the fidelity to perfect transmission of half an entangled pair. For 49.5% bright and 0.2% dark the population bound is about **97.08%**. A sample needs error bars.

Why this unequal penalty? A bright click can be supplied by many extra photons. But those photons find it difficult to cancel at the dark port. A single bypass photon can give them only so much help. The most effective impostor uses just two photons in total at the final mixer.

![Two photons set the largest allowed bright to dark ratio for contamination. At low efficiency even a small dark rate can be costly.](darkweight.png)

When efficiency drops it takes more trials and tighter background calibration to resolve the guarantee. A broken reference path also invalidates the argument. This is an extension of an ordinary quantum interferometer test. The source still supplies a known photon, and the apparatus still supplies definite records.
