# 59S · Check what the silent detector is holding

[Proof](silentbudget-proof.md) · [Checks](silentbudget-check.md) · [Literature and protocol](silentbudget-protocol.md)

Trying to measure how fast a detector can fire at the very instant of launch may be hopeless. There is another way to guarantee that the time of a report tells us little about its path.

1. On uninterrupted runs, count how many launches report in each early window. Keep the first unresolved time bin in full as possible error.
2. Stop separate runs at random. While the detector is silent, measure its remaining excitation above a calibrated floor. Assign zero after a report.
3. On other random stops, check whether the silent wave still recombines. Count all misses per launch.

If the energy stays bounded, very few reports come immediately, and the silent wave almost always passes, the **entire** time and path law must approach independence for the autonomous meters studied here. This includes meters with an arbitrarily fast initial response. In simple terms, we can start the timing argument again a little after launch. A meter cannot be extremely energetic at every possible restart without paying for that energy on the random checks.

![The early response can grow while the energy integral stays bounded. A finite early bin leaves a floor in the guarantee.](silentbudget.png)

At realistic sample sizes this general guarantee can be weaker than simply counting reports. A calibrated test at one oscillation frequency is much easier. The result exposes a physical resource behind the counterexamples. It still takes a specific survival law, an energy scale and a mechanism for registering a count for granted.
