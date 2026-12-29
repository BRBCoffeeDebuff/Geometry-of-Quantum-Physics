# 39T · How to try to disprove the comparison

[Reader](matched.md) · [Proof](matched-proof.md) · [Design](matched-design.md) · [Bounds](matched-bounds.md)

## A proposed experiment

The primary comparison is between one realizable timed reading and the **ceiling** calculated for the ramp. A bad implementation of a ramp receiver would be too easy to beat.

Use a calibrated transmission line, the common coherent phase standard and the [39R pointer](effort-check.md). Prepare the cubic $c=\sqrt{210}s(1-s)(2s-1)$ on one duration, with full mean incident energy $70\hbar/\tau$ for either sign. Use $h=c$ for the pointer, zero outside the interval. With position and momentum in the dimensionless canonical convention, set their initial variances to 1 and $1/4$ respectively. This gives blank added energy $42/4=10.5$ and reading variance $35/(2\pi)+1$. The signed position means are $\pm2\sqrt{70}$. Do not use a second measurement to sort the first result.

Preassign independent runs with positive, negative and blank displacement. Randomize order and keep every attempt. Let $D$ be the difference of the two signal means divided by twice the sample standard deviation on blanks. The predicted population ratio for the cubic is **6.52803**. The corresponding ceiling using the ideal ramp precision is **6.42132**. This is a comparison of calibrated weight measurements with additive noise. The latter number is a bound for a linear mean readout under the model, not a universal bound on arbitrary differences of nonlinear outputs divided by blank noise.

* Separately calibrate incident energy, pulse shape, area closure, time registration and impulse response including the two edges. Verify meter variances and free evolution with the coupling disabled. Measure outgoing energy on independent blanks. Check the common Gaussian variance, any timing dependence, clipping, losses and recovery. The allowed combined systematic uncertainty in the population ratio or comparator is 0.01 on either side. Unbounded missing records, failure of Gaussianity, or drift outside calibration makes the stated error probabilities inapplicable.
* For $n=100{,}000$ independent records **per group**, $\sqrt{2n}D$ has a noncentral Student law with $n-1$ degrees of freedom and noncentrality $\sqrt{2n}$ times the population ratio. The independent sample variance supplies the chi-square denominator. Use threshold 6.47467863. Above it reject the hypothesis that the cubic achieves at most the ramp ceiling. Below it reject the specified cubic result against that alternative. Under the stated simple bounds and adverse deterministic calibration offsets, the false-alarm and miss probabilities are each below 0.0016. [Calculation](matched-test.csv). A much larger reading would also require a model audit. A single comparison receives this error calculation. Smaller sample sizes are planning checks.
* As a diagnostic, keep the cubic weight but switch the source to the linear ramp. The squared overlap is $7/10$. The mean shrinks by $\sqrt{7/10}$ and the blank variance stays fixed. Switching the sign of either the source or the weight reverses the mean. Run the metrology separately from any quantized lookup. A classical colored-noise model with the same impulse response and noise predicts these same results. A null would challenge the calibrated realization of a geometric matched reading. There is no new experimental evidence or distinctive quantum effect here.

## Reproduction

Use the [pinned environment](README.md#replay) with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. In a disposable copy run from the repository root

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/matched.py
python3 -B OpticalStates/matched_plot.py
~~~

[Solver](matched.py), [rational checker](matched_cert.py) and [figure](matched_plot.py) are deterministic. Seven tables and one plot reproduced byte for byte. The checker can also be run alone against [the rounded coefficients](matched-trial.csv).

* The [main table](matched-data.csv) separates analytic trials, exact enclosures before display rounding and a uniform-grid calculation. The [shape table](matched-shape.csv) normalizes sampled curves for display only.
* In an independent [real-time calculation](matched-grid.csv) use constant slopes on 64 through 1,024 cells with orthonormal cell coordinates. Form the log matrix from second differences of $x^2(\log x/2-3/4)/\pi$, evaluated by its zero limit at the origin. The integrated product of the two primitive ramps in columns $i,j$ is $(n-1/2-\max(i,j)-\delta_{ij}/6)/n^2$ with zero-based indexing. Subtract the outer product of their means, enforce zero net slope and solve separately for both midpoint parities. The slope has parity opposite to the weight. The column named free_opposite applies the log matrix directly to amplitudes of that opposite parity. The step control solves a linear system with triangular load. This calculation uses no polynomial trials or optimal-shape equation to force odd symmetry.
* At 1,024 cells and $E=10.5$ the odd value is 0.15302574 and the even value 0.11836598. The fixed original reversal gives 0.13061798. The odd value is a little below the twelve-term trial, as allowed for a finite grid. At 1 and 100 the independently computed optima differ from the enclosed interval by less than $2\,10^{-7}$. The strong-equation polynomial residual at 10.5 still lost about 0.046 in the inverse quotient at sixteen terms, in exploratory quadrature. The integrated bound avoids that loss. The energy-one control also breaks the claim that the cubic always beats a sine. Grid comparisons are deterministic and carry no sampling interpretation.
