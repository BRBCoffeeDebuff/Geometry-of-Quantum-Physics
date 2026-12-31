# Independent channel check

[Reader](trineface.md) · [Proof](trineface-proof.md) · [Registration](trineface-protocol.md)

From OpticalStates with the [pinned versions](README.md#replay)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B trineface.py
OPENBLAS_NUM_THREADS=1 python3 -B trineface_plot.py
~~~

[Direct probabilities](trineface-data.csv) · [Negative controls](trineface-controls.csv) · [Cross sections](trineface-axes.csv)

The code diagonalizes the two-by-two coefficient matrix to build Kraus operators. It compares direct matrix propagation to the three scalar amplitudes at 15 parameter choices, each with 48 fresh input and dial combinations, seed 5011. Both score endpoints and complex coherences at the allowed radius are included. Probability discrepancies stay below $6\times10^{-16}$, tolerance $10^{-10}$. Normalization of the operators is checked separately.

Moving $10^{-5}$ outside either score endpoint or taking $z=1.0001\,\mathrm i$ at $C=1/2$ gives negative probabilities in the specified witness tests. Three tables and the figure replayed byte for byte. The previous rank certificate is required for exhaustiveness. The independently simulated examples establish no such fact by themselves.
