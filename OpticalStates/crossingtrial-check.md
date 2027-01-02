# Precision, losses and replay

[Reader](crossingtrial.md) · [Derivation](crossingtrial-proof.md) · [Protocol](crossingtrial-protocol.md)

Run in OpticalStates under the [pinned versions](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B crossingtrial.py
OPENBLAS_NUM_THREADS=1 python3 -B crossingtrial_plot.py
~~~

[Settings](crossingtrial-draw.csv) · [Decision](crossingtrial-data.csv) · [Sensitivity](crossingtrial-power.csv)

**Physical comparison.** Use a two-level input and a fixed apparatus producing two qubits. Supply the input without a label, and choose a row freshly and privately. Separate the output registers before releasing either local question. If $I$ appears ask a fixed local question and omit that sign from the product. Still log both signs, times, invalid and missing events. Use full-precision draw probabilities from code. Keep each local setting independent of the remote electronics. Test unconditional singles, timestamps and dropouts for unexpected setting effects using interleaved calibration controls at fixed preparation.

**Single decision.** Under the null each trial history admits a common channel for the four possible inputs before the fresh selection. Mark every invalid or incomplete trial. At most 0.0005 downward systematic error gives conditional mark probability at least 0.36969156. The [conditional binomial comparison](triadtrial-proof.md) at 500,000 launches gives a lower-tail probability 0.039799 at 184,247 marks. Reject there or below with no interim selection. Independent calibration risk is at most 0.01 under the assumed certificate. An ideal source of the mathematical table would give 0.97826 power. With independent additional miss probability $m$ use $p+(1-p)m$. The 90% crossover is about 0.0007943. No trial was run.

**Example precision budget.** Assume stable trusted qubit dimension, pure preparations, binary projective readouts and no information bypass. Each of four preparation directions and four local measurement axes can be checked against an independent trusted projector or eigenstate. To certify angular error below 0.0003 rad require no failures or misses in 297,093,854 independent checks per direction. This is $\lceil\log(.01/8)/\log(1-\sin^2(.00015))\rceil$. The union bound covers all eight. The worst change in mark probability from one preparation and two measurements is at most $3\sin(.00015)<.00045$ by trace distance and telescoping of the local effects. Reserve 0.00005 for other quantified errors. Shared phase-reference bias, extra modes or correlated errors outside the assumptions invalidate this simple budget. This costly sufficient audit is a reason to seek a better experiment.

**Controls.** On 128 random isometries into a two-reader system and a discarded three-level environment, the visible expression and direct matrix score agree within $10^{-9}$ with seed 5017. A violation would first challenge the entire calibration, timing, state and channel model. The experiment would not establish the distance or action law in isolation.
