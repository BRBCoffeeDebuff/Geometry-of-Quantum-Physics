# 37W · A quantitative test on one pair

[Plain account](deadline.md) · [Derivation](deadline-proof.md) · [Frozen comparison](deadline-protocol.md) · [Replay versions](README.md#replay)

Run the deterministic checks from the repository root.

~~~sh
python3 -B OpticalStates/deadline.py
python3 -B OpticalStates/deadline_plot.py
~~~

## Reference waveform and the uncomfortable control

At cut zero use the unit-action coordinate $g(t)=\sqrt{30}\,t(1-t)$ on $(0,1)$ and zero elsewhere. It has square-integrable weak derivative, so $g,Jg$ have finite physical field energy. Supply them as two separate records, using the causal half derivative to synthesize the corresponding fields. For $x>0$,

$$
Jg(-x)=-\frac{\sqrt{30}}{\pi}\int_0^1\frac{t(1-t)}{x+t}dt
=-\frac{\sqrt{30}}{\pi}\left[\tfrac12+x-x(1+x)\log(1+1/x)\right].
$$

[Integrating its square](deadline-tail.csv) gives .2066818537804. The program uses the inverse-power series beyond 8 for cancellation control. Independently multiply the unitary log spectrum of $g$ by the half-line transfer function of [33I](../ActionScale/blind-proof.md). Its squared output integrates to the same number within $10^{-9}$,

$$
\int_\mathbb R\frac{15\,\mathrm{sech}^2(\pi\xi)}{\pi(9/4+\xi^2)(25/4+\xi^2)}d\xi.
$$

The full two-channel analytic description of $Jg$ is $(Jg,-g)/\sqrt2$. Its early fraction is **.10334093**. The causal receiver with actual score at least .99 and silent first input has upper bound **.0199**. The simple scalar receiver that just retains $q$ has .20668185 on the rotated input and no score. It is an important broken control.

**Simpler check.** The offline analytic description already assigns .10334093 to the past of the unrotated $g$. A receiver responding that early to a truly unannounced future signal would fail causality directly. This is sufficient to distinguish those specific constructions. The pair inequality adds information when evaluating a claimed receiver whose first record passes that silence test.

## Separate check of the constructive limit

[Stage table](deadline-data.csv). Evaluate the negative Mellin mass on $0<\xi<12$ using log gamma. Its omitted contribution to the deficit is at most $2M_n e^{-24\pi}/\pi$. Independently integrate the first-lobe squared step response in the variable $z=n/x$, splitting about the shrinking transition near 1. Compare the exact central-binomial answer to quadrature through 4,096 stages. Absolute errors below $10^{-9}$. Both held-out orders pass.

[Direct grid](deadline-grid.csv). Generate the steady-state response at unit frequency by powering the elementary complex stage ratio. Rotate on the rate axis by the zero-extended convolution of [37V](mixer-check.md). Up to 256 stages the refined result agrees with the independent Mellin integral to $10^{-9}$. For 256 stages at spacing .05, expanding the log half-range from 12 to 64 reduces the error from .000572 to $6.25\times10^{-8}$. Halving spacing at 64 reduces the error below $10^{-12}$. The three orders above 256 are covered by the proof and integrals, with no direct grid claim there. No numerical point is an experimental trial.

## Instrument, calibration and rule

Record synchronized output channels for the two independently prepared drives. Measure the oriented comparator on the whole pair and the early squared norm on the second, both relative to calibrated full input action. Include all output paths. Verify gains, no advance, channel synchronization and the assumed contraction independently. If a fixed real linear isometry and the score premise hold, (1) is necessary for this test. A conventional digital filter obeying these conditions obeys the same inequality. A stored analytic signal is a mathematical reference. Neither describes a generic photon counter.

[Primary indicator design](deadline-test.csv). Use the early fraction itself when available. For the optional independent binary encoding with that expected fraction, the ideal causal upper bound and offline alternative have midpoint .06162046. With .005 total absolute probability bias allowed per side, 1,708 launches suffice for one-sided Hoeffding error at most .01 under each specified hypothesis. Above the midpoint rejects the stated causal high-score model, below rejects the specified offline profile, and equality is inconclusive. Test absolute compatibility before any attribution. This plan conditions on independent calibration bounds, including a lower bound .99 on the actual score. If calibration is statistical, include its failure probability in the reported risk or allocate error before launch. Auxiliary orders, tails, unturned inputs and leaks are diagnostics.

[Leakage](deadline-leak.csv) changes the prediction. With .001 early fraction allowed on the first record the ceiling rises to .02969 and the nominal trial count no longer applies. At .05 even the separation fails. Do not count records created by initialization, prior trials or preloaded future samples as signal. Bracket missing readings and lost norm, account for response after the integration interval, and monitor all launches. With a finite lead time 64 the omitted past on the second input already has norm .03618. At 4,096 it still has norm .00454. A norm perturbation $d$ can move a squared projection by up to $2d+d^2$ for unit input. Bound both tails or recalculate with measured, smoothly tapered and normalized inputs. The raw indicator design is unavailable if the combined budget fails. No finite set of such tests certifies the theorem's all-input premise.
