# Precision of the plane inference

[Reader](fringeplane.md) · [Proof](fringeplane-proof.md) · [Literature and protocol](fringeplane-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fringeplane.py
OPENBLAS_NUM_THREADS=1 python3 -B fringeplane_plot.py
~~~

[Chain checks](fringeplane-data.csv) · [Two polygon controls](fringeplane-polygon.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54001. All results mathematical or simulated.

Propagate the first two moments of the state conditional on the prefix sum forward through each affine map in homogeneous coordinates. Propagate the first two moments of the reader's linear part backward conditional on the suffix sum. Reconstruct frames by polar decomposition. Check the score identity independently at every cut, the two frame errors, each gate error on the circle and the conditional mean table error. Direct enumeration of all setting strings on chains up to three links agreed to $5.72\,10^{-15}$ absolute or better. The grid includes five and seven ticks, dimensions two through five, up to 32 links and 105 designs with stage-specific angle errors, anisotropic compression and offsets. All analytic inequalities passed to $10^{-9}$. This is a finite stress test, with no statistical confidence assigned to the grid.

The [previous prospective experiment](freshphase-check.md) has a score gap of 0.22257 against four labels, but that is a different question from certifying a near-perfect rotation. To certify combined state and effect root mean square error at most 0.1 with the present estimate, require a true score at least $0.499605$. At 4,096 trials the earlier one-sided 99% radius is 0.04742 before systematics. Even with zero bias, a radius of 0.0005 takes 36,841,362 independent launches by Hoeffding and is still too large to certify this target at sample mean 0.5.

For one prespecified inference with deterministic bias at most 0.0001 and a radius of 0.00014, use 470 million independent launches, bounded scores in $[-1,1]$ and a one-sided 1% tail. Claim the 0.1 bound only if the observed mean minus 0.00024 exceeds 0.499605. A mean significantly **above** 0.5 after calibration instead calls the model into question. For joint lower and upper tests allocate separate tail errors. These figures illustrate the price of the conservative estimate. They do not demonstrate that this many trials are necessary, nor certify the ball assumption. The assumptions on independent settings, loss and side information would require separate, considerably tighter checks. Inspecting individual settings distinguishes the displayed tilted polygon example even though the score cannot.
