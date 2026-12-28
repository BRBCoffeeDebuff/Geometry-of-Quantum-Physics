# 27W · Building the two guides and trying to tell them apart

[Reader](comb.md) · [Theorem](comb-proof.md) · [Protocol](comb-protocol.md) · [Script](comb.py) · [Figure code](comb_plot.py)

## Device

Use a phase-locked laser with a known incident polarization and carrier. A separate direct arm adds 40 ps after subtraction of the common flight. The test arm contains either another direct guide or the four-pulse network. The slot is 10 ps. Keep both outputs and define positive frequency by the convention in the proof. Use tone offsets 0, 25, 50 and 75 GHz. Compensate the carrier and common flight independently. Hold the guide constant. [Mixer settings](comb-sections.csv) specify the launched vector and the projector onto the delayed polarization at every layer. Values in the table are rounded. A direct impulse check requires sufficient bandwidth and resolution to separate pulses 40 ps apart. Integrate over both polarizations and the full output interval, including the late pulse.

Use a phase-calibrated optical hybrid in each output to estimate both quadratures and local derivatives by small detunings on both sides of a tone. Demonstrate linearity with independent attenuation, frequency and phase standards. Finite differences are extra measurements. At a finite detuning they can already expose curvature. If estimating an ideal derivative, include truncation and noise. For example, for the relative field $G$ of degree at most $r$ use a symmetric difference with angular step $h$. The RMS normalized slope error from a per-side field error $\epsilon$ is at most $\epsilon/(Kh)$ by the triangle inequality. Taylor's formula adds at most $h^2 r^3\sqrt{D+1}/(6K)$ by bounding the third derivative from the taps and Parseval. Distinct uncertainty envelopes are needed for a clock error and for a frequency-independent gain error. The $10^{-3}$ specifications in the proof are simultaneous upper bounds on *actual* discrepancies, including estimation error. They are illustrative, not claimed instrumental precision.

The upper delay cap needs independent inspection or time-domain characterization of all links, stray reflections, common delays and dispersion. A finite extinction ratio, leakage to another mode, uncontrolled feedback or frequency-dependent loss can invalidate it. With loss the identity for $u$ acquires $\|H\|^2-1$. With general off-grid delays there is no polynomial zero count of the stated degree. With a fixed calibrated projection over an incomplete aperture, the missing field can carry energy. One could complete a known passive finite network with loss ports, but assuming their slopes vanish requires evidence. Reversing propagation through a known unitary device undoes the full field evolution. Reversing the same incomplete scan gives the same input data for both candidates.

## Prospective primary comparison

Test a direct arm against each guide at offset 12.5 GHz. In this measurement use long flat coherent pulses, and detect during a settled time interval much longer than the 120 ps transit spread. Fix the mean total input over this gate to two photon equivalents, one per arm. Record all triggers. Calibrate efficiency on each detector with a known flux, dark probability in shuttered gates and visibility using two identical direct paths. Use zero relative reference phase for a pair of direct arms. The dominant risk is differential phase drift, including a carrier shift over the relative path. Monitor it with an independent reference. Freeze the choice of the tone and sign.

Let $x,y$ here denote the complex test fields in units of the direct arm, with its phase taken out. Recombine exit 1 on a balanced coupler and monitor exit 2 separately. The three Poisson means before detection are

$$
\mu_\pm=(1+|x|^2)/2\ \pm 0.95\operatorname{Re} x,\qquad \mu_s=|y|^2.
$$

Model visibility by a fixed mode overlap. Each binary detector clicks with probability $p_i=1-(1-0.001)\exp(-0.8\mu_i)$. Independent coherent modes and independent dark counts give the product law for all eight flags. This includes arbitrary photon number in a coherent pulse. Gate widely enough apart for full recovery and verify afterpulsing independently. A coincidence means two or more detectors in the same gate. Keep every gate, so the side flag is never a selection criterion. Denote the plus indicator minus the minus indicator by $S\in[-1,1]$.

| At 12.5 GHz, summing over the side flag | Neither main detector | Plus only | Minus only | Both main detectors | Mean score |
|---|---:|---:|---:|---:|---:|
| Direct | 0.20149 | 0.75834 | 0.00843 | 0.03174 | +0.74990 |
| Four pulses | 0.20149 | 0.00843 | 0.75834 | 0.03174 | −0.74990 |

[All probabilities](comb-counts.csv). Under equality at the extra tone, allow 0.01 absolute systematic shift in each group's expected score. With $n$ independent gates per group, reject equality if the difference of sample means (direct minus four pulses) exceeds

$$
0.02 + 2\sqrt{\log(100)/n}.
$$

Hoeffding for independent bounded observations gives one-sided size at most 0.01 conditional on the calibration bounds. The expected ideal difference is 1.499805. Allowing both nuisance shifts in both the null and the power calculation, $n=29$ per group suffices for at least 95% power since $n\ge4(\sqrt{\log100}+\sqrt{\log20})^2/(1.499805-0.04)^2$. The threshold is about 0.817. Independent calibration and verification of the initial scan are extra work. Treat uncertain calibration bounds separately in any joint confidence claim. This is one primary comparison. On-grid and quarter-step tests are diagnostics. A null challenges the specified contrast only at verified sensitivity. An outcome below $1.499805-0.02-2\sqrt{\log(100)/n}$ separately flags incompatibility with the calibrated prediction at one-sided 1% as a diagnostic. A result favoring the contrast distinguishes these devices. Ordinary waves with Poisson detection and quantum coherent states give the same law. Neither photon anticorrelation nor action quantization is being tested.

## Reproduction and failures

Run from the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic, no seeds or sampling uncertainty. Small residuals are floating-point discrepancies. All analytic count tables and finite grids are calculations.

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B WaveHistory/comb.py
python3 -B WaveHistory/comb_plot.py
~~~

* [Taps](comb-taps.csv) and [layers](comb-sections.csv) compare a direct Fourier sum to iterative propagation of both fields and derivatives, plus a pulse advanced by the physical sections. Integer lag and derivative checks are exact for the example. Largest pulse vector error $4.97\times10^{-16}$. The test verifies the factored device. It does not independently determine which device nature would build.
* [Scan](comb-scan.csv) includes the deliberately broken final-path deletion. Renormalization preserves total pulse energy but the carrier power becomes $13/7$ and the field error is 0.430. The positive-lag check fails. Conservation at the pulse level alone is insufficient.
* [General family](comb-family.csv) uses exact rational moment elimination and an independent root factorization of the positive complement. All 48 settings including reversed cases pass. Largest normalized angular moment discrepancy $5.11\times10^{-12}$, lag error $3.34\times10^{-16}$ or less against tolerance $10^{-8}$. The explicit four-pulse device uses a different spectral factor choice from the general family.
* [Stability](comb-stress.csv) covers 84 shorter cases with rotated complex layers, a faint orthogonal precursor and exact values with perturbed slopes. The exact mean identity differs by at most $8.89\times10^{-16}$, within $10^{-10}$. No time discretization is being refined. These are exact discrete-delay models, whose limitations are above.

**Accounting.** The pure response uses one integer delay and a calibrated exit. A general two-output guide with at most $D$ sections can be described by up to $2D$ real projector angles and a complex unit launch vector with three real degrees of freedom, including phase relative to the reference. The nominal scan reports $2mKL$ real numbers before constraints, here 32, plus external timing and gain calibration. Both descriptions need the same clock and field reference. Geometric reconstruction gives a useful test of identifiability. Standard field propagation is as short and gives all the same observed quantities.
