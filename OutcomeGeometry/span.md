# 35C · Can one entire window of distances still miss the phase?

[Search and fixed comparison](span-protocol.md) · [Proof and error bound](span-proof.md) · [Previous experiment](delays.md)

Make a copy of a wave and slide it past the original. Record the minimum cost of the difference for every delay up to one second, including every fraction of a second. Suppose two waves give exactly the same record. Suppose we even know they have equal action and energy.

**They can still disagree in a phase comparison at 0.85 seconds.** The unit second is arbitrary. Scale the frequencies accordingly for a shorter experiment.

![The spectra are different. The squared distances are identical over the first window and then diverge. The phase already differs inside the window.](span.png)

The [earlier example](delays.md) left gaps between sample times. This time even perfect interpolation cannot help. Put two changes to the distance curve entirely beyond the observed window. Balance them so the mean energy stays unchanged. The [construction](span-proof.md) realizes this with two nonnegative spectra of ordinary positive frequencies. Their difference in signed phase reaches **4.28 milliradians** at the chosen delay.

The error becomes smaller very quickly toward zero delay. Matching the energy removes the linear part of the ambiguity. At short delays the largest possible discrepancy in the phase argument is bounded by a constant times the **cube** of the fraction of the window used. Our pair shows that the cubic power cannot generally be improved. The constant in our bound is conservative.

## What would a reader see?

Use a coherent field controlled by the two paths of a single excitation. Attach the given light on one path and its translated version on the other. Compare the paths in a quarter-turn analyzer, using the phase convention of the [preceding test](delays-proof.md). At the fixed delay the model gives **54.5300% versus 54.6063%** at the plus output. Both waves have action one in the chosen units. Energy above vacuum is about 3.24755 times the action unit divided by the window length. The conventional calculation and the geometric calculation agree. This tiny difference challenges a rule using only the stipulated finite window and the two totals.

The exact spectra extend to arbitrarily high frequency. A truly band-limited apparatus cannot give this exact counterexample. Its distance curve is analytic, so ideal values on even a small open interval determine the rest. Finite accuracy changes the situation. Cutting off the tails gives two finite-band spectra that match as closely as desired on the window while retaining a phase difference. Uniqueness of analytic continuation does not make it an accurate measurement procedure.

## A bad first experiment

For the frozen settings, even allowing only .0001 systematic uncertainty in the difference, the conservative design calls for [66,896,476 independent attempts per wave](span-test.csv). Use the tabulated .000381428 threshold on the absolute difference, .01 two-sided risk for equality and at most .01 miss probability at the specified effect. Compare the full range including unresolved trials. Reject equality if the smallest possible absolute difference exceeds threshold, and reject the specified contrast magnitude if the largest falls below it. No other setting enters the decision.

Independently calibrate the angular frequency distribution and tails, total action and energy, coherent control phase, path overlap, preparation purity, detuning and analyzer losses. Interleave the two pulse types in hidden random order and keep all launches, including missing, multiple and late readings. A practical test would need quantitative tolerances for the distance-only competitor's response to **small** mismatches. No finite experiment can reject an arbitrary discontinuous function of infinitesimal spectral differences. The [three-time comparison](delays.md) has a much larger signal and simpler controls.

Nothing is sent back in time. Two prepared waves that differ in their spectra are being interrogated by an incomplete kind of measurement. The next step is to ask what easily measured quantity would supply the missing information inside the window.
