# Tests of the trine compression

[Overview](trinecut.md) · [Proof](trinecut-proof.md) · [Screen](trinecut-protocol.md)

Run from OpticalStates using the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B trinecut.py
OPENBLAS_NUM_THREADS=1 python3 -B trinecut_plot.py
~~~

[513 settings](trinecut-data.csv) combine 125 structured triples, 384 independent triples from seed 5003 and four rotated sharp hexagons. The code checks the rational Gram identity against the determinants of the effects, actual postprocessing of each trine symbol, positivity of the residual and normalization. The reconstructed effects agree with direct Kraus pullback within $2.3\cdot10^{-16}$ at tolerance $10^{-10}$. Replacing the trine by a symbol independent of the input fails at the [50B perpendicular configuration](allcuts-proof.md).

For [six additional settings](trinecut-lp.csv) an independent linear program searches over all conditional probabilities given the three symbols, scaled by the free classical mass. The residual must test positive on a polygon enclosing the unit disk. At 32, 64 and 128 sides it finds more than a sixteenth for each chosen setting. This is a sufficient check on regular cases. We do not require slack from this conservative test at a sharp hexagon. Two tables and a figure replayed byte for byte.

No count experiment can choose between this construction and the specified ideal channel by their final signs. The claimed cost is an optimum for the stated timing and access. It has no conversion to energy without a physical memory model.
