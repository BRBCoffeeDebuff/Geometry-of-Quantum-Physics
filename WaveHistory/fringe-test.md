# 27S · A three-bin consistency check

[Reader](fringe.md) · [Proof](fringe-proof.md) · [Fixed plan](fringe-protocol.md) · [Calculator and sampler](fringe.py) · [Figure code](fringe_plot.py)

## Preparation, records and competing models

Use a two-state reference controlling one oscillator initially in its vacuum. Displace the oscillator by opposite real amplitudes $\mp0.28$ in the [single-mode convention](gain-proof.md). In ideal quantum theory the joint vector is $(|0\rangle g_{-a}+|1\rangle g_a)/\sqrt2$ with $a=0.56$. A calibrated homodyne integrator measures the corresponding coordinate in vacuum RMS units. Independently choose the path basis or the balanced sum/difference basis of the reference at a fixed phase. Take a signed output on every reference read. Keep the oscillator time, voltage and validity flags as well as the reference sign, setting and timing. Do not optimize a phase using the test data.

With density in the coordinate $x$, the standard joint predictions are $g_{\mp a}^2/2$ at the respective path signs and $(g_{-a}\pm g_a)^2/4$ at the respective recombination signs. Both give the same meter marginal. The mean recombination sign is $c=e^{-a^2/2}$. Independent meter erasure with probability 0.02 produces a separate miss cell, preserving the unconditional reference frequencies. In an actual experiment verify the assumed control, overlap, phase and mode independently. State tomography using the same probability rule is a model-dependent comparison.

The artificial alternative uses width 0.8 with those same centers, equal path labels and the same recombination mean. A classical sampler first picks a fair path and draws a displaced normal of that width. On the path setting return the label. On recombination independently choose a sign with mean $c$. This exactly preserves the unconditional meter law, but fails the disk. It is a deliberately inconsistent candidate for a quantum meter, with **no** claim that this is the natural classical noise or a realizable change to a quantum measurement. The proof even allows more favorable conditioning than this particular sampler. A classical joint sampler can also reproduce the conventional quantum table when that law is supplied.

## Score one launch at a time

Label the meter bins left of $-0.5$, between $-0.5$ and $0.5$, to the right, and missed or invalid. Use $t=(0.4,1,2.5,1)$ in that order. For path sign plus (left pulse) score $t_j$ and for minus score $1/t_j$. Call this score $W$. On recombination use the sign $S$ itself. For each meter bin with joint path probabilities $a_j,b_j$, the conditional disk gives
$$
\mathbb E[S\,1_j]\le2\sqrt{a_jb_j}\le t_j a_j+b_j/t_j.
$$
Indeed the common bin mass is $a_j+b_j$ and the path difference $a_j-b_j$. This form of the direct test even allows unequal path frequencies. Summing gives $\Delta=\mathbb E S-\mathbb E W\le0$ under the disk and common marginal. The score is linear in joint counts. There is no finite-count bias from square roots of estimated probabilities.

On missing **reference** signs replace $S$ by $-1$ and $W$ by $\max(t_j,1/t_j)$ for a conservative lower estimate of the contrast difference. This is robust to arbitrary hiding of a latent binary sign. If failures are genuine third outcomes with no latent binary completion, the hypothesis under test is the existence of such a completion. A registered but incorrect sign requires a separate error bound. Meter erasure in the prediction is independent and has a dedicated bin. The inequality itself covers setting-independent group assignments including failures.

With fixed independent groups of $n$ launches per axis, the sole confirmatory rule is to reject at 1% if
$$
\widehat\Delta>0.004+\sqrt{\frac{(2^2+2.1^2)\log(100)}{2n}} .
$$
Hoeffding uses the ranges of $S$ and $W$. The designed adverse systematic shift per model is 0.004. For an alternative with ideal gap $d>0.008$ and complete signs, a sufficient 95% power count per setting is
$$
\left\lceil\frac{(2^2+2.1^2)(\sqrt{\log100}+\sqrt{\log20})^2}{2(d-0.008)^2}\right\rceil .
$$

A possible error allocation is 0.001 on the phase and reference source, 0.001 on misread signs, and 0.002 on voltage boundaries and basis-dependent loss. For instance a fraction $f$ of arbitrary incorrect path cells can shift its score by $2.1 f$, and incorrect recombination signs by $2 f$. Verify each allowance independently with injected voltages, vacuum and displaced standards, known tag states, randomized timing and interleaved bypass tests. Bound shifts jointly, including tail, drift and state-preparation effects. These budgets are requirements, not demonstrated performance. Split the confidence budget for uncertain nuisance bounds or make no calibrated claim. Check the meter marginal including time and failures before interpreting any conditional effect. A marginal difference calls for a control and signalling audit. A rejection constrains the calibrated common-table and disk hypotheses together. A null at the stated sensitivity challenges the specified narrow response plus contrast, without certifying a probability rule.

## Synthetic and deterministic checks

* At 2% meter erasure, the predicted alternative gap is 0.030351. It needs **126,507 per axis** by this sufficient calculation. The planned threshold is 0.013840 at 200,000. The simulated gap is **0.029785** with estimated standard error 0.001776. The ordinary quantum case gives −0.046760. With 1% independent reference signs hidden, the adverse replacement gives 0.001551 in the narrow case, below threshold. [All cells](fringe-cells.csv) · [Statistics](fringe-trials.csv) · [Power](fringe-power.csv).
* For the ordinary simulation the code draws a continuous coordinate from the mixture and, on recombination, uses squared sums and differences of the two actual amplitudes. It never uses the affinity ceiling to generate the signs. Half-samples are nested checks only. In the main narrow comparison the meter marginals have observed total variation 0.004015 across the four groups, compared with 0.002425 in the conventional case. Both underlying models have identical marginals by construction. The simulated tables have no time dependence. These fluctuations alone certify neither independence nor a physical signal.
* [Analytic comparisons and linear programs](fringe-model.csv) include all declared erasures and widths. A linear program maximizes the recombination sum with local disk constraints expressed as bounds on signed bin masses. It agrees with the affinity within $10^{-9}$. At 25% erasure the four recorded categories permit the required contrast even at width 0.8. The full reading with the miss flag would still rule it out. At width 0.9 and no loss, the three fixed bins allow 0.85556, just above 0.85488, so this example also fails to resolve the full-record obstruction.
* [Optimization checks](fringe-checks.csv) compare centered and numerically optimized thresholds with all 4,096 subsets of 12 cells, including disconnected choices. Direct integration checks full affinity separately. The numerical differences are below $10^{-9}$ across the 20 cases. These checks share the same fixed Gaussian hypothesis. Only the proof covers all binary channels and all separations. No multiplicity-adjusted inference is made from control cases.

Seed 271900. Run with [the repository versions](README.md#reproduction).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B WaveHistory/fringe.py
python3 -B WaveHistory/fringe_plot.py
~~~
