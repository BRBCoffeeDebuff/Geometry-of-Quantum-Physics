# 43F · Checking a repeat and measuring a preparation

[Protocol](repeatline-protocol.md) · [Proof](repeatline-proof.md) · [Code](repeatline.py) · [Plot](repeatline_plot.py) · [Replay](README.md#replay)

## Counts of distinct transitions

Fourier transform the circle profiles at sampled angles and build the occupied-to-empty crossing block. Explicitly enumerate the two-pair minors for up to 16 levels on each side. At larger depths sum over columns by the two-row Gram determinant identity. Combine the mutually orthogonal two-spin, spin-plus-boson and two-boson sectors with their actual amplitudes. Compare to the purity expression in [Eq. (3)](repeatline-proof.md) using singular values. The algorithms check the finite algebra. The continuum bound is analytic.

* [Finite profiles](repeatline-data.csv) include the first harmonic plus a constant, the second harmonic with a constant, a complex mixture and a real envelope on the same circular internal combination. The held-out spin weight .63 gives $\rho=.3969$. It leaves a repeat fraction .6031 for the first harmonic. At full spin strength the second harmonic retains .5. The maximum absolute discrepancy within the studied finite matrices is below $4\times10^{-15}$ against $10^{-8}$ tolerance.
* [Smooth truncation](repeatline-cut.csv) removes an interval of radius $\epsilon$ around the omitted point, returning to full strength at $2\epsilon$. The full-spin repeat fraction decreases from .111 at .8 to .000067 at .0125 using 256 levels. [Refinement](repeatline-resolution.csv) shows the latter increases to .0000775 at 768 levels and 16,384 angular samples. It should not be called zero. Separate variations at .2 check sampling and depth. No stochastic errors or random seeds apply.
* [Broken alternatives](repeatline-control.csv) show the unit product norm if the two transfers carry distinguishable labels with no exclusion, and the impossible squared norm $-.1$ inferred at $\rho=1.05$.

## A particular instrument

On a ring choose the first raising harmonic alone. The omitted constant in the analytic profile acts trivially on these repeated same-sign states. Use the conventional mixture in [§4](repeatline-proof.md), with creation maps $s^\dagger$ on a single spin crossing and $d^\dagger$ for a free bosonic excitation. Prepare the vacuum. On the vacuum and one-excitation inputs implement the success operator
$$
 K=(\sqrt u\,s^\dagger+\sqrt{1-u}\,d^\dagger)/\sqrt2,
$$
zero on other input sectors. On the reachable states $(s^\dagger)^2=0$. This operator is a contraction because it is the compression of a normalized bosonic mode creation divided by $\sqrt2$ on input number at most one, with double occupation of the spin crossing removed. Use an ancilla with isometry $\psi\mapsto|1\rangle K\psi+|0\rangle\sqrt{I-K^\dagger K}\psi$. The drive supplies the excitation energy. Read the ancilla, apply the same operation after success and log every initial trial. This defines a finite simulation target, without assuming the same physical controls exist on an unknown line.

The unconditional probabilities of initial failure, first success only and two successes are $1/2,\rho/2,(1-\rho)/2$. [Explicit matrices](repeatline-instrument.csv) check the amplitudes and contraction through intermediate weights. The independently prepared boson predicts .5 for double success, the single crossing zero. At one prespecified setting use the midpoint .25 and classify equality as bosonic. For independent resets and hard bias at most .02 in either probability, 44 trials bound both errors below .01 by Hoeffding. [Bias sensitivity](repeatline-sampling.csv) is descriptive only. Verify ancilla error, transition gain, unwanted extra crossings and population outside the modeled sectors on independent preparations. A single success rate cannot calibrate the second action.

This engineered decision tests the stated preparation maps. The control already selects the allowed excitations and supplies a recorded bit. A null double count cannot by itself establish the field algebra, an action scale or the behavior of an unmodeled photon detector.
