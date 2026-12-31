# 44G · Check a predicted return by reversing the apparatus

[Read first](equalreturn.md) · [Proof](equalreturn-proof.md) · [Search and choices](equalreturn-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/equalreturn.py
python3 -B OpticalStates/equalreturn_plot.py
~~~

[Versions](README.md#replay) · [Code](equalreturn.py) · [Figure source](equalreturn_plot.py). Deterministic, no seeds.

* [Matrix reversal](equalreturn-data.csv) exponentiates the number-conserving two-mode generator, multiplies by the phase matrix and applies the transposed real rotation. It computes the original component without calling the target formula. Compare a separately calculated binomial characteristic function and the displacement power. Maximum error $2.7\times10^{-14}$ or less for totals 1, 2, 3, 5 and 8 including 70/30.
* [Matched displacements](equalreturn-matched.csv) and [dial curves](equalreturn-curve.csv) include the whole-pulse lottery, a moving half-unit offset times $p$, and a continuous but singular alternative. At .64 displacement the whole-pulse disagreement reaches .9216. Both the shifted and singular controls evade that comparison as predicted. In the latter the .64 return is zero. These are synthetic measurements.
* [Dial refinement](equalreturn-speed.csv) sums squared differences of square-root probabilities divided by mesh size on [.1,.2]. From 32 to 262,144 intervals the singular cost grows from 4.059 to 8.280. Its last-step norm divided by the square root of step length tends numerically to 1.3693. The ordinary two-unit cost converges to $\log(1.5)=.405465$ and the corresponding normalized last step falls below .0011. A finite grid alone cannot prove divergence.
* [Phase refinement](equalreturn-phase.csv) takes a discrete Fourier coefficient of the reversed wave probabilities at balance. For eight units, 16 samples merge the two highest harmonics and double the answer. With 17 samples the coefficient is $4^{-8}$ within $10^{-15}$. A bandwidth assumption is essential.

## One proposed comparison

Use a calibrated pure two-unit input and a blank at a lossless 20/80 splitter. Apply a half-cycle shift, undo the splitter and measure both outputs. Classify full return only for a record of two units in the initially populated port and zero in the other. Keep every attempted preparation including no-click, partial and overflow records. Calibrate the input number, phase, splitter and inverse independently. Use dark and known-number reference trials to bound inefficiency, misclassification, drift, contamination, dead time and window errors. The combined change in return probability must be at most .02. Loss can easily exceed this limit.

The ordinary prediction is .1296 and the early-zero law gives 0. For [142 independent trials](equalreturn-test.csv) reject the ordinary lower limit toward this specified alternative at seven or fewer full returns. At .1096 the exact size is .00958. At .02 the miss probability is .00810 or less. No other variant enters this decision. Failure would challenge the compound preparation, phase and readout model. Matching one frequency cannot establish any functional identity in the proof.
