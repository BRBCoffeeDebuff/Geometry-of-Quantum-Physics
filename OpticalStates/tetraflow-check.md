# From edge constraints to an entangled sequence

[Reader](tetraflow.md) · [Proof](tetraflow-proof.md) · [Literature and protocol](tetraflow-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B tetraflow.py
OPENBLAS_NUM_THREADS=1 python3 -B tetraflow_plot.py
~~~

[Repeated transfer](tetraflow-data.csv) · [All amplitudes](tetraflow-entries.csv) · [Rank and cycle scan](tetraflow-ranks.csv) · [Phase intervention](tetraflow-controls.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54017. The previous implementation is imported only to calculate the three-mode comparator.

Directly verify all six pair reductions of the symmetric state, the incoming and outgoing energy of every amplitude, both reference marginals at every edge and the full local Gram tests. Independently draw a joint complex input entangled with a dimension-three reference. Keep all earlier outputs while transferring one coordinate at a time. At lengths 1, 2, 3, 4, 7 and 9 the whole output agrees with the input times the initial reserve to $10^{-9}$ or better. A scalar relaxation with the forbidden rank-one edges removed eliminates the remaining nine-label solution. Widths through eight include all patterns with singleton ends. Larger widths only test doubled interiors. The graph incidence matrix has zero nullity with two shifts and positive nullity from $K=4$ with vacuum, one and two photons. Only the graph constraint is tested for the extra energy.

### A check invisible to the total number counter

Place the [54P](levelcycle.md) and 54Q circuits in the same calibrated three-mode space with an empty third input to 54Q. A half-turn on a mode of occupation probability $u$ gives joint target amplitude $1-2u$ with each circuit's fixed inverse. Include a failure flag for anything outside its range. At the third mode the predicted success probabilities are $64/81$ and one, a difference of $17/81$. Their field number totals are identical. These calculations are independent of the choice of verification basis for the paired labels but require a fixed mode convention. An unannounced rotation of the modes can spoil this comparison.

Predeclare that single difference. Use 4,096 independent timed launches per circuit with separate calibrations for input preparation, level weights, phase shift, mode leakage, reserve comparison, receipt errors and loss. Keep missed heralded launches as failures. With absolute bias per rate at most 0.01 independently supported, reject this pair of implementations if the difference differs from $17/81$ by more than $2(0.01+\sqrt{\log(400)/(2\cdot4096)})<0.075$. Conditional false rejection is at most 1%. The first two mode tests are numerical diagnostics. A null challenges the optical assignments. There is no difference from conventional quantum predictions.
