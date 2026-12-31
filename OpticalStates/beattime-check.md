# Reading the beat and three other components

[Reader](beattime.md) · [Proof](beattime-proof.md) · [Literature and protocol](beattime-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B beattime.py
OPENBLAS_NUM_THREADS=1 python3 -B beattime_plot.py
~~~

[Simulation](beattime.py) · [Plot](beattime_plot.py) · [177 rows](beattime-data.csv)

## Checks and failures

* For each adjacent pair from 1 and 2 to 100 and 101, the code averages squared **real** projections on two grids of input angles, each 9 or 23 per axis. A two-dimensional Fourier transform recovers the four complex moments. They agree with summing the timing phasors to $10^{-8}$ absolute tolerance. The certificate is also sampled on a broad grid and near the origin. Positivity on the continuum uses the proof.
* A separate linear program searches over all timing weights on successively finer half-circle grids, without using the formula for the four taps. Reflection and an origin shift permit maximizing the real part with even weights. For five line pairs, grids covering the optimizer reproduce the bound to $10^{-6}$. On intentionally displaced grids the octave deficits at 36, 144 and 576 nodes are about $5.50\times10^{-4}$, $3.43\times10^{-5}$ and $2.15\times10^{-6}$. This is discretization error. The six leakage runs are feasible grid values and rigorous analytic ceilings evaluated at their residuals, without a claim of sharpness away from zero.
* The table lists duration in beat cycles, beat retention, magnitudes at the three unwanted frequencies in order, the certificate ceiling, grid size and upper minus achieved for grid runs. A causal shift leaves all magnitudes unchanged. Uniform integration via 96-point Gaussian quadrature matches the analytic sinc response. One whole period loses the beat. The half-period box in the octave test passes 63.66% of the beat but also 21.22% at the middle unwanted frequency. A discrete signed filter recovers 100% at exact nulls. Twenty-five additional randomized positive filters use seed 55602 as stress tests. No Monte Carlo inference.
* With every octave residual at most 0.01, the certificate gives $|m_1|\le0.588382$. The grid reaches 0.588288. This 1% refers to amplitude relative to the instantaneous harmonic of the same type.

## Test on an engineered reader

Use a common clock to synthesize two phase-programmable voltages at 1 and 2 MHz. Calibrate equal amplitudes and the immediate response with a separately triggered scope. Normalize the maximum instantaneous squared sum to one. Average raw readings with one set of nonnegative weights independent of the phases. For the fastest ideal solution sample at 0, 166.67, 333.33 and 500 ns, using the exact fractions of one microsecond. Retain every reading. Check aperture, relative delays, phase noise, subtraction and amplifier nonlinearity with held single-tone and two-tone calibration signals. The clock must be stable across scans. A zero-power run checks offset.

Use a randomized $9\times9$ grid of the two phases. The complex Fourier components with indices $(-1,1),(2,0),(1,1),(0,2)$ are multiplied by $8,16,8,16$ to estimate the four moments in order. The low-degree response precludes aliasing in the model. A denser scan and independent electronics tests check that premise. If the simultaneous absolute raw error including calibration is bounded by $\eta$, the moment errors are at most those four multiples of $\eta$. With $\eta=0.0005$ these are 0.004 and at most 0.008 for the unwanted terms. This is a **required precision**, not a claim about a real instrument.

Preselect only the octave comparison. Reject a common positive averaging law if the lower bound on beat retention exceeds $A+\sum |h_j|U_j$, using simultaneous upper errors $U_j$ for each residual magnitude. For example a measured beat of 0.65 with all measured residuals at most 0.002 would fail at the stated precision. If errors are probabilistic, require simultaneous 99% coverage over the entire scan and calibration. Other line pairs are exploratory.

This tests the timing mechanism. A reader summing both quadratures, signed filters, phase-dependent sensitivity or a different physical coupling can all evade the conclusion. No prediction of a violation of standard quantum mechanics follows.

## Additional literature check after finding the certificate

[Krenedits and Révész, Problem 1.1 and Theorem 1.2](https://arxiv.org/pdf/1304.0071#page=2) ([Journal of Approximation Theory](https://doi.org/10.1016/j.jat.2015.02.001)) supply the positive-definite sequence interpretation on the integers via Herglotz. [Kolountzakis and Révész, Theorem 3(iii) and Lemma 1](https://arxiv.org/pdf/math/0302193#page=10) give the exact **octave** ceiling using their cutoff 4 and the complementary-frequency duality. They cite Révész's earlier Fejér-type extremal problem. Credit this case to prior work. The shifted block of three missing coefficients above a preserved low band differs from the initial block in that theorem. I found no verification of priority for this specialization.

~~~text
32 "extremal" "first coefficient" positive trigonometric polynomials prescribed spectrum "Fejér" three consecutive frequencies Caratheodory dual
33 "positive definite" "Caratheodory-Fejer" punctured sets consecutive missing frequencies first Fourier coefficient vanishing three moments extremizer cos
34 "three consecutive" "trigonometric moments" "first moment" measure on circle extremal zeros cosine positive measure
35 "cos" "consecutive frequencies" extremal problem trigonometric polynomial positive gap Gilbert Smyth first coefficient harmonic Revesz harmonic analysis
36 site:arxiv.org positive definite functions pointwise extremal set frequencies gaps special sets Fejer finite arithmetic progressions Krenedits Revesz
37 "Kolountzakis" "Révész" pointwise estimates "first" positive definite H missing one value punctured set n Fourier maximum problems special sets complement Z
38 "Carathéodory–Fejér" Krenedits Revesz DOI Journal Approximation Theory
39 "trigonometric" "extremal" Révész "three" frequencies M(H) nonnegative cosine problem coefficients trigonometric missing harmonics
40 "nonnegative" "first coefficient" trigonometric polynomials prescribed spectrum Révész three consecutive harmonics first cosine coefficient extremal problem
41 "Carathéodory-Fejér" "three" lacunary extremal trigonometric polynomials first coefficient M(H) Révész Kolountzakis gap coefficients
42 "extremal" "positive trigonometric" lacunary first coefficient Gorbachev Manoshina missing harmonics coefficient Fejer Revesz 2026
~~~
