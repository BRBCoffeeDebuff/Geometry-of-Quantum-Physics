# A prospective one-turn comparison and its failure controls

[Reader](darkclock.md) · [Proof](darkclock-proof.md) · [Literature and protocol](darkclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B darkclock.py
OPENBLAS_NUM_THREADS=1 python3 -B darkclock_plot.py
~~~

[Design table](darkclock-data.csv). For a single preselected experiment at $d=.1,\ L=2\pi$, randomly allocate 15,000 otherwise identical independent preparations to the two tests. Do so without disclosing the choice to the source. Keep all records. Use the [relative apparatus](spinread-check.md) and the [clock sampler](shortclock-check.md). Require independent joint calibration of all error sources including control visibility, wrong outputs, sampling law, path drift and misses to absolute bias .0005 per marginal probability. Missing controls count against passing. A perfectly centered source has ideal dark rate zero in the second test.

| Test | Least favorable marginal null rate with bias | Requirement | Conditional size | Centered power |
|---|---:|---|---:|---:|
| Relative bright | .81716667 | At least 9,890 of 12,000 | .02389 | .99449 |
| Common dark | .003735399 | At most 4 of 3,000 | .01302 | .98145 |

Multiplying powers uses independent trial batches. Conditional size for the joint rule is below .02389. Reserve .025 for simultaneous calibration failure. The [fault examples](darkclock-faults.csv) include a state that passes an either-test rule almost surely but has negligible chance of passing both and different sources sent to the two tests that pass both with over .996 probability despite no joint weight on either. Here the first source can be the correct spin at $S=2+d$, and the second the wrong spin at $S=2$. No finite data prove the source-independence premise.

[Independent channel matrices](darkclock-channel.csv) compare direct phase mixing on a reference-entangled state with the phase-flip mixture at six angle bounds with seed 5221. The norm error was below $1.4\times10^{-16}$ against $10^{-9}$. Reweighting the two alternatives 80/20 breaks this identity. [Ideal common-only cost](darkclock-cost.csv) at $\epsilon=.05,\alpha=.025$ and $a=.007$ gives 6,022,684 necessary versus 6,022,782 sufficient for perfect acceptance of the center. At $a=\pi/5$ those numbers are 771 and 870. These ideal calculations use a different error model from the prospective test. They do not prove that the overall 15,000-launch design is optimal. No apparatus or fundamental departure has been observed.
