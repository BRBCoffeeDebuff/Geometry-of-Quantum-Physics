# Reproducing the independent-pair test

[Reader](twopulse.md) · [Proof](twopulse-proof.md) · [Literature and protocol](twopulse-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twopulse.py
OPENBLAS_NUM_THREADS=1 python3 -B twopulse_plot.py
~~~

Requires the [53P integer table](gateclock-target.csv). To check the stored certificates without running the search, use **python3 -B twopulse_exact.py**. [Bounds and partitions](twopulse-data.csv) give exclusive block endpoints, counting from zero. For example width four uses 0–2, 3–6 and 7–8. The initial overlap relaxation exceeds the achieved purity by about .00001022 at width four and .00000146 at width six. Both gaps close exactly using the added inequalities. [Other weight tests](twopulse-others.csv) agree numerically for uniform weights, a central peak and a spectrum with a hole. These exploratory checks do not certify the general formula.

The [simulation](twopulse.py) uses the two possible exchange amplitudes for every pair of components, separate from the overlap optimization. [Drive test](twopulse-reuse.csv) assembles the full two-pulse tensor with distinct or common energy tags. A 32-phase classical randomization of the **time origins of the photon states** reproduces both joint density matrices to $10^{-10}$. This should be distinguished from coherent classical fields. For two unit classical beams with independent uniform global phase and internal overlap $b$, balanced outputs have intensities $1\pm\Re(e^{i\theta}b)$. Their averaged product is $1-|b|^2/2\ge1/2$ in units of the distinguishable product. This is a continuous-power comparator. The photon splitter assumes bosonic exchange and photon counting.

### A single prospective threshold

Freeze the width-two test for independent sources. The coincidence floor is .03079727. The ideal identical pure target has zero. At total variation error $\eta$ in a single spectrum, a fixed choice of internal Gram states changes purity by at most $2\eta$, since the squared-overlap function on two independent frequency draws is in $[0,1]$. At an empty bin add a fresh orthogonal direction. Thus the coincidence floor falls by at most $\eta$. For unequal inputs apply the overlap bound in the proof. Trace distance $\delta$ from a product of the two marginals can further lower the rate by at most $\delta$.

Require a combined absolute allowance .005, for example .001 spectral error, .001 pair-correlation error and .003 instrument and source error, with separate calibration. Verify occupation, background, efficiency, path and polarization matching, pair synchronization, multiphoton contamination, dark events, recovery and the coincidence window. Record blank launches and single and double reports separately. For ideal two-photon input and ideal number resolution the only output occupations are $(1,1)$ with the given rate and $(2,0),(0,2)$ each with half its complement. No postselection. With total bias covered, 22,000 independent launches and a prechosen threshold .0154 give each one-sided Hoeffding error below .01 using a .0103 margin. A lower rate rejects the conjunction of assumptions for the width-two model. A high rate can reflect mismatch alone. The reused-drive example shows why single-copy calibrations cannot supply the correlation bound. Hardware feasibility of those budgets remains open.
