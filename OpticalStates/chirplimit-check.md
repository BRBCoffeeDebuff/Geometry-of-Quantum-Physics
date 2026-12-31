# 40R · From two copies to a number

[Reader](chirplimit.md) · [Comparison](chirplimit-protocol.md) · [Proof](chirplimit-proof.md)

## Reference and independent checks

Use dimensionless frequencies $x,y>0$. With $f(E)=\sqrt E e^{-E/2}$ and a constant unit share amplitude, [40O](fraction-proof.md) gives $A=e^{-(x+y)/2}$ with identical exponential marginals of peak one. All phases preserve their intensities. A second reference flips sign in the quadrant $x,y>\ell=\log 2$. Dividing each axis at its median gives a two-by-two matrix proportional to a Hadamard matrix, rank two with equal Schmidt weights. This second response uses a preferred frequency, allowed in 40R.

For the product example the difference of two independent unit exponential variables has absolute value $d$ of density $e^{-d}$. Integrating the exchange phase over the other frequency gives
$$
P_t=\int_0^\infty \frac{e^{-d}}{1+t^2d^2}dd
=-\frac{\operatorname{Im}[e^{i/|t|} E_1(i/|t|)]}{|t|}
$$
for $t\ne0$, with $P_0=1$. The last identity follows by partial fractions, with $E_1$ the principal exponential integral. For the sign control, given $d$, the first two frequencies straddle the cut with probability $p=e^{-2\max(0,\ell-d)}-1/4$. Across the cut the complex integral picks up a factor $1-e^{itd\ell}$ up to conjugation. Multiply the original integrand by $1+p(1-2\cos(td\ell))$.

From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/chirplimit.py
python3 -B OpticalStates/chirplimit_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. No randomness. Seven tables and one plot reproduced byte for byte. [Reference integrals](chirplimit-data.csv) use direct quadrature and the exponential integral where applicable. The [matrix method](chirplimit-matrix.csv) propagates the full quadratic phase, traces the second port and squares the reduced density. A distinct implementation sums the discrete exchange phases by geometric series with the frequency difference law from convolution. They agree to $10^{-9}$ on the same grids. Refining [range and spacing](chirplimit-grid.csv) separately brings the discrete results within $10^{-6}$ of the continuum. Coarse agreement between solvers does not ensure an accurate physical result.

At $t=16\pi$ the product reference changes from purity 1 to 0.0295262. The two-term reference moves from 0.5 to 0.0302917. At the held-out 3.5, the values are 0.296599 and 0.330551. A linear phase leaves purity unchanged. A response preloaded with $-16\pi$ exchanges the two results. A [resonant lattice](chirplimit-lattice.csv) gives purity one, even with the chirp. [Curves](chirplimit-curve.csv) are illustrative. This study reports simulated optical states, with standard squared amplitudes and no measured clicks.

## What a laboratory could reject

Prepare two independent identical pure pair outputs per trial. Interfere the first photons on a balanced beam splitter after matching every other mode. Check for one photon in each second arm, and one in each of the two splitter outputs in the same predeclared window. Count those fourfolds as successes. Every other pattern including absence, bunching, multiple arrivals, unresolved numbers, late records and misses scores zero. The balanced splitter's separated-output event projects onto the antisymmetric internal component. For independent reduced states $\rho,\sigma$ its probability is $(1-\operatorname{Tr}\rho\sigma)/2$. Identical states give $(1-P_t)/2$ by the swap identity. With pair production probability $p$ per source and independent per-photon efficiency $\eta$, the ideal fourfold probability becomes $p^2\eta^4(1-P_t)/2$ before background and misidentification.

A pure chirped pair of rank at most two has $P_t\ge1/2$, so the event rate cannot exceed 0.25 under the identical-copy premise. The continuous conversion with rank at most two **before** chirp and both initial marginal density bounds one gives $P_t\le1/4$ by the [inequality](chirplimit-proof.md), hence at least 0.375 with unit pair probability and efficiency. The product example predicts 0.48524. The decision requires no fit to the intermediate phase.

**Reject the two-term pure-output cap at the chirped setting for 262 or more fourfolds in 836 independent two-copy trials.** At midpoint 0.3125 and bias allowance 0.01 either one-sided error is at most $\exp(-2\cdot836\cdot0.0525^2)<0.01$ under the [specified brackets](chirplimit-test.csv). A low result challenges the promised large effect only with the stated calibration and power premises. Other calculations are controls. A high result cannot establish infinite rank or refute all possible finite caps.

Calibrate purity of the joint preparation, identical input states, chopper timing and dispersion, overlap, splitter ratio, false heralds, spectral regularity, number resolution, background, multipair production, dead time and losses independently. Mixedness or distinguishability can raise coincidences even with separable outputs. A 5% single-photon loss reduces 0.375 to 0.30544 in the [loss table](chirplimit-loss.csv). The fixed power guarantee then fails. Realistic converters may produce few pairs, require a new unconditional design and lack certification of the density envelope. Error rates above condition on the bias calibration holding. A programmable classical joint amplitude reproduces Schmidt arithmetic. A prediction of four detector records requires its own detection model. The quantum comparison already permits this phase dependence.
