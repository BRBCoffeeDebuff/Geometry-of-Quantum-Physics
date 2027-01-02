# How bright is close?

[One pulse](../ONE_PULSE.md) · [Previous guide](three-tones-one-clock.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine sixteen pure tones. Every tone carries the same intensity and the spacing between neighboring frequencies is constant. Hold their strengths fixed. Change only where each one starts in its cycle.

If their crests arrive together, you see a bright, narrow pulse on every beat. Bend the phases across the band and the pulse spreads. Both pulses deliver the same total energy per beat. Which instrument can tell the difference?

![Two pulses with the same energy and different concentration in time](intensityfit.png)

## Two meters and a missing tone

One meter measures the signed wave voltage, cubes each sample and averages. For harmonics 1 through 16 it automatically compares all the sums of two tones present in the list. For example, $2+5=7$. A time shift cancels from each comparison. [The cube test](signedcube.md) can certify a good common shift. Slide the entire set of tones into a high band with no such sums and the meter reads zero for **every** pulse shape.

The second meter measures intensity, squares it, then averages. This checks whether two pairs with the same total frequency add coherently. For example, $2+7=4+5$. Slide the entire band upwards. Both sides gain the same amount. The comparison survives. The meter is equally happy with every starting time and every common rotation of the phases.

Try a puzzle. Keep only tones 1, 2 and 4. Turn the fourth upside down. What does the second meter say?

Every unordered pair has its own sum. There are no different pairs to compare. The meter reports perfect alignment, even though the first two tones already fix a timing and phase convention incompatible with the fourth. [The missing-line example](intensityfit-missing.csv) is why independent spectral calibration belongs in the statement.

## A distance in the space of histories

For a complete flat band, slide the ideal pulse back and forth in time. Allow an overall rotation of its complex field as well. At each setting compare the two fields throughout a period and measure the RMS difference relative to the reference RMS. The smallest such distance is $\sqrt F$. It is a distance between entire wave histories. The minimization is ours. It does not show that light visited several routes and physically selected the shortest.

Suppose the squared-intensity average is 99.9% of its aligned value, including allowance for instrument error. The fractional deficit is 0.001. The [finite bound](brightlimit.md) gives

$$
\text{relative RMS distance}\ \le\sqrt{0.68\times0.001}<2.61\%.
$$

This sharper rule is proved for deficits up to 0.0032. A few tones can still be wrong. The proof removes the two undetectable rotations and takes running sums across the tones. The resulting difference equation is a classical one for Hahn polynomials. It explains why small changes confined to the two ends of the spectrum can be especially hard to see. Those changes set the best possible limiting factor of two thirds inside the square root.

## What holography supplies

A calibrated hologram of a boundary wave can supply complex coefficients for comparison with a second record. Their relative phases can be used to synthesize the equal-strength test pulse. That procedure spends two full records. The single physical meter suffices directly when the reference is the known aligned pulse and the input is calibrated. Losing spectral lines, using a slow intensity sensor before squaring, or mixing unknown spatial modes can invalidate the inference.

| Comparison | Required inputs | Quantities fitted | What remains |
|---|---|---|---|
| Shortest conventional calculation | $d$ complex Fourier coefficients and the meter response | None for the forward prediction | Sum products with equal frequency totals |
| Boundary distance from full data | Known strengths and $d$ phases | One shift and one common angle | Exact best match from the peak field magnitude |
| Inverse guarantee from one number | Equal calibrated strengths, complete band, spacing, response and reference maximum | Same two freedoms, values unidentified | A bound on the distance, without recovering the waveform |

The geometry gives a concise inverse statement. Ordinary Fourier optics gives the same forward prediction. The measurement is blind to the absolute action scale because it uses a ratio. An ideal two-photon absorption signal vanishes on a single photon. That is a reason to investigate the role of independent preparations, a shared clock and a reference in a one-photon version. Explaining why a single detector produces a definite record still requires more physics.

[Search and controls for the signed meter](signedcube-protocol.md) · [General proof and gap failure](intensityfit.md) · [Sharper result, precision and replay](brightlimit.md)
