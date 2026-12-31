# Two checks on the same thermal pulse

[Reader](warmstrip.md) · [Registration](warmstrip-protocol.md) · [Proof](warmstrip-proof.md)

## Instrument and predictions

Use the controlled transmission-line source of [47B](softrecord-check.md) with the unit linear difference shape $\sqrt3(2u-1)$ for $0<u<1$, $E_\Delta T/b=8$ and $k_{\rm B}\Theta T/b=5$. Initialize the whole usable frequency range independently at the known temperature on each start. Verify the thermal spectrum, phase, gain, emitted waves, timing, switch isolation and absence of extra path markers in the stated model. Preserve a record of every trial. This is an ideal Gaussian field calculation. Incomplete bandwidth, gain drift, loss, temporal leakage, reset correlations and ambiguous outcomes must be bounded separately before using the nominal bias. In particular a tiny unbalanced tail can matter more for visibility than for the field readout.

Two different sets of launches avoid attempting simultaneous path and interference measurements.

* Recombine balanced paths with the relative phase independently aligned and count the dark output. Predicted rate .49191. Substituting the independently predicted **accessible** root fidelity for visibility gives .14264. With 45 starts reject the substitution at 14 or more dark outcomes. Below 14 reject the calibrated thermal prediction.
* Send randomly labeled known alternatives with equal probabilities, hiding the label from the field receiver. Project the outgoing field onto the displacement-aligned quadratures and combine them with calibrated inverse-noise weights as in [Eq. (2)](warmstrip-proof.md). Threshold the centered score. Success prediction .79378. If the two unit-variance normal score laws had overlap equal to the observed fringe visibility, success would be .99796 since the classical square-root overlap is $\exp(-s^2/2)$ for means $\pm s$. With 42 starts reject this identification below 40 successes. At or above 40 reject the calibrated thermal prediction.

The [exact binomial checks](warmstrip-test.csv) allow .002 absolute bias per model and keep each error below .005, for family risk at most .01 per direction. Treat missing data as intervals between the possible scores. Use the prespecified predictions and independently calibrated inputs. Fitting one contrast to a noisy measurement from the other group requires additional uncertainty propagation. The substitutions test the equality of the two costs for this matched Gaussian model. They do not represent all pure-state accounts with unseen degrees of freedom. The optimal quantum success upper bound of .84971 uses the trusted state model, not the observed failure of a particular receiver. No physical data were collected.

## Independent checks

[Solver](warmstrip.py) · [Figure](warmstrip_plot.py) · [Replay](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No simulation seeds.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/warmstrip.py
python3 -B OpticalStates/warmstrip_plot.py
~~~

* [Variational comparison](warmstrip-data.csv) uses exact vacuum matrix elements and integrates the thermal corrections with spherical Bessel transforms. In half-frequency coordinates $z=x/2$, use $y=az$. The two corrections to 1 are $2/(\exp(4y)-1)$ and $-2/(\exp(4y)+1)$. Use the leading parity proved in the note. Going from 20 to 36 terms changes each maximum by less than $10^{-9}$ and mode alignment by less than $2\,10^{-8}$. At $a=.025$, $m=1$, using the best field record pulse for fringe loss instead gives 3.2203 against 4.0611. At $a=2$ the two shapes are very close. Numerical closeness does not settle exact equality.
* [Quadrature](warmstrip-checks.csv) compares frequency matrices with independent integration of the full logarithmic kernels against the trial polynomial autocorrelation. With 144 nodes at the held-out depth .025 the leading trial error exceeds $10^{-6}$ and the operator difference exceeds .0002. This failed resolution is retained. At 576 nodes and cutoff 16 trial errors are below $10^{-6}$. Compare separately with cutoff 12. [Temperature scan](warmstrip-scan.csv) uses 864 nodes for the linear waveform.
* [Finite oscillator](warmstrip-oscillator.csv) builds the displacement by a matrix exponential on 12 through 192 number levels, evaluates the thermal trace and the singular values of the thermally weighted displacement. At scaled frequency .1 the small basis misses about 9% thermal probability and gives visibility error above .022. Truncation to 192 levels passes $10^{-6}$ across all three settings. These are separate checks on supplied thermal formulas. The radiation pulse is a continuum problem.
