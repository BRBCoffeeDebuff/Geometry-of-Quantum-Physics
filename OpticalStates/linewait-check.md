# 41J · Checking a large filter against every short one

[Reader](linewait.md) · [Proof](linewait-proof.md) · [Comparison set before computing](linewait-protocol.md)

## What is measured?

Start with the two opposite Lorentzian transfers of width $\tau$, on a filled cold edge with linear dispersion. Apply the stationary network. A successful trial is a projection on the **entire** state of [41J](linewait-proof.md) with arrival fixed by the network center and the two input phases. In fermionic coordinates it is a specified normalized extra orbital and a specified missing orbital in one output stream with every other occupation unchanged. An ideal test is to undo that known one-body replacement and check for the filled reference, or to resolve the two occupations and check all remaining modes. Both descriptions assume a global reference check. Resolve stream charges separately as a control. A matched intensity, an isolated click, or a single accepted mode with unobserved background is insufficient.

The mathematical projection includes a continuum and infinitely long temporal tails. A real design must bound missed occupation outside its spectral and temporal window, background, thermal errors, loss, detector recovery and timing offsets using independent standards. For example, each input orbital has frequency-tail weight $e^{-2\tau K}$ above angular frequency $K$ and time-tail weight $1-(2/\pi)\arctan(T/\tau)$ beyond $|t|=T$ before passage through the network. A bound on one orbital cannot certify every spectator. There is no demonstrated instrument for the required ideal reference measurement here.

## Proposed comparison

[41J §1](linewait-proof.md) gives a selected upper limit .77858609 for any delay span of at most $4\tau$. The $n=1024$ filter has span $127.875\tau$ and constructive **lower** limit .85397601. Its calculated probability is .85597474. No estimate of the true optimum between the two bounds is assumed. Use the independently calibrated ratio $D/\tau$ and measure the network phase response including its absolute timing. Allow a .02 probability error per alternative including all preparation and reference errors. Keep invalid and missed trials as failures.

[One midpoint test](linewait-test.csv) uses **7,354 independent trials** of the unknown preparation with 6,003 or more successes rejecting the short-span model. Fewer reject the stated long design under the same calibrations. The one-sided Hoeffding bounds are below .01 before adding calibration failure risk. The tolerance on the global projector may be harder to establish than the statistical cut. This is an engineering comparison within conventional quantum mechanics. Classical interferometry verifies amplitudes and transfer phases but has no filled reference measurement without an additional response model.

## Two calculations

The [program](linewait.py) uses $\tau=1$. With $k=-m,\ldots,m$ and $c_k$ the autocorrelation of the triangular coefficients, the real step approximation has Fourier coefficients $f_0=1/2$, $f_k=c_k/(i\pi k c_0)$ for odd $k$ and zero otherwise. The average in the analytic lower bound is a finite sum
$$
 \bar F=\sum_k f_k\,\frac{2}{2-i k\delta}.
$$
For the complex completion, factor the positive polynomial using the positive Fourier part of its log with half the constant term, exponentiate and retain degrees zero through $2m$. The exact theorem uses polynomial spectral factorization. Sampling this log is a numerical approximation. Transfer coefficients give the two amplitudes directly by Laplace integration. Independently evaluate the complex transfer on an angular mesh, sum all repeated frequency periods by a geometric series and use Simpson quadrature for the weighted overlap.

* [Designs](linewait-data.csv) give the degree, tap spacing, span, lower and upper bounds and both probability calculations. The long example has 4,093 possible tap positions and is a mathematical demonstration. Its performance leaves room for a simpler design.
* [Refinement](linewait-grid.csv) holds the integration mesh fixed while varying the log factorization, then holds the factorization fixed while varying quadrature. At the coarsest resolution the peak row normalization error reaches .000194 and integration misses by as much as .00313. Both exceed the declared $10^{-7}$ tolerance. At $128n$ factor samples and $256n$ quadrature intervals, the largest sampled row error is below $1.6\,10^{-13}$ and probability discrepancy below $2.8\,10^{-9}$. Sampled errors alone are not proofs of unitarity.
* [Timing and width](linewait-shape.csv) show failure under a wrong target. A shift of one pulse width drops the largest filter from .856 to .5645. The discontinuous sign control gives probability one at alignment. The [two-path attempt](linewait-curve.csv) checks analytic amplitudes against delay coefficients. See [plot code](linewait_plot.py).

Run with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. There is no random sampling.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/linewait.py
python3 -B OpticalStates/linewait_plot.py
~~~
