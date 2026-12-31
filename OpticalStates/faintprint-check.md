# A supporting bound and direct amplitude recovery

[Reader](faintprint.md) · [Proof](faintprint-proof.md) · [Literature and protocol](faintprint-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B faintprint.py
OPENBLAS_NUM_THREADS=1 python3 -B faintprint_plot.py
~~~

[Overlap sweep](faintprint-data.csv) · [Clock scan](faintprint-clock.csv) · [Reduced directions](faintprint-directions.csv). Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. Deterministic. Rebuild the original tensors through [54R](numberprint.py), check simultaneous reduction, then extract the weights without imposing their analytic values.

An undamped iteration can land at the antipode of a point and made a zero-overlap derivative singular. The implemented update adds a damped tangent direction and renormalizes. No convergence assumption is needed for the reported accuracy. Concavity gives the upper bound $g(n)+\|\nabla g(n)\|-\nabla g(n)\cdot n$ on the optimum amplitude. The stopping gap is below $10^{-12}$ in double precision. Independently build the entire screen-coupled wave and a candidate common purification. Align amplitudes using singular vectors within each allowed energy. Trace the extra environment and compute the actual squared projection onto the target. It agrees with the squared supporting bound within $10^{-8}$ on all 176 settings including held-out overlaps. These are floating-point checks, not interval arithmetic. The weak-mark coefficient agrees within $10^{-6}$ at $c=0.9999999$.

At $c=0.5$ for 54Q, the original inverse gives 0.777778, the optimal reader 0.783120, the wrong squared-fidelity mean 0.792657 and the disclosed-switch upper bound 0.801319. The last two cannot be substituted as predictions. The 54P and 54Q surfaces give identical optimal curves despite different optical-mode responses. A full controlled $2\pi$ turn with uncorrected sign gives $1/9$ compared with one after sign correction. No distinct external record is then present.

### Possible partial-record experiment

Prepare the [54Q circuit](tetraflow-check.md) and compare an unmarked input with a controlled $2\pi/3$ turn on an independent two-level pointer, giving $c=1/2$. The pointer can use degenerate internal states and a calibrated interaction. Independently verify the two conditional states, overlap and relative phase, absence of mode-dependent coupling, loss, timing jitter and absence of coherent pointer access. Equal-prior pointer discrimination has accuracy about 93.30%. Calibration of distinguishability alone cannot replace the coherence and disturbance checks. If timing jitter is present with an unobserved random rotation angle and no other disturbance, average the **complex** overlap before optimizing the reader, as follows by tracing out the pointer. Do not average separately optimized fidelities unless the angle is disclosed.

On a held-out 8,192 independent marked launches use a reader fixed in advance on calibration data. Retain missed and failed trials. Reject the pure binary mark plus specified source model if the joint success exceeds $0.783121+0.01+\sqrt{\log(100)/(2\cdot8192)}<0.811$, with total bias independently bounded by 0.01. The conditional false rejection probability is at most 1%. The intact target is one. This design cannot resolve the small gap between the optimized and old readers reliably. A null alone cannot establish that a surface was marked. No claim about gravity or deviations from conventional quantum mechanics follows.
