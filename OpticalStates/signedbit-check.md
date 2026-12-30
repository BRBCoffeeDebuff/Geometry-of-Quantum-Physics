# Checking the whole spectrum against a direct rotation

[Reader](signedbit.md) · [Proof](signedbit-proof.md) · [Literature and protocol](signedbit-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B signedbit.py
OPENBLAS_NUM_THREADS=1 python3 -B signedbit_plot.py
~~~

The [independent rotation check](signedbit-tests.csv) exponentiates a real tridiagonal generator and interferes each column with its initial vector, with the appropriate final path phase for that block. A Jacobi evaluation agrees within $7.1\times10^{-14}$ against the registered $10^{-9}$ tolerance through twice-spin 60 and held-out 101 and 180. Four settings include two corners and an internal perturbation. The [finite certificate](signedbit-data.csv) uses different arithmetic. The [large-spin calculation](signedbit-legendre.csv) controls the untested tail. No random sampling enters these checks.

[Faults](signedbit-controls.csv) include phase reversal, an idle mixer, a fully idle branch including its reference phase and a common six-order shift. Flipping the signal phase alone exchanges the forward and backward pair answers. An idle mixer can give 100% on the target. Check it with independent path intensities, both orientations with phase references, and the control coherence and bit assignment with reference inputs. Calibration of the blank requires independent information. The comparison assumes this has been obtained.

For one prospective test with independent preparations, count every launch and assign missed controls to failure. Allow .001 transmission uncertainty, .002 radians per phase, nonnegative contrast at most one and .0005 absolute residual probability error including backgrounds and loss. Under $w\le.9$ the upper rate is $(1+.9(.751)+.1(.751)^2)/2+.0005=.86665005$. For $w=1$, contrast at least .998 and the same error budget, the rate is at least $(1+.998(.749)\cos(.006))/2-.0005$.

[Binomial calculation](signedbit-power.csv) gives the registered rule **at least 130,256 bright in 150,000**. Size below .02488 leaves .025 for joint calibration failure. Conditional power exceeds .99999. These are demanding assumed tolerances. With larger unaccounted loss, drift, uncertain path occupation or a different control law, the numbers do not apply. This would test membership in the specified sector under quantum assumptions. It would not separate this model from quantum mechanics.
