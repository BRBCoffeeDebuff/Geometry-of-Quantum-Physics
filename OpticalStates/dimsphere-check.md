# A finite test of the blank and checks of the threshold

[Reader's version](dimsphere.md) · [Plan before calculation](dimsphere-protocol.md) · [Proof](dimsphere-proof.md)

## A design with no directional scan to fit

Choose a fresh, independent, uniform complex unit vector $u$ in two modes, use $z=\sqrt t\,u$, and record joint quiet. A uniform power split and two independent uniform phases implement the distribution. The source must be independent of this choice. Average over all launches. With total-number probabilities $P_n$ at the detectors before displacement, the mean is
$$
 e^{-t}\sum_n P_n w_n,\qquad w_n=t^n/(n+1)! .
$$
This follows from the sphere integral in the [proof](dimsphere-proof.md). In conventional optics one gets the same result by averaging the coherent projector over all passive mode rotations. For $t<2$ the largest nonblank weight is $t/2$. If the blank fraction is $P_0$, the ideal mean is at most $e^{-t}[P_0+(1-P_0)t/2]$. This is a one-sided population bound, with no promise of a pure source.

**Two named alternatives.** Prepare either the blank or any source supported entirely outside the blank. Under independent pure loss with common transmission $\eta$, an $n\ge1$ component becomes blank with probability $(1-\eta)^n\le1-\eta$. At $t=1$ in the lossless case the alternatives differ by at least $1/(2e)$. With the [calibration allowances](dimsphere-protocol.md), the blank has rate at least $e^{-1.02}(.999)^2-.01>.34987$ and the alternative at most $e^{-.98}[1-.93(1-1.02/2)]+.01<.21429$. These bounds assume a common calibrated strength independent of direction or an independent drift in the stated range. Correlated errors belong in the separate bias allowance.

Use independent pulsed launches, blocked-input dark checks, independent transmission and reference calibrations, and verify the direction distribution, alignment, gate recovery, false herald rate and independence from the source. Keep every launch including misses and multiple detections. Source leakage into the blank and direction-dependent efficiency are important biases. If the envelope fails, so does the quoted test. Under it, in **501 independent launches** at least **142 joint silences** reject the orthogonal alternative, at most 141 reject blank in the two-model comparison. Each directional Hoeffding bound is at most .01 at the [unrounded midpoint](dimsphere-test.csv). A source between the two extremes can violate both descriptions. This does not test the general uniqueness theorem or establish ideal preparation of either extreme.

A classical coherent input $\alpha$ gives the direction average of $\exp(-\|\alpha-\sqrt t u\|^2)$ with ideal Poisson detection. Every finite such input has a positive blank population. A classical mixture of them can approach blank continuously. The assumed zero blank fraction is an independent source specification. No experimental data or new quantum predictions enter the comparison.

## Independent checks

Use [the replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Run the [simulation](dimsphere.py) and [plot](dimsphere_plot.py) from the root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/dimsphere.py
python3 -B OpticalStates/dimsphere_plot.py
~~~

* [Cases](dimsphere-cases.csv) cover 42 combinations of mode count, starting order and distance from the proposed threshold, including held-out 3 and 4 modes. Seed 4607 produces 511 normalized complex Gaussian directions per case plus one axial probe at a node when $s=2$. Generate the competitor by raising coefficients, evaluate both scans independently and check rank, trace and off-surface disagreement. Raw errors stay below $2.6\,10^{-16}$. The trace exceeds one for the false matches below threshold. At $t=1.99$ in two modes the attempted blank imitation needs trace 1.005025. Normalizing it gives a visible difference of .00068348. Increasing the probe amplitude by 10% breaks all the recorded normalized matches.
* [Numerical surface averages](dimsphere-grid.csv) use Gauss–Jacobi integration of the first path's power fraction with density $(d-1)(1-x)^{d-2}$ and a shifted phase grid. The unused coordinates enter these summed examples only through their total intensity. The largest errors against the factorial weights are .03458 at 1 by 3, .02468 at 3 by 3, .000143 at 3 by 13 and below $6\,10^{-17}$ at 7 by 13 and 11 by 24. Refinement distinguishes aliasing and radial bias. Grid points are calculations.
* [One path](dimsphere-control.csv) gives equal normalized pure scans on a circle at .5 within $2\,10^{-16}$, and differences above .11 away from it. [Figure data](dimsphere-data.csv) give the exact blank competitor at each strength from two upward. The three-excitation column also shows the cost of excessive dimming, with visibility relative to blank $t^3/24$. Exact separation is compatible with poor finite sensitivity.
