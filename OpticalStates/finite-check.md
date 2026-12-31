# 37F · A bounded two-setting instrument comparison

[Picture](finite.md) · [Proof](finite-proof.md) · [Protocol](finite-protocol.md) · [Solver](finite.py) · [Plot](finite_plot.py)

## What to record

Use a phase-randomized coherent source of mean occupation 2 at angular frequency one in the chosen time units. Randomly interleave unfiltered pulses with pulses attenuated to power fraction $t=1/4$. Hide the setting from the meter except for the incident light. Match temporal modes and delay, monitor spectral purity, measure both intensities independently, and calibrate the energy unit $b\omega$ against an external standard. Reset between independent launches. A zero signal is a real reading. Record separately every missing gate, clipping, negative report and failure to recover. Assign the failure score −1. Never select the dataset by a click at the meter.

With $y=Y/(b\omega)$ the valid score is $U=t^y$. Use the reading from each shot only in its assigned average. The primary predictions for $Z=e^{-1.5}$ and $Z_{2h}=e^{-1.875}$ are

| Rule | Initial mean of $U^2$ | Attenuated mean of $U$ | Discrepancy |
|---|---:|---:|---:|
| Ideal spectral readout | .153355 | .687289 | 0 |
| [Unbiased rounding to adjacent evens](steps.md) | .272612 | .772805 | .081095 |

The ideal result is identical in conventional quantum optics. The second is a postprocessing counterexample, compatible with ordinary quantum measurement rules. It is not a competing fundamental theory.

## Finite sample and calibration budget

Use the two-sample statistic $\widehat D$ in [Eq. 1](finite-proof.md#test-and-proof). The first variable lies in $[0,1]$, the second in $[-1,1]$. For $N$ independent launches **per setting**, a deviation of $x$ on either specified side has probability at most $\exp[-2Nx^2/(1+16Z^2)]$ by weighted Hoeffding. With systematic uncertainty at most .002 on the combined quantity, [2,785 launches per setting](finite-test.csv) suffice for .01 directional risk. Use the midpoint .04054739, above for rounding and below for ideal. Declare a tie inconclusive. Calibration trials cost extra. This is a predeclared binary comparison, with no multiplicity claim for other rows.

More generally add $\sqrt{(1+16Z^2)\log(1/\alpha)/(2N)}$ and the systematic allowance to the measured discrepancy to obtain a one-sided upper confidence limit at error $\alpha$. A negative upper limit contradicts the model or its calibration at that confidence. At the nominal design size even an estimate of zero allows about .04055 at 99% confidence. This is far too loose to verify all rows of a meter.

If the actual input occupation distributions differ from the assumed two laws by total variation $\epsilon_0,\epsilon_h$, the resulting bias with constants fixed is at most $\epsilon_0+4Z\epsilon_h$. A separate error in the evaluated constants adds at most $2|\delta Z|+|\delta Z_{2h}|$ when holding the same mean scores. Bound source drift, residual coherence, calibration of $Y$ and instrumental resolution in addition. An additive reading error of size $r$ in step units changes each valid score by at most $|\log t|r$ and its square by at most $2|\log t|r$. A change in the status of a record requires a separate flag budget. Exceeding the .002 total invalidates the nominal design.

## Negative controls and verification

* [Direct conditional errors and measured averages](finite-data.csv). For a Poisson variable of mean $\lambda$, the mean $x^Y$ for the even-rounding meter is $e^{-\lambda}[\cosh(\lambda x)+(1+x^2)\sinh(\lambda x)/(2x)]$. Use $x=t^2$ initially and $x=t$ at reduced intensity. The independent sum over true occupations and both rounding outcomes verifies the result. The .6 power case is held out.
* 80% detection efficiency gives .045887, on the rounding side of the boundary. A 1% independent extra step gives .000863. Independent uniform positive display jitter of up to .05 step gives .000233. A 10% scale error gives .000351. Missing 2% of shots costs .031992. None of these is diagnosed uniquely by the statistic. A machine secretly told the setting can report four units initially and zero on dim pulses, giving −.292890. This breaks the common-meter premise.
* [Two frequencies](finite-colors.csv). Compute the analytic result by evaluating the Poisson generating function at the proposed report weights and at the actual frequency weights. Compare with a double sum of squared errors and with the two independent input averages. Cutoffs 4, 8, 16 and 32 per mode separate truncation from statistical uncertainty. Every final discrepancy passes $10^{-9}$. [Single-mode sums](finite-data.csv) vary the cutoff from 4 through 32.
* [Measurement rotation](finite-rotation.csv). Turn the measurement vectors for occupations 1 and 2 by .01 radian and leave other levels untouched. One basis input gives an error near .00010 while a coherent superposition in those levels gives an event error near .0100. The discrepancy on the two calibration pulses is about $1.90\times10^{-6}$. This illustrates the square-root penalty for effects on superpositions. [Rare-row failure](finite-tail.csv) gives about $1.13\times10^{-13}$ for one extra unit on occupation eight alone.
* [Simulated repetitions](finite-samples.csv) use NumPy seed 3706 and disjoint draws per sample size. At the predeclared size the estimates are .00115 and .07188. A larger ideal run gives a slightly negative estimate from sampling noise. The reported probabilities of wrong decisions rely on the concentration bound, not on this seed.

Replay finite.py and finite_plot.py as in [Replay](README.md#replay). These are simulated counts and analytic probabilities. The simpler parity test in [37E](steps-check.md) needs only 40 launches for the same pair of specified alternatives. The strength of the two-setting identity is its exact conclusion for general meters, not efficiency against that single alternative.
