# Checking the worst compatible population

[Explanation](eightphases.md) · [Decisions before calculation](eightphases-protocol.md) · [Proof](eightphases-proof.md)

Use the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. No random seed is needed. Run the [calculation](eightphases.py) and [plot](eightphases_plot.py) from the root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/eightphases.py
python3 -B OpticalStates/eightphases_plot.py
~~~

The [continuous gap](eightphases-gap.csv) is drawn from number weights. The [exact population table](eightphases-data.csv) sums the residue classes through 89. The first omitted term times $1/(1-\sqrt2/91)$ bounds the remaining probability by a geometric series. For two and three phases the reported slope is a matrix-bound coefficient only. The least population is zero in both cases.

[Independent matrix checks](eightphases-checks.csv) form the coherent reference vectors in the number basis and average their outer products without separating residue classes. For any $k\ge0$, $F\ge ka-\lambda_{\max}(k A-P)$ when the observed mean is $a$. Search the concave right side over $[0,36]$. This lower bound and the explicit state on the other side test sharpness independently. A first scalar optimizer missed the corner by up to $8.13\,10^{-10}$ in the objective. Direct interval refinement reduced this below $3\,10^{-15}$ at cutoffs 24 and 46, including the held-out 12 phases. Individual readings and trace have errors below $3\,10^{-16}$. The largest eigenvalue of the violated side $A-bI-DP$ stays below $2\,10^{-16}$ at those cutoffs. Truncations as short as $M$ sometimes miss the first interfering component. The proof includes the infinite tail. Numerical cutoffs are checks.

## One statistical decision with eight settings

Collect one bit of joint silence on each fresh launch. Use the intended optical pulse shape and a reference of squared strength $\sqrt2$. Choose one of eight phases independently and uniformly each time, independently of the source. Keep all readings, including blanks, multiple responses and failed preparations. The statement concerns the effective state **after** common detection loss, referred back through a calibrated displacement. No pre-loss fidelity is inferred.

A reference error of norm .004 changes any probability by at most .004 because two coherent projectors differ in operator norm by $\sqrt{1-e^{-\|\Delta z\|^2}}\le\|\Delta z\|$. Include phase errors, mode mismatch and strength calibration there. Allow a further .003 absolute bias for remaining effects. Independently calibrate the reference vector by interferometry, check dark gates and recovery, log missing launches, and verify that a randomized setting cannot alter preparation. The large threat is a mode error or an unaccounted loss between the named state plane and the counter. If the bias allowance cannot be verified the test is inconclusive.

Ideal target silence is .343819. At population at most .5 the proof bounds it above by .293527. With the bias allowances the [decision table](eightphases-test.csv) gives a lower rate .336819 for the target and an upper rate .300527 for the competing class, to six decimals. For **6,993 independent launches**, 2,229 or more joint silences reject the low-population class. Fewer reject the ideal target in this directional comparison. Each error bound is .01 by Hoeffding at the unrounded midpoint. An intermediate state can be inconsistent with both descriptions. Selecting this design after testing other phase counts on the same data would require new error control.

For a classical mixture of coherent waves with the same Poisson detector law, target population is at most $\max_{\mu\ge0}\mu e^{-\mu}=1/e$ even allowing spectator modes. It belongs to the low-population class. A successful exclusion would challenge this source class with that detector model. Standard quantum optics predicts the full calculation. The rate supplies no calorimetric information about an individual detector.
