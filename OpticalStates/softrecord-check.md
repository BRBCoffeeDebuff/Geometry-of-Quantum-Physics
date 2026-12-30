# How to check the interval constants and a radiation experiment

[Explanation](softrecord.md) · [Registration](softrecord-protocol.md) · [Theorem](softrecord-proof.md)

## Certified bounds

All numbers below use unit interval length. The [rational calculation](softrecord-proof.csv) bounds the sharp ratio $\mathcal A/(T E_\Delta)$.

| Moments canceled | Lower | Upper | Leading symmetry |
|---|---:|---:|---|
| Area | .249237453 | .249237454 | Odd |
| Area and first moment | .144787585 | .144787587 | Even |
| Orders 0 through 2 | .104858315 | .104858318 | Odd |

Here is how to verify the rounding. The [interlacing proof](softrecord-proof.md) identifies parity $(-1)^m$ as the maximizing sector. In the orthonormal basis $\sqrt{2i+1}P_i(2x-1)$ using ordinary Legendre polynomials of orders $i=m,m+2,\ldots$, the matrix of $\pi A_m$ is
$$
 B_{ij}=\frac{2\sqrt{(2i+1)(2j+1)}}{(i+j)(i+j+2)(1-(i-j)^2)} .
$$
This follows from [Sadov's logarithmic integrals](softrecord-protocol.md) with change of variables. Opposite parities do not couple. Constants from the scale change vanish. We bound the **second eigenvalue within this parity** by deleting the first row and column and bounding the remaining absolute row sums. The numerator divided by $(i+j)(i+j+2)$ is at most $2/(i+j)$. Put $l=m+2$. At $i=l$ the diagonal is at most $1/l$ and the upper off-diagonal sum is at most $1/[2(l+1)]$ by $\sum_{r\ge1}(4r^2-1)^{-1}=1/2$. All subsequent rows are bounded by $1/(l+2)+1/(l+1)$ by the same estimate in both directions. Let $\beta$ be the larger bound. The min-max principle justifies deletion.

The solver proposes a vector in the first twenty coordinates and rounds it to $v_i=\sqrt{2i+1}\,r_i$ with rational $r_i$. It recomputes its norm, Rayleigh quotient $\mu$ and the normalized residual squared $s^2=\|(B-\mu)v\|^2/\|v\|^2$ using fractions. Through row 511 the radicals cancel exactly. For $i\ge512$ and $j\le41$ use $|B_{ij}|\le10/i^3$ by the preceding numerator bound and $|i-j|\ge i/2$. The tail contributes at most $2000\sum_{i\ge512} i^{-6}\le400/511^5$ by Cauchy–Schwarz. At $\mu>\beta$ the largest eigenvalue is between $\mu$ and $\mu+s^2/(\mu-\beta)$, since the spectral expectation of $(\lambda_{\max}-B)(B-\beta)$ is nonpositive. Divide by $\pi$ using alternating bounds on Machin's formula and round outwards. The proposed vector comes from floating point, but none of the eigenvalue estimates from that routine are trusted in this certificate.

## Independent checks

[Code](softrecord.py) · [Figure](softrecord_plot.py) · [Environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 4702 for initial eigensolver directions only.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/softrecord.py
python3 -B OpticalStates/softrecord_plot.py
~~~

* [Convergence](softrecord-data.csv) compares 4–128 Legendre terms to 64–2,048 independent equal cells. The latter integrates the kernel with the second primitive $x^2(3/4-\log|x|/2)$, projects using exact polynomial cell integrals and diagonalizes by matrix actions. Disagreement is below $2\,10^{-7}$ at the last step for all three cases. [Modes](softrecord-modes.csv) also check endpoint normalization and reproduce the first five half-plane eigenvalues in Grebenkov's Table 1 to its displayed precision using $\widehat\mu=1/(2\lambda)$.
* [Frequency checks](softrecord-fourier.csv) use the independent spherical Bessel transform of one Legendre pulse of each order, with $x=\omega T/2$ and integrand $(2m+1)j_m(x)^2/(\pi x)$. Vary the upper cutoff through 2,048. The [low-frequency control](softrecord-band.csv) tests a constant and two balanced pulses. The constant has logarithmic divergence. The [two-part check](softrecord-step.csv) verifies $\log 2/\pi$ for opposite unit half pulses and the factor four for the distance between a pulse and its negative. No numerical mesh is counted as a physical trial.

## A test with equal difference energy and duration

Prepare a balanced path system and vacuum in a lossless transmission line. A calibrated controlled classical current displaces the line by opposite real waveforms $\pm v/2$ on the two paths. Let $u=t/T$ in the interval. Set $v=\sqrt{E_\Delta/T}\,g(u)$ with $E_\Delta T/b=8$. Use $g_1=\sqrt3(2u-1)$ and $g_2=\sqrt5(6u^2-6u+1)$. Both have unit squared integral. Their exact action ratios are $3/(4\pi)$ and $5/(12\pi)$ by the diagonal matrix elements. The unmeasured line carries the record. At the independently calibrated bright phase recombine the two paths and read the dark result. Standard quantum optics gives $(1-V)/2$, or .3075804 and .2058495. A hypothesis using only energy and duration gives equal rates, even if its common rate is unknown. This is a test of waveform dependence, with no difference from the coherent-state prediction. A classical field supplies the waveform but needs a separate rule for the path readout.

Limit combined probability bias to .002 per pulse shape. Check unobserved matter, line temperature and propagation losses, relative phase, calibrated energy, pulse fidelity including switching tails, and unintended detector responses. Measure real emitted spectra and the source return independently. Abrupt ideal edges require approximation, with deviations covered by calibration. Treat every missing or ambiguous return conservatively in the bias budget or propagate its worst-case interval. A failed calibration makes this comparison inconclusive.

Use 2,097 independent starts per waveform. For the difference of the first and second dark rates use the [unrounded midpoint](softrecord-test.csv), about .0508655. Above it reject equality. Below it reject the specified coherent law, conditional on calibration. Hoeffding's bound is $\exp[-N(\Delta/2-.004)^2]\le .01$ per direction for the stated gap $\Delta$. This is one prespecified contrast. The separate exact binomial columns illustrate distinguishing two known single rates and are not an additional discovery test. No physical data were taken.
