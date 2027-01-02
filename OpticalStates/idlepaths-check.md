# Products, small circles and an additional interference assumption

[Reader](idlepaths.md) · [Proof](idlepaths-proof.md) · [Literature and protocol](idlepaths-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B idlepaths.py
OPENBLAS_NUM_THREADS=1 python3 -B idlepaths_plot.py
~~~

[Direct orbit](idlepaths-orbit.csv). Seed 5306. Form full tensor arrays of unit columns up to degree five. Compare their complex Gram matrices with powers of the original Gram entries. The largest error was below $1.4\times10^{-15}$. Summing squared moduli over all but the first factor agreed with the independently computed power of the all-aligned overlap within $8\times10^{-16}$, including the seven-path degree-five holdout. This is a conventional quantum realization on the given product inputs. It supplies no evidence of that internal structure in a real source.

[Latitude check](idlepaths-data.csv). Numerical quadrature for a selected mode and discrete Gram quadratic forms on polygons up to 65 points agreed within $10^{-16}$ on the finest mesh against $10^{-9}$. For $t=.15$, degree 1.5 and charge zero, the mode at 2 has coefficient about $-.002266$. A triangle gives positive .1011 in that slot. The 65-point calculation obtains the negative sign. For degree two, charge four the negative mode at $-1$ is already about $-.1160$. Analytic signs use arbitrarily small circles. The [two-path and missing-label table](idlepaths-controls.csv) tests the scalar argument separately.

### A proposed comparison with an external control

[Reference predictions](idlepaths-reference.csv). Give a separate binary control two branches carrying the **complete** input and the complete output after a real balanced mixer, with equal weights. Recombine the branches and use the ordinary control readout. Its dark rate is $(1-2^{-h/2})/2$. The $r=1,s=0$ and $r=2,s=1$ examples have equal phase charge one and predict .146447 and .323223. The balanced path rate alone is .5 in both. This readout goes beyond the ranked path reader. It assumes a coherent control of the entire representation and the usual squared amplitude calibration on the control.

[Binomial comparison](idlepaths-power.csv). Use 1,000 independent stationary launches. Calibrate branch coherence, rotation, reference phase, loss and readout independently to within .005 total absolute rate error at joint failure probability .025. Count all unresolved results as dark. At least 175 dark rejects the single wave with conditional size below .02255 and power above .99999 for the opposing degree-three model. The printed power rounds to one. This is one proposed test of the enlarged model. An implementation using only ordinary mixers and path labels has not been shown to supply the extra control.
