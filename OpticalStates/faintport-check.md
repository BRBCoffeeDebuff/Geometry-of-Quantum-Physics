# Checks on a single wave and a third path

[Reader](faintport.md) · [Proof](faintport-proof.md) · [Literature and protocol](faintport-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B faintport.py
OPENBLAS_NUM_THREADS=1 python3 -B faintport_plot.py
~~~

[1,968 settings](faintport-data.csv) · [39 history summaries](faintport-tree.csv) · [Program](faintport.py) · [Plot script](faintport_plot.py)

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 5812 sets complex phases and 100 held-out random preparations in each comparison. For every preparation, directly multiply the first component at every possible outcome, normalize the complete wave, evaluate the second report and sum with the first frequencies. The check uses the scalar denominator formula separately. All matrix and predicted-invariance errors were below $2.3\times10^{-15}$ against $10^{-9}$. The two-port test includes the endpoints. Three-port preparations include first shares down to $10^{-6}$ at fixed second share and both sides of the 0.9 switch. The two-sided gain tree enumerates up to 4,096 histories and verifies constant expectation of the transformed share. No random trajectory count is inferred from this enumeration.

**Exact example.** At $p=q=1/3$ the fourth-power rule $s=2$ gives initial stretch chance $4/17$. The second share becomes $1/6$ or $4/9$. The resulting chance is $50851/154037$ after summing over first reports. The increase is $14607/154037=0.09482787\ldots$, checked with exact fractions. The ordinary reciprocal probe has stretch chance 0.4 both times. The grid plot illustrates the difference. It does not establish a supremum over all inputs.

**One proposed test of the model.** Set all three shares equal in a local controller. Randomize 10,000 independent launches per arm between first probe on and off, with the second probe always on. Record all gain labels, times and invalid events. The primary score is the difference of second stretch rates, with missing outcomes bounded by all possible completions. The ordinary model gives zero. The specific fourth-power rule above gives 0.09483. Verify that potentiation is a factor two in amplitude and attenuation one half, and separately check normalization, detector reset, drift and switch cross talk. Require combined bias at most 0.008 with calibration failure risk at most 0.005. The simultaneous sampling margin at risk 0.005 is $2\sqrt{\log(800)/20000}<0.03657$. A difference above 0.047 even at its lowest possible value rejects the zero prediction. Below 0.047 even at its largest rejects this alternative. Other models can fail both calibrations. Agreement at one input cannot establish the continuum premise, particularly at arbitrarily faint powers. This is an analogue comparison of report statistics, without fundamental evidence.
