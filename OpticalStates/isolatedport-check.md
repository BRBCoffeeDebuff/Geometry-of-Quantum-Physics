# Detector differences and a late splitter

[Reader](isolatedport.md) · [Proof](isolatedport-proof.md) · [Literature and protocol](isolatedport-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B isolatedport.py
OPENBLAS_NUM_THREADS=1 python3 -B isolatedport_plot.py
~~~

[Phase freedoms](isolatedport-phases.csv). A matrix contains one row per determinant-preserving phase tuple and one column per detector and phase. Its nullity counts changes to the separate detector functions preserving their sum on this frame. Numerical ranks match direct counts of distinct restricted Fourier characters. For 3, 4 and 7 paths the entire freedom consists of constant offsets summing to zero. For 2 paths and 9 settings there are 9 freedoms rather than 1. These deterministic meshes are checks on the exact phase argument.

[Tilt and bias](isolatedport-data.csv) uses seed 5309. Assign half of a total offset to each of two calibration ports and place the remaining error in a coherent input tilt with a random transverse direction. Compute the two calibration readings directly, test an independent output mixer fixing the first port, and use the eigenbasis of the difference of normalized projectors for the variation comparison. With zero offsets the tight value was recovered within $3.1\times10^{-16}$ against $10^{-9}$ including seven paths. Tilt error .01 can produce a .10 probability difference. Exact isolation was imposed in this example.

[Broken controls](isolatedport-controls.csv). Directly rotate the last pair of a real three-path input. The normalized fourth-power rule has first probability $.49/(.49+.09)$ before the late split and $.49/(.49+.045)$ afterward. It violates isolation. The unnormalized fourth power fails exhaustiveness. A fixed .2 bias to port one preserves isolation and fails the second calibration.

[Prospective single test](isolatedport-power.csv). For 5,000 independent launches per setting, randomly interleave a bypass and an equal late split of the last two paths. Compare unconditional first labels including lost or invalid launches in the denominator. Independently calibrate first-row stability, source, switching, stray coupling, timing, loss and discrimination to .005 combined absolute rate error on each setting with .025 joint failure probability. Log all other outputs and missed records.

Reject unchanged first rate if the split setting has **at least 186 more first labels**. Hoeffding gives conditional size at most $\exp[-5000(186/5000-.010)^2]<.02475$. Together with calibration the size is below .05. Binomial convolution gives power above .99989 for the normalized fourth-power alternative with adverse bias. A failure tests the isolated-port hypothesis and the apparatus controls jointly. A null result establishes neither exhaustiveness nor isolation at untested settings. No such experimental records were used.
