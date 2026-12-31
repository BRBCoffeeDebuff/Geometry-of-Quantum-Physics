# 34E · Can a spring tell us how far two states are apart?

[Research record](README.md) · [Comparison fixed first](force-protocol.md) · [Derivation](force-proof.md)

Hold a spring away from its resting point. Change the force suddenly. The spring is still where you left it, so it now has energy to spare. You can calculate that energy just by knowing where the spring would settle at each force.

A quantum source offers an extra reading. After the switch, ask whether it occupies the new lowest energy level. Suppose every other outcome costs at least one energy unit. If the spare energy averages one hundredth of a unit, at most one trial in a hundred can show an excitation. This is the familiar [energy test for ground states](force-protocol.md).

**The useful link.** When the controls enter the energy operator linearly, the static force response determines that spare energy for *any two settings*. A quadratic response and a gap of at least one turn the energy test into the distance bound we previously [assumed](clock.md). The same response fixes the mean energy when the force is removed. If freely running the source rotates all the control phases at unit rate, the earlier theorem then gives every overlap, including the phase around a loop. These are strong source conditions. A single response measurement near rest cannot certify them.

## Try a reversal

Use units with the free angular frequency and the reference energy step set to one. Prepare the lowest state for force $+1/2$. Switch to $-1/2$ and ask whether the new ground state is occupied. Read out the energy before allowing relaxation.

| Source | Mean excess | Gap after switch | Ground probability from energy bound alone | Actual ground probability |
|---|---:|---:|---:|---:|
| Harmonic oscillator | 1 | 1 | At least 0 | 0.367879 |
| Two levels | 0.707107 | 1.414214 | At least 0.5 | 0.500000 |

The first row shows why the distinction matters. The bound is useless for this large jump. The oscillator probability follows by using the conditions along *all* small changes and the clock, or directly by the standard displaced-oscillator calculation. For a much smaller change, from 0.5 to 0.6, the oscillator bound gives at least 0.99 and the exact answer is 0.990050.

![The slower reversal brings both sources closer to their new ground states. A third level with a strong link breaks the estimate made from the origin alone.](force.png)

The two-level source has the same small-force response at zero as the oscillator. Farther out it saturates. With a third level a strong link can do the opposite. The right panel shows a change small enough that a unit distance bound would allow just one excitation per million. At force 0.138 we calculate about 432 per million. Dividing the **actual** excess by the **actual** gap still bounds this probability.

## What an instrument would report

Use a tunable mode with independent control of two drive quadratures and a separately characterized energy measurement at the final setting. Spectroscopy determines the gap to accessible excitations. A lower bound covering dark states needs extra information about the source or an invariant preparation sector. Record the drive waveform, the final level or an unresolved result, and the work calibration. Use fresh preparations. Estimate the static response separately, check the force coefficients and compare free evolution with phase rotation. Classical measurements on an ideal spring give the same excess of one in a reversal. A fraction of runs in a distinguished quantum ground state needs a specified readout law.

For the [one fixed comparison](force-test.csv), assume independent trials and at most 0.005 total absolute probability bias per model. With 618 trials, reject the sudden oscillator prediction on the high side if the ground fraction exceeds 0.433940 (269 or more). Reject the two-level prediction on the low side at 268 or fewer. The single-model Hoeffding error bound is under 0.01. For unresolved trials reject only if the entire range of compatible fractions is on the rejecting side. A source can agree with neither law. A calibration failure makes the comparison inconclusive.

At duration 0.1 in inverse angular frequency units the [calculated switch bias](force-time.csv) is below 0.00042 for either ideal model. At 0.4 it exceeds 0.005 for the two-level system. Budget initial thermal occupation, finite switching, drift, relaxation and classification together. Check readout with independently prepared known levels. Use the other pairs as diagnostics only. This compares source implementations within quantum mechanics. No physical trials were performed.

## Has the geometry simplified anything?

We replaced two conditions on an unknown family of states with properties of a driven source. This helps when energies are accessible and interference between preparations is difficult. For a known oscillator, completing the square is shorter. The new reasoning becomes useful when we only know the static response, clock and spectral bound. It leaves the ray and probability framework, the action unit and the preparation of a single excitation open. The force pair is a coordinate in control space. A shorter route for light through spacetime has not followed.

**Next.** Does the gap requirement merely make the proof easy? Seek a source with an exact quadratic response and the same clock whose states move farther than the bound allows.
