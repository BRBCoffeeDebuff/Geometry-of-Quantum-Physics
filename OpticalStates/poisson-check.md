# 39F · Which test should identify the source?

[Reader](poisson.md) · [Design before calculation](poisson-protocol.md) · [Proof](poisson-proof.md)

## Decision using two calibrated arms

Reuse the random switching, offset, timing, launch and mode calibration of [39E](bright-check.md). Both candidate sources now drive the same **quantized** receiver. Start the rotor at rest and use a single optical mode of frequency $E_0/\hbar$. Apply the sweep of duration $1807.44684\,\hbar/E_0$ at dimensionless strength $1/128$. The monitor is destructive and reports three or more incident photons. The receiver reports an increase of at least $\hbar/2$ in momentum. Use the unconditional difference $D$ of the two rates. Do not condition on vacuum, the size of a pulse or acceptance by either instrument.

Assume the ideal one-photon rate is in $[0.48,0.50]$ and two-photon rate at most $0.85$, with no ideal vacuum hit. These are supplied calibration intervals. They require independently characterized preparations, or another way to certify the receiver. They do not follow from the coherent-state assumption. The [calculation](poisson-data.csv) is consistent with them. It gives 0.490982 and 0.766183, respectively. At the held-out $g=1/64$ the values 0.485131 and 0.774786 remain inside. At $1/32$, 0.613139 and 0.880804 both miss. The primary calibration must not be transported to the latter control.

With adverse bias in the difference at most 0.04 per hypothesis, use the [midpoint](poisson-test.csv) $c=0.43063017421$. Write $\delta=(0.48-C(0.50,0.85))/2-0.04=0.00936983$ approximately. On 60,350 independent launches **per arm** the sum of one-sided Hoeffding bounds is $2\exp(-60350\delta^2)<0.01$. A minimum observed difference above $c$ challenges the coherent-mixture model. A maximum at or below it challenges the one-photon specification. Assign all ambiguous and missing launches against rejection. These are separate decisions about two alternatives. An intermediate result need not identify the true state. The error estimate is conditional on valid calibration and uses no tests on the diagnostic variants.

The largest risks are unequal delivery to the two arms, other modes or correlated preparation drift, and high-power monitor failure. Randomize after preparation, isolate the switch, and independently measure the spectral acceptance, rotor spectrum, offset, delivered sweep, optical response, vacuum background, cross talk, loss and recovery. Record timing and all saturation flags. Establish a uniform calibration bound including missed bright events, with trusted overflow or a supported intensity range. Include source impurity and detector errors in the 0.04 allowance. If these conditions fail, the risk calculation does not apply. No experimental validation has been performed.

**Direct alternative.** With calibrated ability to distinguish exactly one photon, use that frequency alone. With the same bias allowance the midpoint is 0.68394 and 35 independent launches give sum of decision errors below 0.01 by $2\exp(-2m\delta^2)$ with $\delta=(1-1/e)/2-0.04$. At least 24 definite ones challenge a coherent mixture. At most 23 possible ones challenge a pure one-photon input. These prospective designs use conservative bounds with different equipment. Their sizes are sufficient rather than optimal. The direct alternative uses one number measurement and no calibrated transfer dynamics. The two-arm design uses the rotor, its zero-, one- and two-photon calibration, a separate high-count meter and common switching. If only the high-count bit exists, the direct alternative is unavailable.

## Why the previous rule fails for this comparison

At coherent mean one, the [monitor](poisson-control.csv) reports 0.080301 and the computed receiver response is about 0.395439. Their difference 0.315138 exceeds the earlier 0.25 cut. The lower completion using only the first four nonzero responses already gives
$$
e^{-1}(r_1+r_2/2+r_3/6+r_4/24)-(1-2.5/e)>0.31
$$
with the computed values. A 1% arbitrary bright contaminant can reduce this 0.315138 example by at most replacing that fraction with score −1, giving a lower estimate 0.301987. The earlier decision remains valid for its original continuous canonical null.

At mean four, omitting all higher sectors of the contrast gives 0.14824 while the [enclosed interval](poisson-control.csv) ends below 0.11513. Truncating at two supplies an upper bound only. At mean 100 the raw lower completion is practically −1, so extrapolating a truncated receiver is particularly misleading. The analytic bound controls that region.

## Reproduce

Use [the pinned environment](README.md#replay) from the repository root. No random sampling.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/poisson.py
python3 -B OpticalStates/poisson_plot.py
~~~

* The [solver](poisson.py) uses DOP853 in the free interaction picture for $k=-6,\ldots,6$, with impossible links set to zero. Number sectors zero through twelve are propagated independently of the Poisson averaging and the analytic bound. [Full records](poisson-data.csv) include backward steps and gains of at least two. The latter have probability $2.08\times10^{-5}$ on two incident photons. Replacing this receiver by one exactly restricted to two states would lose that possibility.
* [Independent Taylor propagation](poisson-frame.csv) uses the remaining photon number, a diagonal term shifted by the input number and the rotating frame of [39B](chirp.py). At common backward cutoff the one- and two-photon disagreements are below $4.4\times10^{-12}$. The [integration and cutoff table](poisson-grid.csv) keeps the loose tolerance failure, up to $5.84\times10^{-8}$. Changing to cutoff seven or reducing relative tolerance from $10^{-11}$ to $10^{-12}$ changes the primary sector probabilities by less than $2.2\times10^{-12}$. These are convergence checks.
* [Brightness grid and number tail](poisson-bounds.csv) are varied separately. [Profiles](poisson-profiles.csv) include the limiting two-state illustration. Only the $1/128$ profile uses the displayed conservative envelope for the proposed primary decision. The other rows retain the same curve as a check on the calibration assumption.
