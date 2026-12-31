# Counting misses before the averaging trick

[Reader](randomstrength.md) · [Protocol](randomstrength-protocol.md) · [Proof](randomstrength-proof.md)

## Proposed instrument

Use the [46V apparatus](shortmask-check.md). For one preselected comparison on its first profile, choose fresh independent signed target angles from a Cauchy distribution of scale .01. Keep the hold length fixed. For angles beyond ten radians perform the baseline instead and retain the launch. Compare the joint return with its angle-specific target, treating every loss as a failure. Check signed phase linearity independently on known levels, and calibrate reference, path weights, switching, leakage of the setting to retrieval, dark counts and failed returns. A negative control angle requires a reversed coupling or verified equivalent. Let the combined absolute error in each probability be at most the stated bias.

Predicted ideal and specific substituted-device failures are 0 and .000130434955. The registered .0002 bias allows overlapping predictions for every sample size. **Failed sensitivity target.** The bias must be below .00006521747. At a hypothetical .00001, [exact binomial tails](randomstrength-test.csv) give 96,353 independent starts, rejecting the ideal at five or more misses and the named alternative below five. Worst errors are .003131 and .010000 rounded up. Only this comparison at this scale is counted. Other scales illustrate sensitivity. These are theoretical predictions, with no physical data or discrepancy from ordinary coherent evolution.

A general storage certificate would require all three settings and an independent mean calibration. Use simultaneous one-sided upper limits on the three failure rates and the mean, for example dividing the allowed error four ways. Add the appropriate systematic bounds. To use the full-line theorem after substituting the baseline add the tail probability $.00063662$ to each shifted failure upper bound. The resulting [general estimate](randomstrength-proof.md) is vacuous here, even before statistical error. The ideal law has infinite mean absolute strength.

## Replay

Use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 in the [repository environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/randomstrength.py
python3 -B OpticalStates/randomstrength_plot.py
~~~

* [Solver](randomstrength.py) and [figure](randomstrength_plot.py). The [moving test](randomstrength-moving.csv) uses seed 4623, three segments and 2, 3 and held-out 5 paths. Compare full matrix exponentials to ordered expansion over spectral projectors, averaging each path amplitude by the Cauchy identity. The largest discrepancy is below $2.1\,10^{-15}$. Reversal conjugates the overlap to $10^{-9}$. Replacing ordered evolution with the exponential of the average generator changes an overlap by up to .139. All 330 evaluations satisfy (3) to $10^{-9}$, including zero energy and stationary controls. [Scalar bounds](randomstrength-envelope.csv) show how a wrong total costs margin even with perfect location.
* [Full-line calculation](randomstrength-data.csv) computes the squared projected norm from a sum over **pairs** of spectral frequencies. Fourier integration multiplies pair terms by $e^{-s|\nu-\nu'|}$. An independent path decoder agrees at six strengths to $10^{-9}$. Squaring a single averaged amplitude instead gives .000659906 at scale .01 versus .000147477 for the true unbounded failure. [Quadrature](randomstrength-cuts.csv) in the angle $\arctan(x/s)$ has estimated absolute integration error below $2.1\,10^{-13}$, distinct from the omitted tail bounded above by $2\arctan(s/M)/\pi$ at cutoff $M$. These deterministic calculations supply no experimental trial count.
