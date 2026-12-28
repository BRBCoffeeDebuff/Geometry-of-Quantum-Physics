# 28G · A three-party test that survives imperfect symmetry

[Research plan](../RESEARCH_PLAN.md) · [Prior results and test design](robust-protocol.md) · [Analytic proof](robust-proof.md) · [Simulation](robust.py) · [Readings](robust-data.csv)

Each of three fresh sources passes the same receiver and can leave one excitation behind. Keep the source and its output label together as one register. Save all three registers until the end. Can the final state be described by choosing two registers to share a quantum state, leaving the third independent, and randomly varying which two we choose?

**One calibrated joint measurement can exclude every such mixture.** The predicted ideal score is +.137323. The largest possible score for a mixture of this kind is zero. The bound allows unequal links, unknown internal directions and imperfect preparation. Those defects can lower the observed score. They cannot by themselves fake a positive mean on a biseparable input to a correctly calibrated analyzer.

![The same analyzer gives a positive signal for the chosen pulse sequence with a combination of errors. Large phase drift, recording the times and mixing up port labels can hide it.](robust.png)

The [earlier calculation](train.md) proved three-party entanglement for one ideal preparation using exact symmetry. Its proposed laboratory measurement addressed only a fixed division into two groups. The change here is to the measurement. As before, the source registers communicate through the shared receiver. This is a local, sequential quantum circuit. It is neither a Bell test nor evidence that quantum mechanics fails.

## How to read the instrument

A transfer can have happened at time 1, 2 or 3. If two transfers occurred, use the time of the missing one instead. For each ordered list of active port labels, bring the three alternative placements together coherently. Do this before finding out which placements occurred. The analyzer preserves the total number of transfers.

| Sector | Direction to measure in the three possible positions | Score for alignment | Score for the orthogonal space |
|---|---|---:|---:|
| One transfer | $(1,1,\sqrt3)/\sqrt5$ | +1/4 | −1 |
| Two transfers | $(1,1,-\sqrt3)/\sqrt5$ | +1/4 | −1 |
| None or all three | No interference needed | −1/2 | −1/2 |

For example, if the labels are left then right, the second row mixes $|0LR\rangle, |L0R\rangle, |LR0\rangle$ in this order. The register denoted 0 has a full source. Form the equal sum and difference of the first two placements. Mix the sum with the third placement using amplitude weights $\sqrt{2/5}$ and $\pm\sqrt{3/5}$. Only that aligned output earns a positive score. This is one fixed joint basis, involving controlled coherent gates. Three independent counters do not implement it.

Why reverse the sign? Coherence between two possible times can be supplied by a pair of registers alone. The opposite signs place competing demands on the same pair when the third register switches between full and empty. The [bound](robust-proof.md) checks all three divisions separately and proves that the −1/2 penalty is sharp. Replacing it by −.49 already permits a false positive.

## Worked example with all outcomes

Use the original resonant areas $(6,15,5)\pi/8$ from [28E](train.md), two equivalent empty oscillators and three fresh full sources. Each link has integrated angular coupling equal to the specified area divided by $\sqrt2$. The levels, matched energy $\hbar\omega$, reset-free sequence and probability rule are supplied. Keep the sources coherent through analysis. The receiver itself may be traced out.

| Ideal output | Fraction of all triples | Contribution to the mean |
|---|---:|---:|
| Aligned, one transfer | .485716 | +.121429 |
| Aligned, two transfers | .382757 | +.095689 |
| Orthogonal, one or two | .028064 | −.028064 |
| Zero or three | .103463 | −.051732 |

The standard quantum calculation propagates every occupation amplitude. An independent smaller calculation uses the two scalar blocks from [28E](train-state.csv). With one list of transfer times actually measured and then forgotten, the score is −.401552. The complete [readings](robust-data.csv) agree with the integrated port model to within $10^{-8}$ where applicable. The primary state agrees to $1.2\times10^{-16}$. These are simulated probabilities.

## Ways to get this wrong

* The [old fixed-cut witness](train.md) scores +.284337 on the target. A superposition $(|100\rangle+|001\rangle)/\sqrt2$ with a single chosen label and register 2 always empty scores **+.801694**. It fails the new test with −.066987. An overlap with the two exact target sectors also fails as a simple high-score criterion. The target gives .896537, whereas a single entangled pair can reach .920018.
* The first design script transcribed the first pulse as $3\pi/8$. The altered signs led back to the [stored state](train-state.csv), where the intended first area was $3\pi/4$. The [search log](robust-protocol.md) keeps that error. The corrected analyzer scores −.396871 on this wrong preparation. The original 28E data are unchanged.
* A record of which source transferred, changing the seed or using the previous equal-pulse example can all hide the effect. Negative scores are inconclusive. Using the wrong order of the port list implements a different operator. A label swap on the third register gives −.344445. The [adversarial table](robust-attack.csv) includes exact threshold states and 960 complex pure isolated factors, with the remaining pair optimized numerically in each case. The random challenge is only a check of the proof.
* The family in the proof permits other weights. A near-solution with $x=9/34$ and penalties .50 and .55 gives biseparable false positives of .01650 and .00332. Its exact minimum penalty is $9/16$. Larger penalties .58, .60, .625, 2/3 and 1 yielded progressively lower target scores. We retained the simpler quarter-point reading.

