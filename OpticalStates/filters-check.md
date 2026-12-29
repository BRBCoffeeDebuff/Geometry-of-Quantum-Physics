# 38D · Phase test, controls and numerical checks

[Explanation](filters.md) · [Proof](filters-proof.md) · [Predeclared test](filters-protocol.md) · [Replay](README.md#replay)

## Receiver comparison

Use one traveling channel with a common phase reference and unit action $\hbar$. The real action templates on the unit interval, zero elsewhere, are $u(t)=\sqrt2\sin(\pi t)$ and $v(t)=-\sqrt2\sin(2\pi t)$. Their signs give $r=(Ju,v)>0$. Prepare normalized coherent labels $q_\theta=u\cos\theta+Ju\sin\theta$, mean population one. The physical signed mean field is obtained by multiplying the label spectrum by $\sqrt{\hbar}(i\omega)^{1/2}$. The two labels $u,Ju$ have finite field energy, since $u$ has one square-integrable weak derivative and $J$ preserves spectral magnitudes. The rotated field has tails. Prepare separately with the entire schedule fixed in advance.

For the ideal two-shape receiver extract the canonical oscillator of the proof, then count with efficiency $1-s$, using the zero-count event. This can require active coupling. It is a mathematical model of a receiver with probabilities set by the wave history through the end of the gate. No finite hardware implementation is claimed. The whole-mode alternative may wait through the pulse tails and apply ordinary counting with efficiency $\lambda$ in mode $u$ and independent background blank factor $\alpha_{\max}$. Store the eventual binary responses on the same launch list. The whole-mode alternative does not obey the same deadline constraint.

The two-shape prediction uses $\cos^2\theta+r^2\sin^2\theta$. The complete-mode prediction uses 1. Substituting 1 for both implements the deliberately incorrect identification of a real template pair with a complete complex mode.

| Sensitivity | Vacuum blank | Direct | Held-out 45° | Turned by 90° | Whole-mode value at every angle |
|---|---:|---:|---:|---:|---:|
| 1 | .845980 | .311219 | .403869 | .524103 | .311219 |
| .5 | .922990 | .559822 | .637731 | .726482 | .559822 |
| 0 | 1 | 1 | 1 | 1 | 1 |

These [probabilities](filters-data.csv) are calculated. Loss in front of a detector with fixed $s$ scales the signal exponent, leaving its vacuum response unchanged for a vacuum loss port. The second row **reoptimizes** the detector at smaller sensitivity. It is not the response to inserting a filter in front of the first row.

## One test, conditional on calibration

The [primary design](filters-test.csv) uses the difference of the 90° and 0° blank fractions at sensitivity one. The alternatives give .212884 and zero. Allow .005 adverse bias in the contrast per model. With $n$ independent trials per angle the one-sided error at the midpoint is at most $\exp[-n(.106442-.005)^2]$ by Hoeffding. Allocate .005 to each direction. Use 515 trials per angle, 1,030 primary launches in total, excluding calibration. Above the full midpoint in the table rejects the matched phase-insensitive alternative, below rejects the specified optimum implementation. An interval spanning the midpoint is unresolved. This discrimination rule does not test goodness of fit to every detail. Both models can fail. The 45° and half-sensitivity results are checks only.

Calibrate mode transfer, added noise, oscillator commutator, efficiency, vacuum and direct response separately before randomizing phase. Keep references independent of the phase setting. Check timing, tails, drift and recovery time. Bound missing bits in both directions. Use every launch, including no response and multiple counts. Under coherent label errors of norm .001 per setting, trace distance bounds the contrast shift by .002. That leaves .003 for apparatus, reference and readout bias. As an illustration of the required precision, at unit sensitivity $\partial_r[\alpha_{\max}(e^{-r^2}-e^{-1})]=(e^{-r^2}-e^{-1})/2-2r\alpha_{\max}e^{-r^2}$, about $-.60$ here. An overlap error .002 alone uses about .0012 of the budget. No error allowance is certified by this simulation. Uncertain calibrations require their own confidence budget or an inconclusive result.

## Independent calculations

* [Time and frequency](filters-grid.csv). Compute the overlap by Gauss–Legendre quadrature on the square with integrand $[v(t)u(s)-u(t)v(s)]/[2\pi(t-s)]$, including its continuous diagonal. Independently integrate $\Re[i\overline{\widehat u}\widehat v]/\pi$ on positive angular frequencies using analytic transforms of the two sines. Increase panel order and the number of $2\pi$ panels separately. For 64 nodes the difference falls from .001235 at two panels to below $3\times10^{-13}$ at 512. The resolved overlap is .691959606072.
* [Occupation calculation](filters-number.csv). The number probability at $n$ for thermal mean $b$ and squared displacement $d$ is $e^{-d/(1+b)}b^n L_n(-d/[b(1+b)])/(1+b)^{n+1}$, obtained by expanding the Gaussian average of the Poisson law. Sum with the oscillator acceptance $s^n$. Keep omitted probability without normalizing. At the held-out angle and unit sensitivity, truncation after two gives .403247 despite missing 16.52% of occupation probability. Truncation through 64 agrees to absolute tolerance $10^{-9}$. Small errors in weighted sums alone can hide substantial tails.
* [Controls](filters-controls.csv). Integrate a unit-variance normal density times the acceptance function directly for the single real direction. Compare with the analytic diagonal. Check the flat template by direct time integration. The full pair and commuting pair give the two limits. [Window scan](filters-window.csv) integrates the shifted Gaussian log spectra, retaining the interference term and computing the missing norm directly. At rates 0, 2 and 4 the optimum vacuum nonblank probabilities are about .09179, .004183 and $2.04\times10^{-7}$ respectively, all at the same duration. The last value is a theoretical optimum with no bandwidth limit.

Reproduce using [filters.py](filters.py), [filters_plot.py](filters_plot.py) or the [disposable replay](verify.py). Deterministic calculations, no seed. Six tables and [one figure](filters.png). Both the geometric and oscillator descriptions need two real templates, the same wave coordinates, phase reference, sensitivity, absolute action normalization and choice of effect. Geometry reduces the ideal probability calculation to one overlap and two projections. The oscillator calculation explains the noise and gives a coupling target. Neither predicts a deviation from quantum mechanics.
