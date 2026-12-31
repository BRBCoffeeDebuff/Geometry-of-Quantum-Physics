# 27E · Precision, controls and what would count as a failure

[Reader explanation](range.md) · [Proof](range-proof.md) · [Frozen test](range-protocol.md) · [Code](range_clock.py) · [Plot](range_plot.py) · [Reproduce](README.md#reproduction)

## Two calibrated devices

Use perpendicular linear polarizations, identical envelopes displaced in time and equal input amplitudes. Keep their relative phase stable at zero or $\pi$, interleaving the two preparations. With unit RMS width and separation 12, the first section delays horizontal by $m$. The second delays diagonal sum by $b$. Count both outputs. Center the reported times about $(12+m+b)/2$ plus any common transit time. At 10 ps per width the short choice uses 35 ps then 5 ps, and the long choice uses 120 ps then 10 ps.

* The short pair $(3.5,0.5)$ has predicted absolute mean difference $0.00005981$. The bound $0.000160$ covers even other arrangements spending four widths or less in the stated class.
* The long pair $(12,1)$ aligns the two wave packets. It gives a difference of one width, unchanged when both shapes are replaced by the same smooth positive-frequency control.
* A model keeping only the times, perpendicular polarizations and weights of the two separated contributions and ignoring their relative sign predicts zero contrast for the long device. This makes the long control an elementary coherence test. Standard waves and ideal one-excitation probabilities agree.

[Bounds and attained examples](range-bounds.csv) · [Every sampled guide](range-guides.csv). The first 42 settings at each separation consist of two deterministic choices and 40 random cascades, seed 270500, with one to five sections. Index 42 is the long control. The largest sampled contrast never exceeded its applicable bound. The scan does not establish optimality. At separation 4 the bound is 2.393 and the largest observed short contrast is 1.025. In that regime the nominal long choice with contrast one is already beaten. The large-separation argument does not claim that matching the flashes first always maximizes the signal.

## Independent checks

The time calculation sums coherently over all shifted copies of each input field before squaring at the end. The frequency calculation propagates a vector spectrum and integrates each section's polarization weight to find its added time. Neither uses the Gaussian inequality to generate output. The largest discrepancy among the Gaussian guide means was below $6\times10^{-15}$. A taper of the amplitude between detunings 4 and 5, applied in frequency space, preserves normalization and the positive-frequency bound within $10^{-9}$. At detuning 4 its correction is already near floating-point precision. The analytic tail estimate, rather than a subtraction of nearly identical numerical outputs, controls this step.

[Refinement](range-refine.csv) varies spectral window and step independently against a direct time grid of 64 points per width from −16 to 36. The held-out chirped state of 27C passes through three new sections. For its negative chirp, cutoff 1 gives an error of 0.567, cutoff 4 still gives 0.000420, and cutoff 12 with 64 points per detuning unit gives error below $10^{-8}$. At that cutoff one point per detuning unit gives error 0.00580. The chirped test has no Gaussian bound claim.

[Scalar resonance](range-scalar.csv) uses unpolarized mixtures of one Gaussian carried at each indicated detuning, with $\nu=0,\gamma=1$ for the filter. Each mixture has zero polarization at every frequency and zero input centroid. The ordinary pure-delay guide gives the same mean for all these inputs. Multiplying the spectral amplitudes by the complex scalar transfer and inverting by FFT gives means 1.685477 and 0.214302 for centers 0 and 3. Direct integration of the Lorentzian group delay against the power spectra agrees within $10^{-9}$. This defeats a generalization that overlooks scalar dispersion.

## Sampling and decision

Use 50,000 independent draws per preparation per device, seed 270501. The rejection sampler proposes a clock time from a mixture centered at $m$ and 12, proposes either diagonal sign fairly and accepts according to the intensity ratio as in [27C](arrival-test.md#simulated-decision). It shifts the sum channel by $b$. This is numerical sampling of the joint law, with no rejected laboratory events. The score saturates at $-12$ and $+12$. The [counts](range-counts.csv) include overflow bins and the sum of clipped scores in each bin. [Mean intervals](range-test.csv) use simultaneous Hoeffding coverage at least 99% across four means,

$$
 r=24\sqrt{\log(800)/(2N)}+0.01=0.206223 .
$$

Test for a difference in each pair only when its two intervals are disjoint. The allowance is per mean including any bias in translating the bounded measurement to a physical mean. For the ideal model the union of both joint intensities is bounded by twice the proposal law, a mixture of unit Gaussians with centered locations of magnitude at most 4.5. The expected absolute clipping loss is thus at most $4\varphi(7.5)$ with $\varphi$ the standard normal density. This follows by bounding the two tail overshoots by the first absolute tail integrals. A different detector or a different pulse shape needs its own bound.

| Configuration | Plus mean | Minus mean | Decision |
|---|---:|---:|---|
| Short | −0.00368 | −0.01879 | Unresolved |
| Long | 0.49892 | −0.50037 | Separated |

A sufficient sample size for the long comparison is 33,424 per mean using $4r<1$. At the stipulated bias even infinitely many trials cannot guarantee resolution of the small contrast with this test. The short failure is a sensitivity limit. It cannot establish that there is no coherence.

Calibrate time origin, phase retention, polarization axis and delay with independent bypass and single-polarization probes. Measure spectral dispersion, group-delay variation, arm loss and detector recovery. Cross-check phase with a long matched interferometer. A change of transmission with setting can imitate a clock shift. For single photons the ideal joint law includes exactly one detection in either output. In a real device include every launch with its time, missed or ambiguous record. Each unresolved fraction $f$ can widen the bounded mean range by $24f$ without another model. Check the assumed 0.01 systematic budget or widen intervals. There are no remote choices. These examples are conditional engineered optics, with no new empirical evidence for a physical time dimension.
