# 43W · Resolution, controls and a pair test

[Reader guide](raycost.md) · [Analysis](raycost-proof.md) · [Frozen choices](raycost-protocol.md)

Use the [pinned environment](README.md#replay) from the root.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/raycost.py
python3 -B OpticalStates/raycost_plot.py
~~~

No seed. The independent algorithms in [the script](raycost.py) share the specified preparation function. Neither uses the other's output to generate its observations.

## Predictions and checks

* [Sphere series](raycost-data.csv) uses Gauss–Legendre quadrature in height. For these axisymmetric programs only orders zero and one of the axial and complex transverse components are needed. The squared distance to a closest rigid response uses the singular values of the first moment matrix. The [figure](raycost.png) compares a twist with concentration.
* [Direct phase scans](raycost-scans.csv) rotate about each axis and Fourier transform all four entries of the resulting projector. Azimuthal symmetry removes one axis angle. At 64 nodes each for the cosines of axis tilt and orbit latitude, and 160 phases, discrepancies from a separate 192-node, degree-152 expansion are below $2\,10^{-12}$ in all frozen cases. Target $10^{-6}$. Held-out twist 2.3 costs 0.9912271. Scale 7 costs 0.2801122. A constant costs zero. Two angular points miss the $\pi$ twist and report the rigid value instead.
* [Exploratory offset control](raycost-offsets.csv) followed an unexpected agreement for the centered two-point scan at scale 7. Moving the origin by half a bin gives 0.07155 against 0.28011. The apparent success was specific to the phase grid. At 160 points the tested offsets agree to $2\,10^{-12}$. This is a diagnostic, with no additional significance test.
* [Resolution](raycost-resolution.csv) at scale 128 gives cost 0.00170 and gradient energy 0.0153 at eight nodes. They become 0.01903 and 2.00000 at 1024 nodes. The estimated total power was already within 0.000031 of one at eight nodes. Conservation alone would be a poor convergence check. These are deterministic integration errors. The limit follows from the proof.

## One fixed falsification test

Use two independent single-qubit preparations with known settings on a common meridian, heights $1/2$ and $-1/2$. The candidate response is pure, balanced and minimizes the cost. In conventional units of probability an antisymmetric projection on the pair has probability $(1-\operatorname{tr}P_1P_2)/2$. Direct evaluation in the singlet vector agrees with this formula in the [pair table](raycost-pairs.csv). The prediction is **1/8** for any isometry and **1/2** for the $\pi$ twist. Classical normalized Jones fields give intensity overlaps 0.75 and 0 with a matched analyzer. Counting projections additionally assumes a quantum measurement model.

Independently calibrate the two input polarizations, output purity, pair independence and the analyzer on identical, orthogonal and intermediate reference states. Bound preparation drift, imperfect indistinguishability, analyzer errors and missing outcomes together by 0.0375 absolute probability under either prediction. Use fresh pairs and score every attempt with a predetermined binary rule, including failures in that budget. For a single comparison reject the isometry toward this alternative at **15 or more antisymmetric outcomes out of 49**. [Worst-case binomial tails](raycost-sampling.csv) under independent trials give size below 0.00908 and miss below 0.00879, conditional on calibration. The other heights are held-out predictions. No claim is made for uncalibrated photon counters.

This is a necessary consequence of the minimum under the stated constraints. One pair cannot verify those constraints or prove global minimality. A violation rejects the combined preparation claim under calibration. Ordinary quantum mechanics predicts both rates for the respective programs. No experimental data were used.
