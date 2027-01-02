# Phase settings and the danger of reusing them

[Reader](phaseguard.md) · [Proof](phaseguard-proof.md) · [Literature and protocol](phaseguard-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B phaseguard.py
OPENBLAS_NUM_THREADS=1 python3 -B phaseguard_plot.py
~~~

[Mask construction](phaseguard-data.csv) checks exact integer sums and distinct residues for every size 3–256. Direct normalized complex Gram errors are below $2.0\times10^{-13}$ against $10^{-9}$. The [matrix tests](phaseguard-signs.csv) use coherent mixtures of signed coordinates and a general rotated detector, including 17 and 128 paths. The explicit independent phase average agrees with the diagonal channel within $1.2\times10^{-16}$. Reusing one setting at both ends gives a different average by 0.212 in total variation in the four-path example. This is a failed channel identity. It is not a fitted error bound.

[Extra waves](phaseguard-extra.csv) add a coherent symmetric square at weight .003, deliberately choosing frequencies that coincide modulo the mask length with the first input. The off-diagonal block norm remains between .006 and .017 in these examples. Direct propagation and mask-channel calculations agree within $6\times10^{-17}$. These matrix stresses test algebra, without requiring the chosen random readers to be nearly ideal. Seed 5302. [Input tilt](phaseguard-input.csv) and [detector reflection](phaseguard-fault.csv) independently check the two fault mechanisms.

In the 128-path fault example the input is uniform on the first half. After dephasing, each initial coordinate has $m/2$ wrong-group entries with amplitude magnitude $2/m$, giving $2/m$ probability of the second group. A matched ideal reader would give zero. The uncorrected reflection gives one.

[Prospective comparison](phaseguard-power.csv). Use the specified defective reader, the same input across trials and independent masks controlled separately from preparation. Calibrate mask phase differences, settings law, reader repeatability and input intensity with a combined absolute rate error at most .005. Keep every launch and count missed outputs against the event of a registered second-group result. At least **55 in 2,000** rejects the corrected prediction at conditional size below .0222, leaving .025 for calibration. Power exceeds .999 at the uncorrected rate of at least .995. This tests a proposed optical correction. It cannot verify the surface budget or establish a departure from ordinary optics.
