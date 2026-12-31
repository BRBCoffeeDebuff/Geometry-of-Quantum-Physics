# Numerical checks and one unconditional analogue test

[Reader](returnmodes.md) · [Proof](returnmodes-proof.md) · [Literature and protocol](returnmodes-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B returnmodes.py
OPENBLAS_NUM_THREADS=1 python3 -B returnmodes_plot.py
~~~

[216 rows](returnmodes-data.csv) · [Computation](returnmodes.py) · [Figure script](returnmodes_plot.py)

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 5806. Build the isometry from the positive square roots or independent complex QR, mask actual output components and pass them through the adjoint twice. Check against compressed operator products. Directly sort the four measured powers. The largest equality error on 102 boundary cases was below $2.0\times10^{-15}$. The maximum trace mismatch across 12 rotated controls was below $5.6\times10^{-17}$. Tolerance $10^{-10}$. A further 100 isometries vary dimension from two to nine. The mismatch control measures an ideal block with the calibration and the routing block in operation, giving zero calibration score and whole pairs every time. These are deterministic matrix and seeded stress checks, with no sampling claim about instruments. The left plot shows $\tau(E_1E_2)/\tau(E_1^2)$, summed first-return power and residual score.

**One preselected test without a cap.** Set $\ell=0.10$, giving $h=0.227211\ldots$. Randomly assign 2,000 independent pulses to each of two arms from a stable source. On the direct arm score one if the measured low pair sums to at most 0.08. Count invalid trials as zero. Require a simultaneous calibration bound 0.02 on the sum error so every success has true $L\le0.10$. On the reverse arm choose one mask uniformly, use coherent subtraction of one third of the input amplitude after the two returns and score three times its residual power fraction. Clip to $[0,4/3]$, the ideal range, and charge invalid trials $4/3$. The expectation before errors equals the mean score. Independently bound downward bias by 0.02 including inverse fidelity, reference drift, leakage into inaccessible modes, source drift and finite mask precision. Allocate 0.005 aggregate failure risk to these calibrations. Ordinary reciprocity alone need not implement an adjoint.

Let $p,d$ be the two sample means and $a=\sqrt{\log(400)/4000}<0.039$. Reject the linear lossless analogue with matched inputs if $h(p-a)>d+4a/3+0.02$. Two one-sided Hoeffding bounds plus calibration give total risk at most 0.01. For $p=0.90,d=0.03$ the sides are about 0.196 and 0.102. This is one proposed comparison, with no observed rates. An excess could indicate a nonlinear meter, a mismatch or an optical failure. The result does not reject quantum theory.
