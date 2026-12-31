# Independent two-port and operation-order tests

[Reader](quietneighbor.md) · [Derivation](quietneighbor-proof.md) · [Protocol](quietneighbor-protocol.md) · [744 cases](quietneighbor-data.csv) · [Solver](quietneighbor.py) · [Figure script](quietneighbor_plot.py)

Run under the [recorded dependencies](README.md#replay) in OpticalStates.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B quietneighbor.py
OPENBLAS_NUM_THREADS=1 python3 -B quietneighbor_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 5811. For each of 186 planes and four response laws the solver evaluates both orderings by applying every first gain to the original complex rows, recomputing an orthonormal basis by QR and evaluating the second response. It sums all outcomes. The analytic check instead uses the projected overlap. Cases include 41 settings of $h$ for each of two controlled preparations, 100 other complex planes and four near the edge. Matrix tolerance $10^{-9}$. This is deterministic summation given the plane, with no sampling error for the report distributions.

| Response to a reading $p$ | Largest observed absolute power bias | Largest absolute change of a second frequency | Largest change of a joint cell under reversal |
|---|---:|---:|---:|
| Stretch with chance $0.2+0.6p$, otherwise shrink | below $10^{-15}$ | below $10^{-15}$ | below $10^{-15}$ |
| Independent equal coin | 0.07979 | 0 | 0 |
| Stretch with chance $0.55+0.4p$, otherwise shrink | 0.15826 | 0.06 | 0.06 |
| Choose no change with chance $3p(1-p)$, otherwise use the first row of this table | below $10^{-15}$ | 0.0675 | 0.11100 |

Stretch and shrink mean 2 and 1/2 in amplitude. At $p=q=1/2$ the nonlinear rule gives $E X^2=0.0225$ and second neutral-rate change $-3h^2 E X^2$. An initial check used coefficient 2.4 from [58J's different blend](gainlaw-proof.md) with a baseline neutral probability of 0.2. Direct enumeration failed that check. Here the baseline has no neutral outcome, giving coefficient 3. The same scan gives a linear change $-0.06h$ for the biased rule.

No finite calibration grid can establish continuity plus the full functional equation. For example, collect all initial and conditional input readings visited on a finite test. Perturb a binary probe's stretch probability with a small smooth bump supported on a disjoint interval and subtract the bump from its shrink probability. Every tested probability stays fixed. At an untested interior point the bump changes the conditional mean.

## Held-out experimental comparison

Prepare the plane spanned by $(1,1,0,0)/\sqrt2$ and $(0,0,1,0)$. This sets $p=q=1/2$, $h=1$. Randomize operation of the first meter, and record all second labels, invalid signals, timing and misses independently of the first record. Compare the neutral frequency on the two arms. The affine probe family predicts zero difference. The nonlinear blend predicts a drop of 0.0675. Use 16,000 independent launches per arm. At total sampling risk 0.005 the two-sided difference margin by Hoeffding and union bound is $2\sqrt{\log(800)/32000}<0.029$. Require 0.004 additional absolute uncertainty including first-switch cross talk, drift, reset, label confusion and preparation error, with joint calibration failure probability at most 0.005. Include all allowed completions of missing labels and reject nondisturbance only if the smallest possible drop exceeds 0.0335. A drop below 0.0335 even at the largest completion rejects that particular blend under the same budget.

This tests a common rule for two sequential operations. An observed difference would first implicate that rule or the apparatus. It cannot by itself demonstrate remote signaling. No experimental launches were made.
