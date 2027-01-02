# A fixed-setting test and its sensitivity to imbalance

[Reader](fixedthree.md) · [Proof](fixedthree-proof.md) · [Literature and protocol](fixedthree-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fixedthree.py
OPENBLAS_NUM_THREADS=1 python3 -B fixedthree_plot.py
~~~

[Code](fixedthree.py) · [Transfer simulator](onecurve.py) · [Figure](fixedthree_plot.py) · [1,188 rows](fixedthree-data.csv)

* Seed 55613. Grid rows show the exact grid minimum and its rounded-response lower bound. Shift rows show the outward bounds in both directions. Integer assertions, independent of the printed decimal precision, cover all $n=2,\ldots,1023$. The largest shifted bound is below 0.893. The normal comparison supplies the rest.
* Starting at vacuum, repeatedly create an excitation in the normalized three-way superposition. Check each squared amplitude against a binomial draw followed by a conditional binomial division. Compare the full binary record probabilities against the quadratic expression at tolerance $10^{-8}$ for 12 sizes through 137, including 15 random curves per size, parity, loss, a threshold and response only at one. Compare a deliberate half-quarter-quarter split with exact thirds, retaining the same threshold $3n/8$ in each comparison. One active reader with the others disabled evades the equal split with error $(2/3)^n$.
* Propagate 64 coherent sources through random isometries with both direct creation and the separately checked [rotation matrix](onecurve.py). Compare against a phase-averaged version of each source, using its own rates. The optics rows give $e,p_1,B,D,F$ with $B,D$ from the coherent source, then the guaranteed mixed and coherent fidelities for the respective preparations. A phase reversal exchanges bright and dark exactly. Precision rows are a sensitivity curve holding $B-D=0.995$ fixed. Grid points and channel samples are mathematical checks, not independent physical gates.

## One prospective decision

Choose the number-mixture version before observing data. Randomly assign independent launches until 100,000 per arm. Record all three bits or both bits per gate, including misses and overlaps. A one-photon input with quiet efficiency 0.999 gives $e=0.001$. A phase shift with $\cos\phi=0.995/0.999$ gives $B-D=0.995$. For a balanced continuous wave and independent identical readers the error is at least $5/8$ under the [equal-input assumptions](continuousports-proof.md).

Use one-sided risks $1/300$ each for the two means and a simultaneous calibration envelope. With $r=\sqrt{\log(300)/(2M)}$ and illustrative independent bias budgets 0.0005 each, set $e_U=\hat e+4r+0.0005$, $s_L=\widehat{B-D}-2r-0.0005$. Use the prespecified mixed bound only if $e_U<1/6$. Reject $F\le1/2$ only if that bound exceeds $1/2$. At the example means it yields 0.8600. The same precision gives a vacuous bound without phase averaging, and even ten million gates per arm give only 0.3586 in this conservative example.

Calibrate balance, gate timing, residual phase, loss, dark reports and reader matching independently. A small splitter angle error alone does **not** justify the score budget, by the high-number counterexample. A physical test would need a tail control or another proof before using this decision. No such calibration or data are claimed.
