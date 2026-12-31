# Reconstruction without a symmetry ansatz

[Reader](trineforce.md) · [Proof](trineforce-proof.md) · [Screen](trineforce-protocol.md)

From OpticalStates using the [replay environment](README.md#replay)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B trineforce.py
OPENBLAS_NUM_THREADS=1 python3 -B trineforce_plot.py
~~~

[Recovered coefficients](trineforce-coeff.csv) · [Held-out axes](trineforce-data.csv) · [Near a forbidden answer](trineforce-zero.csv)

Fit no observed data. Instead solve the 96 equations for the 24 real coefficients in $(1,u_x,u_y)\otimes a\otimes b\otimes c$ using only the zero probabilities and slopes at four trines. Columns appear in array order, with a separate list of singular values in decreasing order. Rank 24, least singular value about 1.464. Four rotations are redundant in the analytic proof.

Independent propagation through the fixed Kraus matrices confirms all eight sign rates for one aligned control and 512 held-out configurations, seed 5009. Maximum absolute error below $4\times10^{-16}$ at tolerance $10^{-10}$. Both 15% alterations of the third coefficient give negative rates on one side of the zero. Dropping separate linearity allows the explicit perturbation in the proof, which preserves the measured singles and pairs. Three tables and a figure replayed byte for byte.

The single and pair laws are imposed throughout the proof. An exploratory calculation freeing these coefficients left three directions under the contact constraints. The physical meaning and feasibility of this larger space require a separate test.
