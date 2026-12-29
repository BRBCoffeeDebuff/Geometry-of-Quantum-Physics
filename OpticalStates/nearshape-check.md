# 41L · Checks on imperfect shape selection

[Reader](nearshape.md) · [Proof](nearshape-proof.md) · [Prior results and frozen comparison](nearshape-protocol.md)

## A consistency test on a specified wave

Fix the target $\sqrt{.88}\,g_1+\sqrt{.12}\,g_3$ of [41K](whichwave-proof.md), with the same pulse width, time and physical stream. Use the full projector described in [41K's measurement note](whichwave-check.md), including the quiet reference outside the six selected orbitals. Do not select only successes within the observed band. The ideal best pulse has squared overlap .88 by 41L §4. The theorem implies $F\le.96$. For this particular superposition the exact free calculation is slightly stronger at .95833043. We keep the predeclared weaker cut.

Compare the free preparation with an independently prepared target of fidelity .99, for example a direct single-boson preparation with .01 vacuum admixture. Ordinary quantum mechanics with the specified fermionic source predicts the same ceiling as this argument. Classical overlap of normalized waveforms alone describes neither the projector nor the statistics of whole-state preparations.

[One test](nearshape-test.csv) uses 23,026 independent triggers and the midpoint .975. At least 22,451 passes reject the free-source limit toward .99. Fewer reject .99 toward the lower alternative. Count invalid and missed attempts as failures. With total absolute probability bias bounded by .005 on each side, each Hoeffding tail is below .01. This excludes only the specified preparation and readout assumptions. It cannot establish a new law of physics.

The theorem uses the best pulse over *all* widths and centers. A numerical search over templates alone provides a lower bound on that maximum and cannot certify an upper limit. Here the analytic maximization fixes the ideal projector. Check the implemented projection separately with occupation and phase standards, including known coherent sums of the three substitutions. A bound on operator-norm error of the projection bounds the probability error for every input. It must share the .005 budget with the reference check, background, missed trials, preparation drift and any uncertainty in the alternative. Include failure probability of the calibration separately. Finite-mode simulations with known spectators can realize this comparison in principle. A continuum without a spectator guarantee remains a serious experimental limitation.

## Numerical attempts to disprove the estimate

[Calculation](nearshape.py), [figure](nearshape_plot.py). In the unit-width chart a candidate pulse with complex parameter $\lambda=\tau+i t$ has coordinate $z=(\lambda-1)/(\lambda+1)$. For coefficients $c_n$ the squared overlap is
$$
 (1-|z|^2)^2 \left|\sum_{n\ge1}\sqrt n\,c_n z^{n-1}\right|^2.
$$
This follows from the geometric-sequence evaluation in the proof. We compare with direct integration in physical frequency. For the free optimization, independent Gauss–Laguerre samples of the entire two-variable kernel are compared with a finite coefficient singular-value calculation. At least as many nodes as the highest shape index integrate the necessary polynomial products exactly. A common time translation multiplies rows and columns by phases.

* [51 shaped examples](nearshape-data.csv). The largest difference in the resolved checks is below $2.2\,10^{-15}$ against the declared $10^{-8}$. At third-shape weight $10^{-7}$ the error ratio is 2.9999999. The column marked proved identifies examples within the .96 analysis threshold. No inference is made from the theorem for lower fidelities.
* [16 complex mixtures](nearshape-other.csv) up through order 12, fixed NumPy seed 4112. [Independent grid refinements](nearshape-grid.csv) retain a quadrature error as large as .256 at too few points. The raw search can miss the best squared overlap by .0685. Local refinement from four grid seeds changes the answer by less than $10^{-8}$ across refined searches in this sample. Finite optimization does not prove global optimality.
* A failed integral used the orbital factor $\sqrt\tau$ instead of $\tau$ for a **wave**. The fault is invisible at unit width. Re-evaluation of that normalization for the fitted templates gives a false probability as large as 1.568. The faulty_width column preserves this failure. The corrected calculation uses each specified wave's unit norm.
* [Clock and channel controls](nearshape-clock.csv) include two streams and missed alignment. [Narrow band](nearshape-band.csv) compares the first and third shapes at $\tau k\le.01$. The conditional score is .9999773 despite zero full overlap. Only .00019735 and .00057645 of the two probability masses survive. The unnormalized overlap squared is about $1.14\,10^{-7}$.

Run from the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/nearshape.py
python3 -B OpticalStates/nearshape_plot.py
~~~
