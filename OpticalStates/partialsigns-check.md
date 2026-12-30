# All signs, erasures and numerical enclosures

[Reader](partialsigns.md) · [Criterion](partialsigns-proof.md) · [Protocol](partialsigns-protocol.md)

Run from OpticalStates in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B partialsigns.py
OPENBLAS_NUM_THREADS=1 python3 -B partialsigns_plot.py
~~~

[864 effect comparisons](partialsigns-events.csv) sum all consistent complete Kraus effects times the known mask probability and compare every component with the category model. Eight efficiencies, the two measured axes and two additional angles per efficiency from seed 4924 cover all 27 patterns including the blank. The tolerance is $10^{-10}$.

For each disk constraint approximate the first quadrant by $m$ equal chord segments. For each midpoint angle $\theta$ constrain $z_{ij}\cos\theta+z_{ji}\sin\theta\le p_{ij}\cos(\pi/(4m))$. This gives an inscribed polygon. Scaling the $z$ entries up by $\sec(\pi/(4m))$ gives the circumscribed relaxation. Since the row targets are linear in visibility, the same scaling bounds the outer optimum, capped at one. The zero-efficiency control originally produced an unbounded linear program when the physical upper bound on visibility was omitted. The explicit $0\le V\le1$ constraint repairs that degenerate case.

[Refinement](partialsigns-refine.csv) uses 8, 32, 128 and 512 segments per quadrant. At .90 efficiency the final numerical bracket is .9232112 to .9232124. At full registration the [49W exact value](splitvote-proof.md) lies inside the bracket. The [101-point scan](partialsigns-data.csv) uses 64 segments. Feasibility residuals are checked within $10^{-8}$ and the optimizer uses $10^{-10}$ primal and dual tolerances. These are floating enclosures subject to solver error. The proof of the .90 separation uses neither solver nor rounding of the numerical threshold. Three tables and a figure reproduced byte for byte.

This result motivates a separate test that weights every record. No experimental samples were used to select the efficiencies or coefficients.
