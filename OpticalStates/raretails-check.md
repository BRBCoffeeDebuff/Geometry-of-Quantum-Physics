# 42O · Checks with a heavy-tailed blank

[Guide](raretails.md) · [Proof](raretails-proof.md) · [Protocol](raretails-protocol.md) · [Code](raretails.py) · [Plot](raretails_plot.py)

## Choice of law

Per unit hyperbolic area use Poisson rate one with vector mark $\xi=G/R$. Here $G$ has two independent standard normal coordinates and independently $R$ is the length of a standard three-dimensional normal vector. Each mark coordinate has variance one because $\mathbb E R^{-2}=1$, and $\mathbb E R^{-4}=\infty$. This is a Student vector with three degrees of freedom divided by $\sqrt3$. Its characteristic function at vector length $s$ is
$$
 \phi(s)=\sqrt{2/\pi}\int_0^\infty r^2 e^{-(r^2+s^2/r^2)/2}\,dr=(1+s)e^{-s}.
$$
For instance $\int_0^\infty e^{-(a r^2+s^2/r^2)/2}dr=\sqrt{\pi/(2a)}e^{-s\sqrt a}$ by completing the square and substituting $\sqrt a\,r-s/r$. Differentiate in $a>0$. [Direct integration](raretails-marks.csv) checks the result.

## Numerical discrimination

[Reflected matrices](raretails-data.csv) use $v=.5$ on the wide $h_1$. Order 3 means $h_3$ on the narrow probe. Both are defined in [the proof](raretails-proof.md). Order 1 replaces the narrow shape by $h_1$ as a comparison. The Gaussian uses the same one-test variance and every cross covariance.

* At $u=1$ the three reflected entries for the normalized centered cosines are .42650, .011317 and .0000014212 for the Student model. Their normalized overlap is 14.5363, compared with .01082 for the same probes on a Gaussian. The sign of the determinant is decisive even on a coarse grid. The alternate pair of positive shapes gives .956 at this width. It also fails at sufficiently narrow widths on the scan, exceeding the prespecified 1% margin at $u=6$. The proof only needs the order 3 case.
* [All entries](raretails-entries.csv) include the integrated gradient dot product and independent Gauss–Jacobi boundary quadrature from A's disjoint kernel. At 64 nodes per panel the largest relative disagreement is below .000009. Changing the integration from 40 nodes and log padding 15 to 64 and 18 changes the held-out normalized overlaps at $u=7,8$ by less than .000007 in relative terms. Narrowing makes the denominator tiny. A large ratio need not imply a large absolute signal.
* Two errors caught by the independent covariance check are worth keeping. The first boundary formula missed a factor two per profile. The initial adjustment to drop zero Taylor terms then counted missing moments on both profiles additively. The expansion uses the **same** power of both variables. Drop terms of degree below the larger vanishing order. The spectral gradient calculation, which drives the jump prediction, was unchanged.
* The direct floating point calculation of $\frac12[\phi(|p+q|)+\phi(|p-q|)]-\phi(|p|)-\phi(|q|)+1$ can lose essentially every significant digit. For $s=\max(|p|,|q|)$ subtract the value and linear term in squared radius from $\phi(s+d)$ analytically. The remainder is
  $$
  e^{-s}\left[(1+s+d)(e^{-d}-1+d-d^2/2)+(s+d)d^2/2\right].
  $$
  Use a local series starting at cubic order for the parenthesized exponential difference and a rationalized radius change $d$. [80-digit direct checks](raretails-precision.csv) on the same coarse nodes recover the stable results to relative error below $10^{-12}$. For the last diagonal the naive calculation gives about $4\times10^{-13}$ instead of $7\times10^{-34}$. High precision tests the arithmetic on those nodes. Increasing the grid tests the integration separately.

## A different, physical comparison

Use just one positive-shape signed amplitude on each independently prepared blank with the [instrument and scale controls of 42M](reflection-check.md). Standardize by an independently calibrated root mean square. The broad profile is a constant multiple and dilation of [42N's profile](bulknoise-check.md), so the same disk integral applies with $\phi$ above replacing the Bessel function and rate one. The variance exists, but the sample variance need not have a finite variance of its own for this source. A variance-based Gaussian calibration on the unknown test data is unjustified. Use a separate known Gaussian reference and verified transport of the amplitude scale.

The expected cosine at twice the standardized reading is [.185339](raretails-probe.csv) versus .135335 for the Gaussian. At .005 systematic allowance on each mean and independent readings, use 23,022 launches and reject the Gaussian for the specified alternative if the mean exceeds .1603370112. Otherwise choose the Gaussian over that fixed alternative. Hoeffding gives at most .01 directional error, conditional on calibration. The standard checks for gain transport, added noise, clipping, all missing triggers and independence are essential. The width scans above do not supply additional rejections. A null result rules out this particular alternative only at the stated sensitivity. No experimental trials were run. This comparator tests a shape hypothesis. It cannot establish that observed time should be treated as an auxiliary Euclidean coordinate.

## Replay

Use the [study environment](README.md#replay) and run from a disposable repository root.

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/raretails.py
python3 -B OpticalStates/raretails_plot.py
~~~

Five tables and a figure reproduced byte for byte.
