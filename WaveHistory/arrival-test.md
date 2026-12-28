# 27C · A clock comparison that keeps both outputs

[Reader explanation](arrival.md) · [Mathematics](arrival-proof.md) · [Frozen comparison](arrival-protocol.md) · [Code](arrival.py) · [Figure script](arrival_plot.py)

## What a laboratory would see

Use a common pulse source, split polarization controls and independently characterized opposite chirps. Interleave preparation signs in random order, with an external time reference. A coherent laser and two calibrated power traces suffice for the normalized classical comparison. Sum both traces before taking the temporal first moment. For a photon version supply one excitation with the specified envelope and a flat detector response across its narrow band. In the ideal device one of the two outputs registers per launch, and the empty and double probabilities are zero. The same two conditional temporal waveforms multiplied by their branch probabilities give the joint law. This comparison cannot distinguish those two ordinary descriptions of the mean.

In the 10 ps example the nominal relative delays are 10 and 20 ps. Use a common calibrated offset including both mean physical delays. The predicted means after subtracting it are 8.825 ps and 1.194 ps. Jitter with standard deviation 2 ps, centered and independent of port and sign, preserves an unclipped mean. A 60 ps symmetric recording limit about the reference saturates outside readings at its edges. Do not discard them.

Verify the incident temporal Stokes traces and the two separate spectra with independent taps. Use an external reference or shearing interferometry to calibrate the changing common phase. Verify the two differential delays with separate polarizations and phase compensation using a broadband interferometer. A fixed phase error multiplies the predicted contrast by its cosine in this model. The control with a quarter-turn error eliminates the effect. Check spectral response, dispersion beyond ideal shifts, branch gains, clock zero and jitter separately. In particular, calibrate any timing offset between the two meters. Unequal weights make an offset appear as a change in arrival. An offset on just the plus channel contributes 0.38153 times its size to the contrast. A 0.1 ps allowance per mean is demanding and is an assumption here.

This local apparatus has no remote setting. Preserve sign, port, time, missed and coincident records for every physical launch. There is no calibrated model here for spurious photons, dead time, dark events or competing clocks on a multiple record. In the bounded statistic assigning any unresolved launch a range of $[-6,6]$ broadens the interval by up to 12 times its fraction. Conditions for an actual photon experiment must include loss, recovery and timing-window calibration. No confidence statement below applies to a dataset conditioned on detecting a photon.

## Simulated decision

[Joint binned records](arrival-counts.csv) give counts in both branches and clipped first and second sums, including the two overflow bins. [Totals](arrival-test.csv) use seed 270300. Generate the time and output by proposing one of the two branches with probability half and drawing the intermediate time from the mixture of two unit Gaussians centered at $\pm a/2$. At that time accept the proposal with probability

$$
 \frac{|H+s e^{i\phi}V|^2}{2(|H|^2+|V|^2)} .
$$

The numerator is at most twice the sum of squared magnitudes. The joint proposal density is $(|H|^2+|V|^2)/2$, giving the desired density times $1/2$ after acceptance. Rejection sampling here generates launches. No physical trial is rejected. Finally add the second delay and Gaussian readout error. The simulation never substitutes the predicted mean for a time draw.

For $N=20000$ independent observations per sign, use the predeclared radius

$$
 r=12\sqrt{\log(400)/(2N)}+0.01=0.156865 .
$$

The two two-sided Hoeffding bounds hold together with probability at least 99% with the stipulated absolute bias limit. Reject equality if the two intervals are disjoint. This is one primary contrast.

| Sign | Plus | Minus | Observed mean | Simultaneous interval in RMS units |
|---|---:|---:|---:|---:|
| A | 18,792 | 1,208 | 0.87797 | 0.72111 to 1.03484 |
| B | 11,121 | 8,879 | 0.10737 | −0.04950 to 0.26423 |

The intervals separate. A sufficient prospective size is 13,202 per sign, obtained by requiring $4r<0.76306393$ so even the opposite adverse fluctuations within both intervals preserve separation. That number assumes the true unclipped separation and the same net bias limit. For a clipped target, the model predicts 0.88249682 and 0.11943301 after jitter. Without a calibrated tail limit the decision constrains only the clipped clock. In the model the clipped means follow by integrating the conditional mean of the saturated Gaussian signal at each true time. The differences from unclipped means are below $10^{-7}$ RMS units. The fact that no simulated trial clipped is itself insufficient for bounding unseen tail moments.

With perfectly matched inputs any identical-readout law on the listed summaries predicts equality. **Approximate matching changes the inference.** In a real comparison, if a predeclared model can change its mean by at most $B$ under the known differences of the inputs, require $|\hat m_+-\hat m_-|>2r+B$ without double-counting biases. One way to obtain $B$ is a separately established Lipschitz bound times a distance in a specified calibration norm. An unrestricted discontinuous response to arbitrarily small differences cannot be excluded at finite precision. A null that excludes the predicted 7.63 ps contrast would challenge the calibrated preparation, linear optics and readout together. It would not establish a shortest path.

## Separate numerical controls

[Input comparisons](arrival-input.csv) check instantaneous polarization matrices, fixed polarization spectra and the spectral matrix at the carrier. In the principal case each matched discrepancy is below $2\times10^{-16}$. The maximum difference in the off-diagonal spectrum is 0.15527 in the chosen dimensionless Fourier units. This is how the missing information can be found.

[Direct envelopes and FFT](arrival-cases.csv) use physical translations and frequency-domain multipliers independently. Time steps are in units of $\sigma$. On a half-window of 16 with 64 points per width, both mean calculations and energy balances agree with the formulas to better than $10^{-9}$. The held-out means are 0.54787 and 0.03667. The no-chirp control yields 0.53526 in both arms of the comparison. With no first delay both give 0.60653. With no second delay both means are zero. Swapping the slow and fast states in the first element flips the sign. None of the extra controls is used to claim statistical significance.

[Window and step refinements](arrival-refine.csv) keep the poor resolutions. A half-window of four misses power and causes FFT wraparound. At fixed large window the main shifts already align with the grid at two samples per width. The held-out shifts do not. Their positive-sign field error falls from 0.0837 at one sample per width to 0.0000447 at two and below $10^{-12}$ at four. These are discretization effects. They are distinct from uncertainty in randomized observations. [Output profiles](arrival-profiles.csv) are deterministic. [Reproduce](README.md#reproduction).
