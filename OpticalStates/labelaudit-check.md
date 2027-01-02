# 59K · Checking an audit that uses only labels

[Reader](labelaudit.md) · [Proof](labelaudit-proof.md) · [Literature and protocol](labelaudit-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B labelaudit.py
OPENBLAS_NUM_THREADS=1 python3 -B labelaudit_plot.py
~~~

[1,899 attainable settings](labelaudit-data.csv) · [256 mixed tests](labelaudit-mixed.csv) · [Code](labelaudit.py) · [Figure](labelaudit_plot.py)

The construction directly adjusts minor phases and recombines the result with a Helmert transform. Its fidelity and price identities agree to within $7\times10^{-16}$ at tolerance $10^{-9}$. A second deterministic family uses seven reports and complex two-column amplitudes per report. A fixed label rule reads the report index without optimizing the prediction. No lower-bound or feasibility failure appeared. Counts here are computations with no random seed. At zero named mass the accuracy column is an unused input parameter. The numerical optima are supported by the analytic construction, including intermediate fidelities, with no extrapolation from the grid.

### A test without repeated reports

Use equal three-path inputs. Train or specify the decoder on separate data and freeze it. Delay the wave until the report is sealed. Choose a path measurement for a named report and full recombination otherwise. A separate random arm of the study can always recombine, to check feasibility. Verify path contrast, relative phases, routing, delay loss, detector cross-talk and source contamination on independent controls. Count all launches. Bound dark, missing or ambiguous events with full-range uncertainty.

A half-rate declaration with 99% success on each kind of report predicts $a=0.5$, $e_A=e_U=0.005$. At 100,000 independent audit launches, each of a lower limit on $a$ and an upper limit on $e_A$ has one-sided Hoeffding allowance 0.00430 at joint 95% coverage. With at most 0.003 independent total systematic error per rate, use $T(\hat a-0.00730)-2(\hat e_A+0.00730)$ as the prespecified conservative floor. At the target rates this exceeds 0.303. Reject the hypothesis $Q\le0.30$ if this lower limit exceeds 0.30. Use the intact score and full recombination as diagnostics in this design. Incorporate extra tests into the error budget if confirmatory. The calculation excludes one class of estimates under standard wave readout. It makes no claim about an absolute quantum of action.
