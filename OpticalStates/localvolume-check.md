# One fixed local test, selected on theory alone

[Reader](localvolume.md) · [Proof](localvolume-proof.md) · [Literature and protocol](localvolume-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B localvolume.py
OPENBLAS_NUM_THREADS=1 python3 -B localvolume_plot.py
~~~

[Settings and predictions](localvolume-data.csv) · [Box calculation](localvolume-interval.csv) · [Transmission check](localvolume-power.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic. The independent check uses the previous chain implementation.

There are 22 distinct preparation points after removing duplicated vertical states and 12 reader directions up to sign. Searching 1,609,300 quadruple and triple pairs left 1,118,880 numerically nonsingular pairs. Factor the augmented matrix into the homogeneous preparation matrix and the reader matrix extended by the normalization. Compute the entrywise singularity radius over eight independent sign directions up to global reversal. Select the largest, then larger absolute determinant, then lexicographic order after rounding to ten decimals. These are simulated comparisons. No global floating-point optimality certification is needed for the selected test.

The chosen determinant magnitude is 5.1831825220. Sequential operation matched every entry within $10^{-12}$. An independent search through the 4,096 box corners recovered the singularity radius within $10^{-9}$. A matched wave and a duplicate row gave zero volume. Changing column order preserved the magnitude. The regular tetrahedron reached the ball ceiling. A shared coin mixing two different rank-two projections gave positive volume despite each component being planar. The rank premise concerns all memory present at the cut.

## Proposed measurement

Use independent randomized choices of the four preparations and three readers. Predeclare the indicated table before observing data. Use a coherent balanced interferometer, phase steps of 30 degrees, the fixed 345-degree reference and the incident-normalized signed energy difference per launch. Missing output gets zero. Verify fixed offsets, input normalization and cross-talk on independent runs. The hidden device is an alternative mathematical response law. A failed test of a ball would first motivate checking for other modes, hidden timing and information leakage.

For 20,000 independent readings per cell, take the simultaneous half-width $h=\sqrt{2\log(24/0.01)/20000}+0.005=0.032899$ rounded up. The first part is a union bound on two-sided Hoeffding tails for the twelve cells. The rest assumes a separately certified deterministic absolute bias per cell. Use the same confidence box for both decisions. Reject a fixed affine planar carrier if the minimum absolute determinant in the box exceeds zero, and a ball carrier if it exceeds $16/(3\sqrt3)$. Both are protected by the same 99% coverage event. The simulated design scan entails no selection on test outcomes.

At the constructed table the doubled error box, which covers the entire experimental interval on the coverage event, has minimum 3.95623. This gives at least 99% power against the example for both decisions. At 90% transmission the same guaranteed lower bound falls to 2.79559, insufficient for the ball claim. At 80% the nominal volume itself is below the ball ceiling. These power figures assume the stated means and bounded errors. A null leaves other extra coordinates possible.