## What an experiment could reject

Prepare independent triples and commit to one analyzer before inspecting outcomes. Verify source levels, leakage, the three coherent register rotations, label assignment, off-diagonal phases, registration and score confusion on independent basis and interference standards. Include cross-talk and spectral leakage in the operator error budget. Bounds on basis probabilities alone do not certify the off-diagonal response. Any unflagged spurious transfer or calibration error must fit the stated mean bound. Flag invalid local levels and count conservatively. Log missing triples, empty and full outputs and every individual score. Calibration effort is extra.

Suppose registration is independent with probability .92 per triple. Given registration let a score sign flip with probability .02. Missing triples score zero under this design. The multiplier on the mean is $.92(1-2\cdot .02)=.8832$. Require further absolute mean error at most .010. Under biseparability the measured mean is then at most .010. The nominal signal is .121284 before that last allowance. On n independent trials with scores in $[-1,1]$, reject above

$$
.010+\sqrt{2\log(100)/n}.
$$

With **2,931 triples** the cutoff is .066057 rounded. Hoeffding's inequality gives size at most .01 and power at least .95 at the nominal preparation including the bounded bias. The calculation is $n=\lceil 2(\sqrt{\log100}+\sqrt{\log20})^2/(.8832 S_{\rm target}-.020)^2\rceil$. It is a sufficient count, not an optimal design. For a noisier predeclared preparation with the second link at .98 times nominal, independent Gaussian phase jitter .15 radians per register, additional third-register offset .15 and 3% maximally mixed noise, the ideal score is .115200. Planning for that case would require **4,499 triples** at the same size and power.

**If registration can depend on the outcome**, choose the conservative analysis before the trial. Give every missing triple −1. Replacing any hypothetical score by −1 cannot increase the sum, even when missingness selects the unfavorable outcomes. This requires a well-defined underlying calibrated score including sign error before erasure and the same bound on other measurement errors. The threshold formula still controls false positives under independent triples. At independent .92 registration under the target the expected score becomes .041284. The same conservative power calculation gives 66,357 triples. Arbitrary losses under the alternative offer no power guarantee. These are mutually exclusive designs, not multiple opportunities for rejection.

| Question | Independent preparations needed under specified response |
|---|---:|
| [Are two launches entangled?](when.md) | 59 pairs or 118 source passages |
| [Does the triple fail one fixed cut?](train.md) | 563 triples or 1,689 passages |
| Can any mixture of cuts describe the triple? | 2,931 triples or 8,793 passages |

For the simpler question, retain the first test. Use the third only for the stronger claim. A violation challenges biseparability given the trusted joint readout. It says nothing about faster propagation or discreteness of action in a classical field.

## Sensitivity, optimization and reproduction

In the [scan](robust-scan.csv), varying one control at a time, the ideal mean crosses zero at .54235 radians of independent Gaussian RMS phase jitter, .77423 radians of offset on the last register, or 19.82% white noise on 27 dimensions. At the stated calibration allowances the positive worst-case gap disappears earlier, at .48917 radians, .70446 radians or 16.55% respectively. These are predictions for this preparation and these error models, not universal entanglement thresholds.

[Optional design search](robust_design.py) used the [known fully decomposable witness method](robust-protocol.md), with score operator norm at most one. Two solvers found the following candidate target scores.

| Restriction | Clarabel | SCS |
|---|---:|---:|
| Pair observables in the listed invariant basis | .003519 | .003519 |
| Move a label with the transfer while fixing a shared occupied site | .124146 | .124146 |
| Preserve the ordered label list | .138583 | .138583 |
| General real matrices preserving the two total label counts | .138583 | .138583 |
| Chosen analytic operator | .137323 | .137323 |

The pair score is smaller than the bias allowance. The numerical searches give no impossibility theorem for a better pair experiment. The joint operator achieves about 99% of the largest score found. Its certificate is analytic on every cut. The simulations and solver searches used no observed trial data.

Replay [the numerical test](robust.py) and [figure](robust_plot.py) using the shared [instructions](README.md). For the optional search use a separate Python 3.12 environment with NumPy 2.3.5, SciPy 1.17.0, CVXPY 1.7.5, Clarabel 0.11.1 and SCS 3.4.0. Run <code>python3 -B Recoil/robust_design.py</code> and repeat with <code>--solver SCS</code>. Add <code>--typo</code> for the discarded input. The verifier uses no optimization dependency.
