# Two branches, an explicit instrument and a failed shortcut

[Reader](halfturn.md) · [Proof](halfturn-proof.md) · [Literature and protocol](halfturn-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B halfturn.py
OPENBLAS_NUM_THREADS=1 python3 -B halfturn_plot.py
~~~

[Optimal designs](halfturn-data.csv) · [Arc quadrature](halfturn-grid.csv) · [Both branches](halfturn-curve.csv) · [Full search](halfturn-all.csv)

A first attempted argument eliminated the three-edge branch because three unit vectors adding to zero have pairwise real parts of inner products equal to minus one half. The imaginary parts need not vanish. Even the cube roots of unity in one complex coordinate show the flaw. The initial search over a projective qubit measurement on two edges did not test that assumption. At fixed even mass 0.95 the equilateral gain 0.256742 exceeds the two-edge maximum 0.254882. The corrected proof keeps the complete singular-value optimization, and the curve takes the larger of the two gains.

The two-edge search varies both remaining vertex angles and an arbitrary complex two-component projective basis, with seeds 232 and 349. The full search uses seeds 401 and 733, allows all three odd weights and takes the singular values of a weighted matrix directly. Both use SciPy differential evolution up to 500 or 600 iterations, with relative tolerance 1e-11. Blank mass denotes free variation over the allowed even population. The independent minima at free input and at the 51W input agree with the analytic values within 1e-8. The full search also finds the counterexample above.

For the two-edge winner, take the positive and negative subspaces of the difference of its two qubit rewards. Check the resulting dual against all three rewards, then form the paired effects by the equality conditions in step 1. Check positivity and completeness and integrate the observed probabilities independently with 4, 8, 16 and 32 Gauss nodes per decoder arc. The repeated-vertex control at even mass 0.5 reduces to a binary measurement. A complete phase measurement with six orientations is also half-turn covariant and attains the equilateral-branch score at the 51W input, consistent with the distinct polygon results.
