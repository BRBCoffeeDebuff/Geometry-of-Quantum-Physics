# 37G · A comparison for two matched energy meters

[Picture](ports.md) · [Proof](ports-proof.md) · [Frozen design](ports-protocol.md) · [Solver](ports.py) · [Plot](ports_plot.py)

## Primary measurement

Use two equal-frequency modes of known polarization and timing. Independently randomize both phases. Interleave equal numbers of launches at mean occupations $(.5,.5)$ and $(.25,.1875)$ incident on the apparatus. The reference energy per excitation is $b\omega$ joules. Keep the physical input labels fixed and hide the control choice from the readout. Calibrate the two power fractions, absolute incident flux, energy response, external gates, leakage and recovery separately. Reset between launches. Log both raw energies per gate, including blanks and joint signals. Keep failures, saturation, gates without a record and readings outside the .2 windows as flags. Measure the first and second averages below on the respective settings. The stored averages for the two alternatives are

| Joint window rule | Base mean of $U^2$ | Dim mean of $U$ | $D$ |
|---|---:|---:|---:|
| Correct | .44722766 | .78490899 | 0 |
| All labels exchanged | .44722766 | .77880078 | .00696071 |

This compares two readout hypotheses, both compatible with ordinary quantum physics. At equal incident means the Poisson generating function gives $D_{\rm swap}=2[V-\exp(\sum_j\lambda_j(t_1t_2-1))]$. The total energy agrees on every launch under both hypotheses. An ordinary device that just reports the incident mean classical energies gives two flags under these windows. An ordinary random wave model with independent Poisson detection at the stated means reproduces the correct calibration probabilities. The extension to other states uses additional hypotheses.

## Decision and precision

Use the [window discrepancy](ports-proof.md#a-sum-of-observable-averages) with $Z=\exp(-.5625)$. For $N$ independent launches per setting, the one-sided sampling allowance at risk $\alpha$ is

$$
x=\sqrt{(1+16Z^2)\log(1/\alpha)/(2N)} .
$$

This follows from Hoeffding with ranges 1 and $4Z$. Add at most .0005 in combined bias. For .01 risk in each direction the [primary design](ports-test.csv) takes **1,605,766 launches per setting**. Reject correct in favor of swapped above .003480353288066 and the reverse below, within this two-model comparison. Leave exact equality inconclusive. Outside that pair a high result only challenges the calibrated correct response. Calibration and recovery overheads are extra. No laboratory trials were run.

For general use take $\widehat D+x+.0005$ as a one-sided upper bound. A negative upper bound calls the calibration or premises into question. The [two-port worst-case 1% target](ports-scale.csv) for all single-excitation superpositions requires an upper bound of $2.8741\times10^{-7}$ or less. Even the assumed systematic allowance exceeds this by over three orders of magnitude. The swap design cannot certify such accuracy.

With fixed constants, errors $\epsilon_0,\epsilon_t$ in total variation of the input mixtures cost at most $\epsilon_0+4Z\epsilon_t$, or use trace distance for residual coherence. The same expression bounds additional changes of window or flag with those per-setting probabilities. Check for cross-talk, timing jitter, leakage, dark pulses, independent scale errors, drift and unresolved side modes. Errors in the constants add $2|\delta Z|+|\delta V|$. Bound the uncertainty of the score weights separately if changed. Unbudgeted detector losses are themselves deviations from the ideal meter. No deletion of gates or fitting efficiency to these results is allowed in this comparison. If the budget cannot be supported independently, withdraw its risk claim.

**Simpler swap diagnostic.** For only the dim setting, the probability of $(1,0)$ is $e^{-.4375}\times.25=.16141213$ or $e^{-.4375}\times.1875=.12105910$. Compare the rate with .1412356151561, higher for correct. Using the same bias allowance on this rate and one-sided risk gives **5,948 launches**. This should be preferred if the only fault suspected is a swap. It is a design comparison. Only the general score is primary. No second opportunity for rejection is included.

## Independent controls

* [Occupation sums](ports-data.csv) compare independent Poisson mixtures at the two settings with the conditional squared loss and the analytic swap formula. Per-mode cutoffs 3, 6, 12 and 24 are exclusive. The final errors are below $10^{-9}$. The second pair $(1/2,1/3)$ gives .01215640 for a swap. Exact agreement of the wrong labels at equal attenuation, and of $(2,0)$ for $(0,1)$ at $(1/2,1/4)$, are real degeneracies. An initial assertion expected the continuous mimic always to be off the grid. Equal transmissions make the mimic an exact integer swap. The assertion was corrected to preserve this exception. The frozen protocol's sharp-marginal reference was relinked to PDF page 16.
* On the main pair of filters a fractional mimic has zero scalar error and .01582393 after the raw spacing check. A near report $(.9,.1)$ for $(1,0)$ has zero window error and .00187638 raw discrepancy. Moving both reports up one step together on 1% of trials yields .00295240. Missing 1% gives .02586793. The same threshold does not diagnose these faults.
* [One excitation](ports-sector.csv). For $\sqrt{.7}|10\rangle+e^{i\phi}\sqrt{.3}|01\rangle$, a rotation of the two single-excitation measurement vectors by angle $\theta$ changes the first probability to $|\sqrt{.7}\cos\theta+e^{i\phi}\sqrt{.3}\sin\theta|^2$. The second is its complement. Blank and double are absent for this ideal input and measurement. At .1 radian the event error is as large as .09503 in the checked phases with $D=.00005729$, within the bound .14119. Direct projection and a matrix rotation check normalization. Real counters require a separate model for efficiency, multiphoton preparation, dark events and time windows. These real-energy comparisons cannot be made with two threshold bits alone.
* [Exact rational spacings](ports-tail.csv) give a minimum internal gap of about $8.96\times10^{-10}$ for the 231 patterns up to 20 total at the main settings. This bounds separation only within that list. The single-excitation bound in the proof separately protects against all wrong labels.

Use ports.py and ports_plot.py as in [Replay](README.md#replay). These tables are deterministic sums and matrix tests. There is no random seed or statistical independence assigned to the grid.
