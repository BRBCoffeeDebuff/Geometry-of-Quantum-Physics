# 27K · Simulated repeat trial and calibration ledger

[Overview](repeat.md) · [Proof](repeat-proof.md) · [Frozen comparison](repeat-protocol.md) · [Code](repeat.py) · [Figure generator](repeat_plot.py)

## What has to be calibrated

Use a single resonant mode. Change the complex displacement by a calibrated force pulse as in [27J](resonance.md). The first ideal quantum device resolves occupation and retains the mode. After the first report allow loss, then an independently randomized free rotation and a Gaussian displacement, and finally a fresh receiver. Draw the challenges privately **after** the first measurement. The same second device must see interleaved, blinded calibrations and test runs, with identical timing, auxiliary inputs and reset conditions. Log all outcomes including blanks, higher counts, invalid timings, saturation and failures. The example codes the first and second one categories and keeps all other outcomes in the denominator. Dark triggers, cross-talk and misclassification must be bounded on independent controls.

Calibrate quadrature gain, phase scrambling, the probability distributions of the random pushes and the Gaussian reference assumption independently. A small error in nominal displacement does not imply a small probability error for an arbitrary discontinuous response. Bound probability changes, for example by total variation between actual and modeled smoothed input distributions. The two undithered zero checks need particularly careful calibration. Mere observation of high vacuum acceptance does not certify a Gaussian hidden state. Failure of the rotation, independence or width premises can invalidate the conclusion. The label one alone certifies no energy.

## One decision

The decision uses 34 one-sided limits at a total error allowance of 0.01 with $a=0.01/34$. Every launch is independent in its setting. A single second-meter experiment uses the following allocation.

1. For each of two zero checks use 100,000 trials. Use exact one-sided binomial limits (Clopper–Pearson) with a further adverse error 0.0002 per probability. Require the lower limit at zero shift to be at least 0.9996 and the upper at 0.30 at most 0.925. [Simulation](repeat-zero.csv) gives 0.999719 and 0.917641. If either fails, the Gaussian width conclusion is unavailable.
2. For the 31 radii use 20,000 trials per point. Add $\delta=\sqrt{\log(1/a)/(2\times20000)}=0.014258$ and 0.002 to each measured frequency. Add the [interpolation and remote tail allowances](repeat-proof.md#a-finite-covering-of-all-small-resets) to the maximum. [Simulated calibration](repeat-grid.csv) gives 0.375802 rounded up. Require at most 0.45, retaining the frozen 0.45 in the score even if the measured limit is smaller.
3. For 20,000 fresh test trials use $\hat Y=(N_{11}-0.45N_{1*})/20000$. Since this per-launch score has range of length one, subtract $\delta+0.002$ for its lower limit. Require it to exceed $0.55\times0.01=0.0055$ to reject a model with joint large-reset fraction at most 0.01. The latter cap is an explicit *additional hypothesis*. Without evidence for it, report only the required fraction. Establishing a separate probabilistic cap would call for a joint confidence budget. No choices of spacing or threshold are fitted to the trials.

With the quantum inputs the ideal score mean is 0.064117. The simulated mean 0.063025 has lower limit 0.046767. Under the one-coordinate and fresh-meter assumptions this demands a joint large-reset fraction at least $0.046767/0.55=0.08503$. It estimates the burden on that explanation. It is not a measurement of a hidden classical variable.

## Power and checks

At the nominal model the first calibration passes with probability one. The second passes through 92,191 zero reports inclusive. Its zero probability is $e^{-0.98(0.30)^2}$. The binomial upper tail gives a failure probability below $2\times10^{-13}$. To check the remainder, subtract from 0.45 the ideal calibration maximum, interpolation, tail and per-point allowances. With the residual gap $g>0$, the union failure probability is at most $31e^{-40000g^2}$. For the joint test substitute the nominal mean minus the rejection score and allowances as gap, with only one exponential. [Power table](repeat-design.csv). These sample sizes suffice for 95% power under the nominal model, including adverse allowances in the decision threshold. The probability of passing the initial checks can drop dramatically with actual false counts. For example the first gate tolerates only six nonzero reports among 100,000. This is not a power guarantee for all systematic errors at their upper limits.

The simulation uses seed 271100. It samples actual random shifts and inefficient counts on calibration. In the joint test draw Poisson initial occupations, apply a binomial transmission, generate displacement transitions using the Laguerre matrix elements at that draw and finally thin by the output efficiency. Probability normalization is checked for every draw to $10^{-9}$. An independent calculation exponentiates a 42-state ladder matrix and integrates with 8, 16 and 32 Gauss–Laguerre nodes. [Numerical integration](repeat-integral.csv) agrees with the analytic joint prediction within $10^{-8}$. For the calibration formula, integrate the shifted Gaussian radial density directly at five independent radii. For an irregular meter reporting one on four disjoint thin annuli, [interpolation checks](repeat-mesh.csv) show largest observed discrepancy 0.010377 against the proven 0.013443. Grid points test the deterministic bound and are not repeated experiments.

## Broken controls

[All 16 outcome pairs per mechanism](repeat-joint.csv), where 3 means three or more. [Comparison](repeat-test.csv). A 1 in the last column means the bounded-reset test would flag that mechanism given the stated calibrations.

| Model | First one | Both one | Joint score |
|---|---:|---:|---:|
| Ordinary number measurement | 7,330 | 4,559 | 0.063025 |
| Classical Poisson meter with favorable reset | 7,300 | 2,318 | −0.048350 |
| A hidden copy of the first label | 7,388 | 7,388 | 0.203170 |
| A very large displacement | 7,312 | 7,312 | 0.201080 |

For the classical control the reference is a point, and the meter samples Poisson counts with mean $\eta|z|^2$. It gives the same nominal calibration law. On a first one it prepares radius $\sqrt{[1-(\eta W)^2]/\eta}$, maximizing the dithered one probability. The memory control gives the second meter an extra bit when the first result was one. The large-displacement control instead sets radius eight and modifies the same stationary meter to report one whenever $|z|>6$. On the calibration disk up to radius three, its change in any dithered probability is bounded by $e^{-9/0.09}$, well within the allowance. A pushed state of radius eight is missed by this tag with probability at most $e^{-4/0.16}$. Thus both failures are real, even if the observed rates can be made lower by randomizing the copy. Neither simulation represents a physical result. The high score alone cannot distinguish state update from a hidden record in untested variables.
