# 40V · A finite band and a proposed two-counter comparison

[Reader](visible.md) · [Proof](visible-proof.md) · [Design and sources](visible-protocol.md)

## A proposed observation

Prepare exactly one current excitation with total angular frequency between $0.999\Omega$ and $1.001\Omega$, vacuum elsewhere. For the reference calculation use uniform spectral probability. Read the output in the same current representation. Filter the band $[0.02\Omega,1.01\Omega]$, split equally with an unused vacuum port and place independent on/off detectors on the two arms. At $\Omega/(2\pi)=10$ GHz the nominal acceptance runs from 0.2 to 10.1 GHz. This is an illustrative span. No such device was built. The order of the filter and splitter is immaterial for identical linear filters on both arms.

Record both blank, only left, only right, both, and any invalid frames. Keep timestamps and one common independently triggered window per launch. Score one for a valid both-click record and zero otherwise. Do not pair events across windows or select on a herald recorded after conversion. Independently measure dark coincidences, afterpulses, dead time and recovery with empty and displaced windows. Use photon-number controls to bound multiple input events, quantum efficiency across the entire accepted band, leakage, double counting and cross-talk. For example dark probabilities $d_L,d_R$ multiply each arm's no-click probability by $1-d_i$ for independent dark events, and both-blank by their product. A contaminated fraction $c$ can shift a probability by as much as $c$. A balanced splitter feeding two independent receivers need not resolve multiple arrivals within either arm. It must recover fully before the next trial.

The [per-number ideal probabilities](visible-clicks.csv) give a calibrated example. At efficiency 0.80 one excitation gives 20% blank, 80% single and no double. Two give 4% blank, 64% single and 32% double. For the proposed operation the proof bounds the double rate without a claim that every conversion produces exactly two excitations. The null is ideal number preservation of one calibrated excitation. The alternative is the particular [octave construction](octaves.md). Both calculations use ordinary quantum statistics. Classical pulses feeding conditionally independent Poisson counters can have $P_{\rm both}=(1-e^{-\lambda_L})(1-e^{-\lambda_R})$ at fixed intensities. A positive coincidence rate alone says little about the underlying ontology.

**One decision.** Reject the number-preserving comparator for at least **24 coincidences out of 222 independent launches**. For a mean bias budget 0.005 on either model the midpoint is 0.1068445 and Hoeffding gives either one-sided error at most $\exp[-2(222)(0.1068445-0.005)^2]<0.01$. This uses the [conservative lower rate](visible-test.csv) of 0.213689 and includes no fitted parameters or secondary comparisons. A lower result can exclude the specified conversion model only with its preparation and acceptance guarantees. Calibration risk is separate. In particular the calculation assumes collection of the accepted modes over the full pulse. No finite time gate or sharp physical filter is justified by the spectral bound. If clipping or any instrumental error cannot be bounded within budget, the numerical test does not apply.

## Reproducibility and failed variants

From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/visible.py
python3 -B OpticalStates/visible_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic. Eight tables and the figure reproduced byte for byte in a disposable directory.

* [Independent finite calculation](visible_modes.py) fills half-integral fermion levels below zero. At total $N$ it constructs every bosonic state indexed by an integer partition by repeated normalized fermion moves. At total 14, [all 135 occupations](visible-events.csv) are retained. Level indices outside the $2N$ window cannot be needed because a particle or hole beyond that window would cost more than the total. The overlap with the one particle-hole wave gives each probability independently of the chord answer. It recovers every mode mean to $10^{-10}$ in the [small comparisons](visible-finite.csv). The diagnostic threshold there is 20%, large enough to remove modes on these small grids. It is independent of the primary threshold.
* The [lattice calculation](visible-grid.csv) convolves the complex phase with its reflected conjugate using zero padding. The [energy curve](visible-spectrum.csv) omits the one-excitation endpoint. Integrating the low end against frequency is also checked by direct two-variable Gauss quadrature on pairs of shares. The last lattice uses 131,072 cells, with absolute low-energy discrepancies below $10^{-5}$. The [bound](visible-bound.csv) uses no lattice. The [cutoff scan](visible-curve.csv) compares a numerical band-center estimate with a conservative bound using the same worst one-excitation loss across the examples. Negative roundoff at zero is at the $10^{-17}$ level.
* Using a sum in place of a difference for the hole gives a total near three for a pure delay instead of one. The step phase has low-end energy $2t^2$ for $t\le1/2$. With twenty phase windings the five-point grid aliases to a constant. Reducing the phase ladder to seven terms shifts the modeled invisible fraction at $E=1$ from about 0.00486 to about 0.30. That change is physical for a different truncated model and defeats a careless numerical truncation. None of the grid sizes is a number of experimental trials.
