# Comparing the real line and the ladder

[Reader](foldclock.md) · [Proof](foldclock-proof.md) · [Literature and protocol](foldclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B foldclock.py
OPENBLAS_NUM_THREADS=1 python3 -B foldclock_plot.py
~~~

[Two spectral lines](foldclock-data.csv) · [Window resolution](foldclock-mesh.csv) · [Drift and continuous spectrum](foldclock-curve.csv)

Two equal amplitudes at energies $E_0,E_1$ are read with a sum/difference mixer. Compute the line law from $\cos((E_1-E_0)u)$ and integrate the cycles separately. The smoothed Fourier coefficients also contain the transform of $|w|^2$, the autocorrelation of the frequency sine. Independently integrate the Gram blocks of the folded coefficients over the fractional frequency, splitting at every support endpoint. Agreement is within $1.3\times10^{-10}$ at the five planned window lengths including the held-out 17. No sampling or seed.

An initial fixed Gauss rule on each half-wave missed rapidly oscillating factors, with discrepancy as large as 0.34235. Pure weighted infinite quadrature also warned at very small frequencies. Use the refined ordinary mesh for scaled frequencies below 2.3 and oscillatory quadrature above it. The mesh table shows the second moment converges much more slowly than normalization. Its exact value follows from Parseval, independently of that truncation.

For gap 0.997 the first brightness harmonic, normalized to one for exact alignment, falls from 0.99848 at one cycle to 0.02321 at 1024. Prematurely pricing by the unsmoothed integer part would give zero mean and no fringe even at one cycle. The contrast of the complex phase factor in the figure isolates the co-rotating term. A common offset of 0.31 changes the cost but preserves the exact unit-gap fringe.

For a continuous exponential energy law of mean 0.5, $\mathbb E\lfloor E\rfloor=1/(\exp(2)-1)=0.15652$ by summing survival probabilities at the integers. The smoothed cost for $\eta\le1$ is this value multiplied by $\mathbb E\exp(2V)$. Independently sum the first 29 windowed survival integrals. The continuous curve measures the cost of the representation, with no assertion that a specific readout attains the best score. The safety column is the additive loss in Eq. 2 at the displayed 51P numerical penalty.
