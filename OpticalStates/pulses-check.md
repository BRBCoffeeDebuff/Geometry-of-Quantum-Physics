# 38O · Reconstructing the control and checking the response

[Example](pulses.md) · [Proof](pulses-proof.md) · [Test](pulses-test.md) · [Prior art](pulses-protocol.md)

Use the [pinned Python environment](README.md#replay). From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/pulses.py
python3 -B OpticalStates/pulses_plot.py
~~~

These [calculations](pulses.py) and the [plot](pulses_plot.py) are deterministic. No seed or experimental sample enters. Grid resolution and replicate count have different meanings.

## Direct propagation

The [recipe](pulses-controls.csv) gives a pair $(c,s)$ for each step of each design. Use the step-zero pair as the initial column, equal to ready up to phase and rounding. For each positive step in order, normalize its real pair as $f=(c,s)^t$. Replace the complex two-vector $u$ by
$$
u+(e^{0.4ix}-1)f(f^tu).
$$
Report the squared magnitude of its first entry. This unitary propagation takes no Gaussian response as input. The Gaussian **does** enter when the designer chooses the pulse settings beforehand. The recipe is rounded to 13 significant digits. Regenerate it for the last digits. The [traces](pulses-trace.csv) show a subsample of the calculation.

To compile, split reciprocal roots of the real symmetric polynomials for the two probabilities. Take the inner roots of each pair and rescale by the constant autocorrelation coefficient. The complement has a double zero at unity, which is removed before splitting and restored as one zero of its factor. Remove final projections recursively as in the [proof](pulses-proof.md).

**Failed version.** Direct root selection alone produced errors above $10^{-8}$ at 18 and 20 steps. Near a low minimum, the spectral factors are sensitive to roundoff. The [data](pulses-data.csv) preserve the raw propagated error against the designed polynomial. The revised code refines the first factor by Newton corrections on its autocorrelations before extracting controls. At 20 steps the mismatch against the design fell from $2.86\times10^{-8}$ to $7.18\times10^{-13}$. The latter is still above the ideal truncation bound of $2.49\times10^{-15}$. The 20-step result is limited by numerics. The exact inequality concerns the analytic polynomial. No certification of the last digits of the compiled control is claimed.

## Separate tests

* Compare the direct states with the finite cosine polynomial on 1,201 equally spaced points over one period plus irregular values. Check unit norm to $10^{-12}$, compiler and probability agreement to $10^{-9}$. The interval errors are sampled maxima. Only the analytic bound applies continuously.
* Compare Gaussian averaging by Hermite quadrature of the evolved probabilities with the independent Fourier rule multiplying harmonic $k$ by $e^{-v(0.4k)^2/2}$. The [grid](pulses-grid.csv) uses orders 8 through 96 at variances 0.25 and 1. Held-out means are $-5.73,-2.41,-0.91,0,0.127,1.03,3.71$ and the first repeat $2\pi/0.4$. Report the repeat separately. At 20 pulses and unit variance, order 8 misses by about 0.000142, order 96 by less than $10^{-12}$.
* For the [weighted test](pulses-scores.csv), integrate on the physical range by adaptive quadrature and by independent Legendre rules of orders 32 to 512. Compare the full-line formula by a four-uniform convolution, retaining the omitted-mass bound. For the squeezed target the finite integral error falls from 0.000316 at 32 nodes to under $10^{-12}$ at 512. A five-push design of total width 1.5 is simulated directly as a noncommuting control. The threshold uses the [conservative calculation](pulses-test.csv), independent of this control.

## Assessment

A qubit uses two real state coordinates after normalization and phase removal. The stored wave mode, readout axis, externally chosen coupling strength and programmed sequence still enter. These examples use one common width and one real axis setting per pulse. The oscillator translation uses one coupling scale and no axis sequence, at the cost of an infinite-dimensional pointer. Standard quantum mechanics supplies both calculations. A finite fit of the bit alone is weak evidence for an underlying geometry. The next assumption to remove is the uniform budget on every launch.
