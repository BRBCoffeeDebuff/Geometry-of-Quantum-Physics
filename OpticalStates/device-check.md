# 36B · What the two orders reveal

[Explanation](device.md) · [Mathematical argument](device-proof.md) · [Protocol](device-protocol.md) · [Replay](README.md#replay)

## Two failed shortcuts

**Positivity on every separate input.** Transposition takes density matrices to density matrices. The partial transpose of the pair $\sqrt p|00\rangle+\sqrt{1-p}|11\rangle$ has expectation $-\sqrt{p(1-p)}$ on $(|01\rangle-|10\rangle)/\sqrt2$. At $p=.75$ this gives [−.43301](device-transpose.csv). Transposition cannot act by that extension. This argument tests a proposed extension, since an isolated map alone does not specify its action on correlated inputs.

**Checking the untouched marginal.** Try a nonlinear device acting on the first member of an arbitrary two-level pair by a local diagonal unitary with relative phase
$$
 \theta=\pi(1-\mathrm{Tr}\rho_A^2)/(1-.75^2-.25^2).
$$
Here $\rho_A$ is the reduced input. The joint action for a given input is unitary and leaves the remote marginal unchanged. Every pure single input passes unchanged. For the above pair the local marginal is diagonal with purity .625 so the device reverses the sign, preserving both marginals. Independent balanced analyzers read in the $(|0\rangle\pm|1\rangle)/\sqrt2$ basis. With the device first the probability of two pluses is $(\sqrt{.75}-\sqrt{.25})^2/4=.033494$. In the identity comparison it is $(\sqrt{.75}+\sqrt{.25})^2/4=.466506$.

Read the other arm first and apply the rule to each conditional input. Both are pure. The output is now the identity comparison, including the correlations. Both individual plus rates in **every** row of the [joint table](device-data.csv) are .5. There are no missing events in the ideal two-level simulation. This is a counterexample to a marginal-only argument. The rule is incomplete as a relativistic theory. Dependence on resolving a mixture can cause signalling in other experiments. For instance rotating the common input basis can put coherence in the local reduced state, so the local phase can change even the local histogram relative to a branchwise treatment. That failure must be reported for such a model. There is no claim that the nonlinear variant is globally nonsignalling.

## Proposed experiment

Use the calibrated pair with $p=.75$, one two-level system at each location, and an isolated device calibrated on pure states including phase superpositions. A dual-rail realization would use one excitation per site and labels 0 and 1 for its two paths. In a single-rail realization an external phase reference is needed. Read the reference later than the device for the primary trial. Record both signs, extra detections, no response, settings, time tags and actual ordering on every trigger. Use a fixed gate and independent calibrations of source coherence, phase drift, efficiencies, background, dead time, coincidence assignment, timing and preparation error. Do not renormalize by coincidences.

At a fraction of joint pluses above .25 reject the specified nonlinear reversal, otherwise reject the calibrated identity as a binary comparison. With independent launches and .002 adverse absolute bias per law, [51 launches](device-test.csv) suffice by the one-sided Hoeffding bound $\exp[-2L(.21650635-.002)^2]$ at .01 directional risk. The tolerance is an aggressive calibration assumption. Recompute with measured intervals before any real test. A failure could be phase error, source drift or device memory. An equal-arm rate on its own is inconclusive. Other settings and the reverse order are exploratory. Check for setting dependence in local unconditional outcome and timing histograms, including missing records, before interpreting any correlations. The model predicts ideal integrated rates only. No experimental data, physical clock model or claimed Bell-local mechanism is supplied.

## Independent checks

[Code](device.py) evolves matrix columns and compares them with the two-path formula. It constructs an ordinary beam-splitter loss instrument by exponentiating the exchange generator at each total occupation. For transmission $T$ and lost number $l$ it independently compares the reconstructed branch on a mixed complex input with the binomial coefficients $\sqrt{\binom nl (1-T)^l T^{n-l}}$ from $|n\rangle$ to $|n-l\rangle$. All branches sum to unit probability. The full reference marginal is verified separately. [Branch checks](device-branches.csv) to $10^{-9}$ cover $T=.5,.73$, geometric weights $p_n=(1-x)x^n$ at $x=.5$ and held-out .37 and dimensions 2, 4, 8 and 12.

[Cutoff table](device-cutoff.csv) separates the discarded probability $x^d$ from the pure pair trace distance $x^{d/2}$ and the inverse weight on the retained block. [High-level reversals](device-flip.csv) compare direct eigenvalues to the pure-column formula, with the missing-level control. An initial array/list conjugation error in the distance check was corrected before replaying the entire script. No random sampling, fitted parameters or experimental trials enter these tables.
