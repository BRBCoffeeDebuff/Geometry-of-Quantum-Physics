# Checking an optical export with and without a reference

[Reader](solelight.md) · [Proof](solelight-proof.md) · [Literature and protocol](solelight-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B solelight.py
OPENBLAS_NUM_THREADS=1 python3 -B solelight_plot.py
~~~

[Frontier](solelight-data.csv) · [Random encoders](solelight-random.csv) · [Controls](solelight-examples.csv) · [Coherent source](solelight-coherence.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54007.

Directly propagate half a maximally entangled state, trace out the battery and evaluate a trace-preserving recovery by its Kraus matrices. For 252 random encoders with varied sector dimensions including one optical mode and held-out $d=3,4$, reconstructed overlaps agree with the singular-value formula within $1.4\,10^{-15}$. Random comparison decoders never beat it. Independent optimization over real decoder angles for the explicit qubit family agrees to $4.5\,10^{-16}$. This optimization is a check of the construction only. The inequality covers arbitrary decoders. Sector energies balance by construction. A uniform source on 32 adjacent energy levels gives $F=0.984375$ at half vacuum after breaking the sharp-energy premise.

The classical sign example transfers a label perfectly with mean number one half but Bell overlap one half. Keeping only visible labels gives perfect classification on half the launches and discards the other half. Sending vacuum or two photons with equal prior has mean one and $F=1/2$. One photon in a pair of modes has the same mean and $F=1$. In a balanced analyzer, amplitudes $\alpha,\beta$ in the latter code give probability $|\alpha+\beta|^2/2$ at the sum output. The conventional derivation already uses quantum amplitudes and a specified measurement. Coherent classical interference matches the normalized intensities without fixed counts.

## A proposed single comparison

Prepare a degenerate qubit entangled with a local reference, a number-resolved store and two equal-frequency empty modes. Use independent random batches of 8,192 preparations each. In one measure vacancy at the output before decoding. In the other test the Bell projection after a fixed unconditional recovery including its response on vacuum. Count every validated input herald. Record no detection, coincidences, saturation and recovery failures. Do not identify absence of a click with vacuum without calibration. Use a calibrated number-resolving or nondestructive readout and a validated Bell test instrument. Store coherence, unresolved modes, failed blanking, multi-excitation preparation and a decoder that consults the battery can invalidate the comparison.

For an illustration, bound systematic errors in each binary mean independently by 0.01, including herald and instrument errors. Form lower limits $p_L,F_L$ by subtracting $0.01+\sqrt{\ln(200)/(2\cdot8192)}<0.027984$ and clipping at zero. By a union bound on one-sided Hoeffding tails, coverage is at least 99%. Reject the calibrated sharp-energy description if $p_L>1/2$ or if $F_L>(1+\sqrt{1-2p_L})/2$ within the allowed range. For the 32-level coherent control, the lower limits on the coverage event are at least 0.4440 and 0.9284. The ceiling there is at most 0.6674. This easily resolves the deliberate premise change. In a real experiment use the actual calibration bounds, spending separate confidence for their estimation. A positive result would first challenge the assumed energy preparation or the channel boundary. No distinct prediction for fundamental physics follows.
