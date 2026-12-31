# Tests of a trusted-input assumption

[Reader](turnprogram.md) · [Proof](turnprogram-proof.md) · [Literature and protocol](turnprogram-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B turnprogram.py
OPENBLAS_NUM_THREADS=1 python3 -B turnprogram_plot.py
~~~

[Thirty-two mean readings](turnprogram-settings.csv) · [Overlapping marks](turnprogram-data.csv) · [Noise](turnprogram-noise.csv) · [Leaked input labels](turnprogram-labels.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54005. Keep [54B code](tworeadings.py) present.

* Generate receiver density matrices from Kraus operators and evaluate all readers. Independently pull back each reader to the qubit. Check each overlap and compare ideal predictions with the original three-coordinate simulator to $10^{-10}$. The ordinary no-mark comparator gives $g=0.75$. The conditional implementation gives $g=D=1$.
* Use flag amplitudes $(\cos r,\sin r)$ and $(\sin r,\cos r)$ for $0\le r\le\pi/4$. Directly checking the trace norms gives $D=\cos2r$. The probability of selecting the wrong branch is $\sin^2r$ and only the second choice of $b$ is affected, yielding $g=1-\sin^2(r)/2$. Check 201 points. This curve does not saturate the conservative lower bound except at the ideal endpoint.
* Test unsharp readers, channels with a private environment and combinations in dimensions 4, 5 and 9, along with the control omitting the mark. Explicitly compute the operator product on the common dilation. All 60 rows satisfy the witness bound to $10^{-9}$. The six-symbol variant agrees on all 32 means but violates the premise on inputs.

The exact two-reader reduction uses the subset $(b,j)=(0,0),(1,1)$ of the same table. In each four-row group at fixed history and reader, subtract the negative-axis reading from the positive-axis reading and divide by two to recover the two planar coefficients. The dot products for the two histories are 0 and $-1/2$. This is a secondary identity on the same data, with no additional statistical claim.

## Prospective precision

Use a trusted, heralded path qubit with calibrated relative angle, independent of the earlier control after compensating for that turn. Withhold preparation choices from the encoder. Randomize the four later readers after transmission. On each accepted **preparation** trial record $Y=+1$ or $-1$ for exclusive ports, zero for neither or both, retaining all launches following the independent herald. Verify the two-dimensional input, unwanted extra excitations, losses, timing and readout calibration independently. This is a conditional channel test. A bright carrier or an untrusted herald leaking settings fails the input premise. No actual apparatus has been certified here.

For one fixed score use $2^{24}$ independent launches. The per-trial score lies in $[-2,2]$. Use a protected mean score bias 0.0005 and subtract $\sqrt{8\log(100)/2^{24}}+0.0005<0.001982$ from the observed mean for a 99% one-sided lower limit $g_L$. For example, the budget could accommodate average input trace distance 0.00005 (cost at most 0.0002), mean signed readout bias 0.0001 uniformly per setting (cost 0.0002) and 0.0001 other score error. Calibration confidence must be added separately if these are estimates. Reject $D\le0.90$ only when $1-16(1-g_L)>0.90$. The ideal alternative gives a protected lower bound above 0.936 with at least 99% probability even allowing adverse bias. One percent uniform loss already reduces the score of the ideal apparatus to 0.99, too low to certify this threshold by the bound. A null does not show that no record exists. The [eight-mean comparison](paritymark-check.md) is less demanding but tests a different premise.
