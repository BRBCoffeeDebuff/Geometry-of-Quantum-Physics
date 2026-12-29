# 39Q · How to test the quiet margins

[Reader](gatecost.md) · [Information](gatecost-proof.md) · [Thresholds](gatecost-count.md) · [Original comparison](gatecost-protocol.md) · [Placement addendum](gatecost-placement.md)

## A small instrument test

Prepare one of two coherent displacements in an otherwise vacuum traveling mode. At the measurement plane the signed field follows the [unit step reversal](pilot-proof.md) with multiplier $t=\pm1/2$ in a private random order. The two signs have identical energy and a mean of one quarter photon per trial. Use a separate trigger, signed reference and independently measured transfer function. A direct carrier-envelope approximation with white baseband noise changes the model. Calibrate the **physical** frequency weighting and the vacuum spectrum over the contributing band.

Read the sign of a single quadrature with the [64-segment weight](gatecost-filter.csv) and assign every outcome, including blanks and clipped records. Define a blank or exact zero to give a fair independent sign. In the ideal continuous Gaussian model the correct rate is
$$
\Phi(2|t|\sqrt{r_{\rm ramp}})=0.802063.
$$
Here $\Phi$ denotes the unit normal CDF. A complete matched quadrature of the entire coherent mode gives $\Phi(1)=0.841345$. Compare these as **specified quadratures**. Neither number is a general optimum for binary discrimination. The sharp ideal local matched quadrature gives 0.802149. Both the signal and the vacuum term matter.

To test the assumption that gating this recorded field leaves the full quadrature precision intact, use the [precomputed midpoint](gatecost-test.csv) 0.821704. With error at most 0.003 in the predicted rates from independent calibration, a one-sided Hoeffding error below 0.005 per sign requires 9,567 independent trials per sign. The chosen risk and systematic allowance are design choices before any laboratory data. Test both signs separately. If both are below the midpoint, reject the full-precision prediction for this gated quadrature. If both are above it, reject the stated local ramp model. Report mixed results as inconclusive and check asymmetry. The union bound across signs is 0.01. The other windows are diagnostics. A discrepancy outside both predicted ranges requires a separate goodness-of-fit check.

Check bright calibration traces at both signs, residual prehistory, impulse response outside the nominal interval, drift of the trigger, state preparation at the receiver, mode leakage and correlated technical noise. Verify the actual weighted vacuum variance on independent blank gates. Include rise times, temporal tails and added electronic variance in the systematic allowance. If they cannot be bounded to that level, the numerical threshold is not applicable. Randomization, independent recovery and a complete gate log are required. No trial has been run.

The classical noise comparator with the same Gaussian spectrum and response has exactly the same single-quadrature predictions. A noiseless classical trace would give the sign on every trial and a white-noise model puts no value on silent margins. Testing the gate dependence can reject either limiting simplification without demonstrating a departure from quantum mechanics.

## Numerical checks

From the repository root with the [replay environment](README.md#replay) use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/gatecost.py
python3 -B OpticalStates/gatecost_plot.py
~~~

* [Solver](gatecost.py), [certificate](gatecost_cert.py) and [plot](gatecost_plot.py) are deterministic. The checker can also be run alone against the saved filter. [Shared normal and overlap functions](pilot_cert.py) now permit other strengths. The seven older 39P tables and figure reproduced byte for byte after this change. Nine new tables and their figure also reproduced byte for byte in a disposable directory.
* [Resolution table](gatecost-grid.csv) compares an integral of the moving endpoint derivative, the angular sum with exact per-step integrals, and double quadrature of the difference from the free log kernel. The latter removes the diagonal logarithm analytically. It squares the distance coordinate at each outer edge and uses 16 to 256 Legendre points per half. At the finest settings both independent alternatives agree within $10^{-7}$ in every tested window, including the held-out unequal margins $(0.25,0.75)$ and their reversal. The [placement curves](gatecost-curve.csv) use the derivative formula. [Certified enclosures](gatecost-data.csv) use the separate bounded calculation.
* [Weight check](gatecost-shape.csv) reached maximum sampled error about $3.17\times10^{-8}$ with 16,000 even harmonics. With 4,000 the error near the reversal was about $5.06\times10^{-7}$ and with 8,000 about $1.27\times10^{-7}$, both above the intended $10^{-7}$. The information converges faster than the weight. The continuum proof uses the integral formula. Sign reversal changes only the sign of the weight, leaving the variance and sensitivity unchanged.
* [Linear interpolation controls](gatecost-ramp.csv) vary the number and placement of knots. An initial difference of corner values had the sign reversed and produced negative variances. Correcting it gives a positive kernel and agreement with the separate jump calculation to $10^{-10}$ in $\pi V$. The uniform 64-piece interpolation and the 32-piece version with clustered knots both miss the sufficient threshold. This does not prove them impossible. The 64-piece design clusters knots near both ends and the midpoint. The squared error table for the scalar decoder agrees with independent normal-CDF differences on shared nodes within $10^{-8}$. All universal performance decisions use the separate error allowances, never the number of grid points.

## What could disprove the interpretation?

The apparent benefit of a later field is a property of a later **joint** observable. A later choice cannot improve an already committed earlier reading. Interleaving late settings must leave the entire earlier outcome distribution and timing unchanged, with misses counted. A violation would first challenge isolation, time gating or calibration. The entire-mode benchmark is an ideal comparison and carries no assertion that a physical detector can sample an unbounded interval. A narrower question is whether a pointer with a finite preparation and interaction can read the required weighted field by a deadline.
