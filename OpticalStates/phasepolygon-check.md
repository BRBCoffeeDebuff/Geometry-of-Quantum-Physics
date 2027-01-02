# Compare three sets of possible preparations

[Reader](phasepolygon.md) · [Proof](phasepolygon-proof.md) · [Registration](phasepolygon-protocol.md)

Use the [replay environment](README.md#replay) in OpticalStates.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B phasepolygon.py
OPENBLAS_NUM_THREADS=1 python3 -B phasepolygon_plot.py
~~~

[Coverage](phasepolygon-data.csv) · [Dual vertices](phasepolygon-vertices.csv)

The script checks the input directions against the generated tests. It compares tangent intersections with independent linear programs for 36 pairs of reference directions in each of two charts and three polygons. Worst support discrepancy is below $10^{-14}$ against $10^{-10}$ tolerance. Direct channel propagation checks the original and rounded mixed scores. No random sampling. Two tables and the figure replayed byte for byte.

The full-label control checks that mixtures with matching center can have total variation distance one in the record. Realizing the target from such a label uses the earlier [local construction](allangles-check.md). Twelve rather than 24 positivity constraints lose the geometric margin. This is a failed certificate, with no claim that twelve inputs can never suffice for some other test.
