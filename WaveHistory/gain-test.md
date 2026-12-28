# 27R · Precision and sensor controls

[Question](gain.md) · [Proof](gain-proof.md) · [Frozen design](gain-protocol.md) · [Script](gain.py) · [Plot code](gain_plot.py)

## The observable

Use one real quadrature of a fixed optical mode with an independently phase-locked local oscillator. For each launch record the calibrated signed integrated difference current and all flags. The pulse displacement is defined in the input overlap units of the [proof](gain-proof.md). The ideal quantum description uses a coherent state, a matched mode, a strong reference and ideal homodyne readout. A classical displaced waveform plus centered normal noise of variance one has exactly the same law on this calibration family. The alternatives below change the meter. They are allowed under both descriptions for these probes.

For each reading $x$ evaluate $\cos(2\pi x/0.2)$, using zero for missing, clipped or failed launches. A box with marks every 0.2 sends nearly every reading to a cosine peak even after adding a uniform blur of half-width 0.008. An ordinary smooth bell curve spans many periods and nearly cancels. Keep the analog record and test the scoring electronics on known injected currents covering the full range. This is a high-resolution stress test. It does not distinguish quantum light from classical light.

## Quantitative controls

| Law at zero displacement | Exact variance or numerical integral | Expected score | Mean score in 20,000 synthetic trials |
|---|---:|---:|---:|
| Normal | 1 | less than $5\times10^{-215}$ | −0.00165 |
| Broader normal | 1.04 | less than $5\times10^{-215}$ | −0.00229 |
| Rounded | 1.006667 | 1 | 1 |
| Rounded then blurred | 1.006688 | 0.989506 | 0.989406 |

[Trial summaries](gain-trials.csv) include the first 10,000 of each series and held-out displacement 0.37. The two sample sizes are nested. No launch was lost in simulation. The four step sizes, broadening, displaced case and half-samples are checks, with no further confirmatory tests. [Deterministic cell calculations](gain-grid.csv) use normal density times the two linear rounding weights in each interval, followed by integration of the added uniform blur. At $h=0.2,y=0$ the probability difference on the union of the narrow bands in the computed window exceeds 0.9199. The fixed low frequency cosine changes from 0.606531 to 0.604505. The small harmonic predictions at $h=0.1,0.05$ underflow to zero in the CSV. The analytical values are given in the proof.

**Primary comparison only.** For independent zero-displacement readings, reject the smooth unit normal meter in favor of a positive harmonic anomaly if
$$
\bar S>e^{-2\pi^2/h^2}+0.01+\sqrt{2\log(100)/n},\qquad h=0.2 .
$$
For a fixed $n$ this is a one-sided Hoeffding test with size at most 1% since $-1\le S\le1$. With adverse score bias at most 0.01 per model, the residual gap to the specified jittered alternative is 0.9695056. At least $2(\sqrt{\log 100}+\sqrt{\log 20})^2/(0.9695056)^2$ readings suffice for 95% power, or **32** rounded up. The planned 20,000 have threshold 0.03146. Never stop by inspecting intermediate data. A low result constrains this specific periodic distortion at the calibrated origin and spacing. A positive result could come from the digitizer itself.

The 0.01 allowance is a design requirement, not measured performance. For example allocate 0.005 to mean absolute readout error at most $0.005h/(2\pi)=0.0001592$ by the cosine Lipschitz bound, 0.002 to lost or clipped fraction and 0.003 to the remaining source, gain, phase and offset effects on the mean score. Verify gain, grid origin and resolution independently with calibrated references and a bypass channel. Grid drift, clipping, correlated launches and unmodeled tails can invalidate the budget. For estimated nuisance ranges split the error probability with a separate confidence analysis or report no controlled rejection. Observing a near-ideal sample variance alone cannot certify the exact theorem.

## Checks independent of the simulations

* [Finite differences](gain-slope.csv) compare Gaussian overlap algebra with adaptive integrals on the line. For common variance $v$, $A=e^{-d^2/(8v)}$, the squared secant error to $q_y/2$ is $2(1-A)/d^2+v/4-A/2$. Maximum discrepancy over four checks was below $1.3\times10^{-12}$. At $d=1/128$ the broader law has squared error 0.0003874 versus ideal upper limit 0.00001526. It satisfies the angle inequality and fails the variance ceiling.
* [Finite span](gain-span.csv) uses quadrature of the odd overlap formula and separately least squares on both Gaussian columns with 160 and 320 Gauss–Legendre points on $[-12,12]$, then an independent grid in the band. The identity returns 0.03085960. Reflection at centers $\pm0.56$ gives 0.02639645 and at $\pm1.6$ gives 0.00444091. The two computations agree within $10^{-10}$, with no change to the tested pulses.
* Cell integration uses 2, 4, 8 and 16 Gauss–Legendre points per interval at separate cutoffs 6, 9 and 12. At displacement 0.37 and step 0.4 the cutoff 6 loses about $9.1\times10^{-9}$ of mass. At cutoff 12 the coarse moment changes by about $10^{-5}$ from two to four points and by less than $10^{-11}$ from four to eight. At 8 and 16 points the mean and harmonic pass $10^{-12}$ checks. None of the grid points are launches. The synthetic sampler draws individual normal values and randomizes their endpoints directly. The [figure](gain.png) integrates the endpoints with normal cumulative probabilities and first moments.

Run from the repository root with the [recorded versions](README.md#reproduction), seed 271800.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B WaveHistory/gain.py
python3 -B WaveHistory/gain_plot.py
~~~
