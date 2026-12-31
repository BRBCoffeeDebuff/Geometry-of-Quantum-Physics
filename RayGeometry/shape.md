# 34P · Which colors help a clock compare two pulses?

[Research record](README.md) · [Question and prior work](shape-protocol.md) · [Derivation and numerical checks](shape-proof.md)

Send a known pulse to a beam splitter and a copy into the other input. Arrange for the waves to cancel at one exit. Any light there tells us the inputs differed. A time shift changes each color by a different angle, so a shifted pulse leaks out of the dark exit. A faint leak can still give no count. We call that a false match.

**With one pulse's worth of reference energy, an exact copy misses 59.45% of the shifts. Shaping the reference and the splitter together brings this down to 58.41%.** These are calculations for one specified pulse, one time unit of shift and ideal detectors. We require that an unshifted pulse always pass.

![A shaped reference moves energy away from low frequencies. As filter degree increases the shifted acceptance approaches 58.41 percent. A short filter misses the advantage.](shape.png)

A very slow wave barely changes in one time unit. A very fast wave costs more energy per photon, and some frequencies turn almost exactly a whole cycle. Spend the reference energy where a change is easiest to see. To keep the original exit dark, change the mixing ratio along with the reference.

## Keep the failures

* The shortest [filter tested](shape-filter.csv) raises false matches to **59.81%**. The best of seven, degree 256, gives 58.409%. It uses delays up to 64 time units plus a decaying response. Its cost includes a precisely shaped and synchronized reference, a long collection time and frequency-dependent mixing.
* Double the shift without changing that filter. The copy gives **36.79%** and the filter gives **38.34%**. A design tuned using the actual answer to each trial would fail the comparison.
* Advance the reference by .05. Even a perfect detector now rejects .193% of originals and accepts 60.55% of unit shifts. The small gain disappears. See the [timing and loss controls](shape-loss.csv).

The [boundary distance](budget.md) gives 35.35% for a measurement with unrestricted access to the original state. Here the apparatus can use only passive, stationary mixing, independently supplied coherent light and vacuum detection. A coherent pulse has both a vacuum component and a continuous range of positive energies. The [discrete clock bound](energyref.md) concerns a different reference.

## What an instrument would measure

Generate trials with the specified spectrum and a separately prepared companion pulse. Alternate the two receiver designs in randomized blocks. Fix the degree-256 design before collecting records. Calibrate the relative optical phase, timing, input energy, complex splitter response and response tails independently. With bright inputs, a power meter can measure dark-port energy. With weak coherent pulses, count trials with no detection anywhere in that port, keeping every launch. Use unshifted trials to check leakage and dark events, an independent source to measure efficiency, and gates long enough to bound missed light and carryover. Both the reference preparation and any timing signal used by the gate belong in a real resource audit.

For a single predeclared discrimination between the two ideal **shifted** rates, require combined absolute bias at most .0005. Use [103,544 independent shifted trials per design](shape-test.csv). Below .589305 reject the copy prediction, above it reject the degree-256 prediction, using the unrounded midpoint. Apply each directional test to the design it checks, with at most .01 error per test under its law. For unresolved trials use the entire possible interval, requiring it to clear the cutoff. Report inconclusive if the bias budget, independence or original-acceptance calibration fails. This checks the predicted ordering across a fixed threshold. It cannot certify optimality. The alternative delays, budgets and other filters are diagnostics. A simultaneous claim at .01 family risk for both directions would require a correction.

The shortest explanation uses ordinary interference and the vacuum probability of coherent light. The minimum over a sheet helps identify the unrestricted distance. Designing this restricted instrument requires additional optical information. Nothing here derives a detector click from a wave or demonstrates new physics.

[All energy budgets](shape-data.csv) · [Finite filter coefficients](shape-taps.csv) · [Full argument](shape-proof.md)
