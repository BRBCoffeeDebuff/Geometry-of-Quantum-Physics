# Independent minimax and chord calculations

[Reader](crossing.md) · [Proof](crossing-proof.md) · [Protocol](crossing-protocol.md)

Run under the [pinned versions](README.md#replay) in OpticalStates.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B crossing.py
OPENBLAS_NUM_THREADS=1 python3 -B crossing_plot.py
~~~

[Grid comparisons](crossing-data.csv) · [Controls](crossing-controls.csv)

From each [50O interval](oneslot-check.md) the program constructs all cyclic quadruples on regular polygons of 4 to 48 vertices. It computes the chord weights from opposite triangle areas, checks the two intersection coordinates coincide and takes the largest gap. Independently a linear program fits an affine function with minimum uniform interval slack. The two values agree within $10^{-8}$ at all 24 grid and orientation choices. Two tables and the figure replayed byte for byte.

At four cardinal preparations the required slack is 0.1080033. Rotating this grid by 0.37 of a step gives zero, a failed search at the same resolution. At 48 points the unshifted grid gives 0.1128640 from indices 0,14,24,34. This is a lower bound for the continuum. The grids are deterministic, with no statistical meaning.

A channel preparing the fixed Bell state $(|00\rangle+|11\rangle)/\sqrt2$ has $XX=ZZ=1$ and forces $YY=-1$ throughout. A second, deliberately abstract control sets each interval to the singleton $\cos(3t)$. All diameters have midpoint zero while other chords disagree. This tests the selection logic without claiming such intervals are produced by a positive planar table.
