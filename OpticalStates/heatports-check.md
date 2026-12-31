# 42Q · Which extra mode would an instrument see?

[Finding](heatports.md) · [Proof](heatports-proof.md) · [Protocol](heatports-protocol.md) · [Code](heatports.py) · [Plot](heatports_plot.py)

## Energy comparison

Couple the input to a matched hot load and compare the downstream absorbed power with a matched reference run. The [known ideal flux](heatports-proof.md#3-fully-open-channels) gives 3.54912 fW per channel at 100 versus 50 mK. Two fully matched channels predict 7.09823 fW. A fully open first port plus a dark one predicts 3.54912 fW. Rejecting the fully matched second port would say nothing about a dark one. This comparison assumes independently verified access to any proposed additional input.

[Mode sum and integral](heatports-data.csv) use exact SI values of $h,k_B$. A 5 GHz upper cutoff passes just 74.94% of this net power. A held-out 30 GHz cutoff passes 99.9993%. The 100,000-mode sum differs from its finite-band reference by .00292% at 30 GHz, below .006% across the scan. The coarse grid at 30 GHz misses by 2.92%. This is a discretization effect at fixed bandwidth. None of the grid values are experimental trials.

As a precision benchmark, an independently calibrated total power uncertainty below 1.774 fW, including all backgrounds and temperature error, would separate the two ideal predictions at the midpoint. For example, worst-case temperature errors .5 mK on each load cost at most $2(3.54912)(.00015+.0000005)/.0075=0.143$ fW rounded upward for two channels. A one-sided 99% instrument error budget including this term below 1.774 fW under each hypothesis would suffice for a separate directional comparison. Independently calibrate the frequency-dependent transmission, subtract phonon and electrical leaks by varying the match and test equilibration times by reversing the temperature order. The published [single-mode comparisons](heatports-protocol.md) establish the ordinary benchmark. A putative undetectable mode cannot be independently calibrated this way. No claim is made from a fit to those data.

## Single primary test at equal mean

Use a fresh thermal packet with mean two photons at 5 GHz, prepared by an equilibrated narrowband source at about .592 K or calibrated noise synthesis. This is a separate experiment from the broadband heat comparison. Compare one such packet against two independently prepared copies transmitted with power fraction one half each. Use vacuum at unused inputs. Collect both orthogonal outputs with equal efficiency .80, including path loss after the specified transmission, one threshold result per synchronized packet, full recovery between gates and probability .001 of any dark event per total gate. Use a mode filter selecting just one temporal mode per input and a window containing the entire packet. Extra spectral, polarization or arrival modes can imitate independent channels.

* **Record.** Keep all triggers. Classify a gate as quiet if neither counter fires and occupied otherwise, including coincidences. Multiple occupancy is included by the full thermal law. The total mean at collection is two photons in either setup. In a lossless split the numbers add to the incoming number on every simulated trial.
* **Decision.** For [2,121 triggers](heatports-test.csv) choose the independent alternative below a quiet fraction .3462820513 and the single-source alternative otherwise. The two expected fractions are .308333 and .384231. If the total systematic shift is at most .005 each, rounding the midpoint negligibly, Hoeffding gives $\exp[-2n(.0329487)^2]<.01$ error per direction under independence. The alternative with one uncollected half predicts .555. The other [coherence settings](heatports-contacts.csv) are diagnostics. The primary decision assumes the two specified alternatives. A null result bounds this contact model and packet preparation.
* **Calibration.** Measure single-arm response and transmission with known signals, dark rate on blocked gates and recovery with separated double pulses. Bound common fluctuations from paired amplitude records with matched timings. Verify the packet profile and residual occupation outside the selected mode. A conservative per-arm error in detected thermal mean of .001 costs at most .002 in joint silence by differentiating the product. Allocate .001 to dark probability and .002 to all other effects including missed triggers. If using an independent Bernoulli calibration to .001 at two-sided failure .001, Hoeffding gives 3,800,452 controls per probability before allowing for multiple calibrations. A failure to bound these uncertainties invalidates the quoted sensitivity. The .01 is conditional on successful calibration.
* **Independent tests.** [Seed 4212](heatports-sampling.csv) generates geometric photon occupations with binomial transmission and efficiency, then separately complex Gaussian amplitudes with direct Poisson detection. At 2,121 and 300,000 launches per setting all 16 estimates lie within 2.24 estimated standard errors of the analytic predictions. The single-source split and the uncollected half are controls. These are simulations.

## Replay

In the [specified environment](README.md#replay), from a disposable repository root run

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/heatports.py
python3 -B OpticalStates/heatports_plot.py
~~~

Four tables and one figure reproduced byte for byte.
