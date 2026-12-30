# Exact phase matching, numerical search and removal tests

[Reader](pairplates.md) · [Proof](pairplates-proof.md) · [Literature and protocol](pairplates-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pairplates.py
OPENBLAS_NUM_THREADS=1 python3 -B pairplates_plot.py
~~~

[Plate phases in radians](pairplates-data.csv) · [Held-out probes](pairplates-probes.csv) · [Layer controls](pairplates-controls.csv) · [Phase drift](pairplates-offsets.csv) · [All fits](pairplates-search.csv) · [Saved two-layer candidate](pairplates-two.csv)

The [circuit script](pairplates.py) constructs six-by-six lifts, independently propagates 41 random symmetric tensors as three-by-three matrices and checks the target complex amplitude for each. Seed 5208. The complete isometry differs by less than $10^{-14}$ in double precision. The split probability near $4\times10^{-31}$ is numerical residue. Removing just the nonlinear shift at the first, middle or last plate gives whole-correct scores about 0.310, 0.626 and 0.269 respectively with other parameters held fixed. Setting every nonlinear shift to zero leaves 0.422. The phase scan changes only the repeated wave-mode-zero phase on the middle plate.

The [two-layer search](pairplates_search.py) uses three passive three-mode mixers with three complex plane rotations each, two independent triples of self-Kerr phases and a relative input delay. Least squares minimizes the norm outside the three correct Fourier outputs, including incorrect whole deliveries. Each entry of the search table is one optimizer start with analytic derivatives, cap 450 evaluations. No result reached $10^{-7}$. The best residual was 0.00207954. Its squared value divided by three is the average Fourier failure. Saved controls are re-evaluated directly, correcting immaterial output phases. The largest remaining isometry error is about 0.000916. This local search is not a lower bound.

**Replay issue retained.** The first comparison of repeated runs failed on diagnostic columns. Trial 20 had nearly null Jacobian singular values at different roundoff levels, and trial 38 stopped after 53 or 54 evaluations with the same objective. Archive residuals to eight decimal places and a separate pass flag evaluated before rounding. The saved optical candidate is fixed to avoid accidental changes among equal fits. The analytic claims do not depend on the fits.

**Instrument.** The three-stage device is a candidate alternative in the [52G test](phasewall-check.md). Compare all raw occupation patterns and keep missing launches. To isolate the tiny difference between the ideal construction and the one particular shorter fit, even a perfect laboratory would need about 2.08 million independent Fourier probes for a 95% chance of at least one failure at probability $1.44\times10^{-6}$. A single failure would have no such meaning without sub-part-per-million control of all other errors. This comparison cannot reject two-stage devices as a class. The much larger differences obtained by removing a stage are calibration tests of a specified circuit.
