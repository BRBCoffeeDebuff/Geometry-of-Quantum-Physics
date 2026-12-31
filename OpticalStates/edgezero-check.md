# Reversal, aperture and a joint receiver

[Reader](edgezero.md) · [Proof](edgezero-proof.md) · [Literature and protocol](edgezero-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B edgezero.py
OPENBLAS_NUM_THREADS=1 python3 -B edgezero_plot.py
~~~

[Bounds and scores](edgezero-data.csv) · [Rank and roots](edgezero-checks.csv) · [A closing angle](edgezero-near.csv)

For each wrong list the code forms a polynomial directly from its roots and separately computes the normalized null vector of the evaluation matrix by singular value decomposition. It checks reversal, residual and alignment. The frequency affinity is calculated by grouping multinomial occupations. For $k=1,2,3,4$ the balanced pair measurements are tested on the actual tilted vectors. The Gram of the product amplitudes must agree with the occupation-state Gram to $10^{-8}$, establishing that the reported output table comes from an isometry on the occupied span. Binary likelihood comparison can improve on using only the assigned pair's outcome.

For the perpendicular two-line control [50X](signspace-proof.md) gives the exact error $(1-\sqrt{(1+\sqrt{1-h^2})/2})/2$. Indeed the direction Gram has imaginary off-diagonal $ih$. A real sign correlation $s$ gives squared fidelity $(1+\sqrt{(1-h^2)(1-s^2)})/2$ by the two-dimensional trace and determinant formula, maximal at zero. The code compares this with both bounds. A perturbation of all angles and prior weights is tested separately, including eight lines. The results include both signs of area and the one-path limit.

For four regular questions and $h=.6$, the floor is .003616 and the paired receiver error .025658. Moving one line to $10^{-4}$ radians from another lowers the computed floor to about $4.04\times10^{-11}$. This is a loss of sensitivity of the certificate. It alone cannot prove the actual error has fallen that far. The exact three-line control in [51A](tilted.md) shows why the distinct-line assumption matters.
