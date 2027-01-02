# Reproducing the gap

[Reader](zeropair.md) · [Proof](zeropair-proof.md) · [Registration](zeropair-protocol.md)

Run under the [pinned versions](README.md#replay) in OpticalStates.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B zeropair.py
OPENBLAS_NUM_THREADS=1 python3 -B zeropair_plot.py
~~~

[Summary](zeropair-data.csv) · [Quantum spectra](zeropair-spectrum.csv) · [Choi mixture](zeropair-states.csv) · [Raw angle searches](zeropair-search.csv) · [Repeated axes](zeropair-axes.csv)

The code checks the rational sign bracket, forms the quantum score operator by direct complex products and diagonalizes it at 102 slopes. It checks the Choi mixture, marginal and scores independently. Omitting the nonsymmetric state would miss the crossing. An independent search works in Cartesian vectors and optimizes the two free raw angles with seeds 5012–5015. The resulting contrast agrees to $10^{-5}$. A separate 512-point random check with seed 5050 verifies the sign means, pair products and normalization. Formula tolerance $10^{-9}$. The deliberately inflated contrast by 0.001 gives a negative record of about $-0.0002634$. Five tables and the plot replayed byte for byte.

The curve labeled quantum scale in the axes table only rescales the planar tensor to that contrast. The quantum optimizer is the separate Choi mixture. These calculations are deterministic or numerical checks, with no measured signals or sampled detector trials.
