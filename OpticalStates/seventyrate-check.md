# 43Z · Finite verification and the precision problem

[Reader guide](seventyrate.md) · [Proof](seventyrate-proof.md) · [Predeclared comparison](seventyrate-protocol.md)

Run [the code](seventyrate.py) from the root in the [pinned setup](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/seventyrate.py
python3 -B OpticalStates/seventyrate_plot.py
~~~

No stochastic simulation. All reported sample sizes are prospective. [Figure](seventyrate.png).

## Independent checks

* [Shapes](seventyrate-shapes.csv) constructs unit test vectors, computes their dot products with the three vertices, and checks the resulting Gram matrices. The alternative gives negative smallest eigenvalues of about $-0.0181,-0.0214$ in the two affected rows. Integer row elimination and exact fractions check the cancellation.
* [Linear programs](seventyrate-data.csv) optimize the three unknown contrasts separately over the bounded scalar inequalities. Dropping one row at exact calibration leaves possible yes rates spanning $[0.25,1]$, $[0,1]$ or $[0.5,1]$ depending on the pair retained. All three give 0.7. The endpoints agree within $10^{-10}$ with the small-error formula through $\delta=0.001$. At $\delta=10^{-5}$ the range is 0.692324 to 0.707660. This is an outer bound on physically possible tables.
* [Depth](seventyrate-depth.csv) tests feasible vector construction at every stage and exact recovery with a retained terminal term within $10^{-13}$. Targets include $\sqrt2/5,-1/\pi$ and 0.89. At depth sixteen the probability error from discarding the terminal contribution is bounded by $0.75/65536$ for the inner interval and twice this outside it, independent of calibration error.
* [Orientation integration](seventyrate-orientation.csv) uses a latitude-dependent rotation by $\beta$ times height as in [43W](raycost.md). Average the twist axis in a frame attached to the pair using Gauss cosines and uniform azimuth. At $\beta=\pi$ the target gives 0.7000 and 0.30684 for two fixed orientations and 0.48890 averaged. The edge rate also shifts, so saturation fails. The 32 by 64 and 64 by 128 grids agree in the reported figures. Uniform randomization and an actual device symmetry are different premises.

## Prospective precision budget

The candidate geometry is assumed for the three shapes, with $e=0$. It would require a separate justification. Use one prepared two-level system and its binary analyzer per independent launch. Rotate the entire pair uniformly afresh. The standard trace formula gives 0.25 and 0.70 at the two separations. A classical wave gives the same transmitted power fractions with ideal matched filtering. A binary reading further needs a detector law. The narrow artificial 80% alternative is a diagnostic table, not evidence for a physical device.

1. **Independent edge calibration.** For a target mean error below 0.008 from the theorem, require $0\le\delta\le10^{-5}$. At the top of that range (1) implies at most 0.00767612 absolute deviation. Conditional on independently verified edge bias at most $10^{-6}$, require an empirical yes rate no greater than 0.250005. A one-sided Hoeffding allowance of $4\,10^{-6}$ at error probability .002 takes **194,206,503,076** independent launches. [Precision table](seventyrate-precision.csv) separates theorem error, inequality defect and the calibration design. A failed calibration leaves the conditional test inconclusive. The number is sufficient for this design. Other estimators or physical premises can change it.
2. **One independent target test.** Allow an additional 0.002 absolute target bias for a combined ideal-law allowance under 0.01. Under the artificial law allow 0.01. At **494 or more yes readings in 656** independent launches reject the conditional 70% prediction toward 80%. [Binomial tails](seventyrate-sampling.csv) at 0.71 and 0.79 give size 0.00781 or less and miss 0.00985 or less. Adding the calibration error probability keeps overall false rejection under .01. The miss guarantee concerns a target test that proceeds after valid calibration. No repeated testing of other shape selections is included.
3. Count every attempted launch, with a fixed binary assignment for failures. Bound separation errors, nonuniform rotations, analyzer drift, unobserved failures and source variation independently of the target. Common-mode drift can invalidate both the bias budget and the independent-trial calculation. The one-part-per-million edge requirement alone makes this design unattractive. The controls and depth studies have no additional significance claims.

The simpler direct test of a specified ordinary qubit law has no trine calibration overhead. The geometric argument provides a logical relation between measurements, with a large precision cost if used to make a quantitative prediction from an uncertain edge alone.
