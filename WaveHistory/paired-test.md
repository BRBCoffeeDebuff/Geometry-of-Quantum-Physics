# 27O · What the calibration can certify with finite data

[Reader](paired.md) · [Histogram theorem](paired-proof.md) · [Preset comparison](paired-protocol.md) · [Frozen decision](paired-choice.md) · [Code](paired.py) · [Plot](paired_plot.py)

## Meter and classical comparison

Use the same spatial and temporal mode and a fixed balanced receiver. At each trial select a sign fairly, turn the coherent probe along or opposite the selected reference axis and log the sign, measured field and any missed, clipped or invalid reading. Include all attempts. No target events enter the calibration. A future comparison to the target requires a blinded choice of source, identical apparatus, fresh settings and the same timing on target trials. The known input is a **state vector**, including all modes available to the meter. Hidden source tags and amplitude-dependent auxiliary pulses can invalidate this condition.

For the numerical example assume vacuum RMS one and probe field shift $2a\sqrt\xi$ in these units. The conventional output with meter efficiency $\xi$ has unit variance Gaussian noise and that signed displacement. It predicts the ordinary [27N score](four-proof.md#standard-prediction-and-a-separate-calculation) on one excitation at the meter input. A classical field with deterministic displacement plus a fresh isotropic normal vector with unit coordinate variances has exactly the same two probe laws at all phases. When given a zero-mean Gaussian classical input with those same variances and no displacement it has mean score 0.476662 approximately, and even its best arbitrary planar input cannot exceed $1/\sqrt2$ under ideal projection. Calling that input one excitation would be an extra prescription. No probe-only rejection of the classical theory is possible.

Measure pulse strength from the independently calibrated overlap, phase and mode purity, including any attenuation before the input plane. Validate receiver stability on shuffled repeated pulses. The stated strength interval assumes the two opposite pure probes have one fixed magnitude. Shot-to-shot variation or a mixed source requires a separate proof or an error budget for changes in probabilities. There is no free conversion between a meter's optical power reading and $a$. There is also no assumption that the target state's energy is known in joules. In the 95% control here the **meter** loses 5% on both calibration and target. In 27N loss before the meter could instead have been in the source. These are different calibrations.

## The one-score certificate

Let $h$ be the four-direction score, with value zero on invalid readings. Use $\lambda=5.10$, $w=h/(h+\lambda)$, $a_0=0.28$, $b(x)=\exp[-2a_0\min(x,3.25)]$ for magnitude $x\ge0$. On the sign-corrected reading $Y$ take the bounded score $Z=w(Y)(1-b(|Y|))$ for nonnegative sign and $Z=w(Y)(1-1/b(|Y|))$ otherwise. For signed probabilities $p,q$ at each magnitude,

$$
p(1-b)+q(1-1/b)\le p+q-2\sqrt{pq}.
$$

This follows by the arithmetic-geometric mean inequality. The exact normal ratio makes it tight before clipping. Every positive $b$ gives a valid bound for any meter. Integrate with respect to a dominating measure and use the [box constraint](paired-proof.md#the-region). This gives $E_C w\ge E Z/(1-c)$ for the normalized difference state. The weighted Cauchy–Schwarz inequality from the proof gives

$$
t^2\le (E_T h+\lambda) E_C[(h+\lambda)^{-1}]
=(E_T h+\lambda)(1-E_C w)/\lambda.
$$

For a lower limit $m$ on $E Z$, use $a=0.2802$ to minimize both $t^2$ and $c$ over the allowed interval. Thus

$$
E_T h\ \ge\ \max\left(0,\lambda\left[\frac{t^2}{1-\max(0,m)/(1-c)}-1\right]\right).
$$

Use this only for consistent data. The bound is one-sided and uses no inversion of a noisy histogram. The score depends on the calibrated reading, so actual digitization within the common meter is allowed. The quoted bias is for changes in the expectation of $Z$ between the modeled and sampled procedures. Validate that budget independently.

## Uncertainty and reproducibility

The [prespecified decision](paired-choice.md) uses a total one-sided size of 1% and the conditional second-moment method. If $Z$ lies in $[l,u]$ put $R=u-l$, $B=\max(l^2,u^2)$, $x=\log200$. For $n$ independent identically distributed launches define

$$
V=\overline{Z^2}+B\sqrt{x/(2n)}, \quad
m=\bar Z-\sqrt{2Vx/n}-2Rx/(3n)-10^{-5}.
$$

Hoeffding bounds underestimation of the true second moment with probability at most 0.005. Bernstein with the true second moment as a variance bound gives another 0.005 upper tail. On the intersection one can replace the true second moment by $V$ by monotonicity. This argument requires no independence of the two estimates. $m>0.01807777632\ldots$ is the sole criterion for predicting a target mean above 0.71861615.

For 95% power assume the actual second moment is at most 0.006 and the actual mean at least the nominal design mean minus $10^{-5}$. Use the two opposite tails with $y=\log40$. In the decision bound replace $V$ by $0.006+B(\sqrt{x/(2n)}+\sqrt{y/(2n)})$, and $\bar Z$ by the assumed minimum minus $\sqrt{2(0.006)y/n}+2Ry/(3n)$. The smallest sufficient integer for these bounds is **570,192**. [Power](paired-power.csv) · [Design calculation](paired_design.py) · [Values](paired-design.csv). The assumed moment ceiling is for power only. The coverage calculation estimates the second moment from actual data.

Each simulation uses two million launches, seed 271500, with independent random signs and normal noise. The broken control gives ordinary calibration records but reads a separate source label on target trials and reports zero. No misses were generated. No target trials are needed to calculate the certificate. [Score sums and errors](paired-test.csv) · [Histograms with both tails](paired-data.csv). The primary sampling standard error of $Z$ is 0.0000486.

| Calibration | Lower bound inferred | True score in the simulation model | Result |
|---|---:|---:|---|
| Unit efficiency | 0.74354 | 0.76436 | Above comparison |
| 95% | 0.70210 | 0.74998 | Inconclusive |
| 90% | 0.66297 | 0.73559 | Inconclusive |
| 50% | 0.28749 | 0.62051 | Inconclusive |
| Meter learns source label | 0.74119 | 0 | False extrapolation |

Only the first row is primary. The range-only Hoeffding lower prediction of 0.70330 fails even there. It is recorded as an alternative error calculation. Actual preparation of one excitation and an independent experimental comparison would have to receive separate error allocations. No comparison with observed one-photon data has been made here.

## Independent deterministic checks

[Five bin widths](paired-envelope.csv) from 0.5 to 0.001 include a tail bin after six. The peak at 1.5 is an edge, so endpoint scores bound the whole bin. At $a=0.28$ and unit efficiency the outer intervals shrink from $[0.61956,0.88408]$ to $[0.75246,0.77659]$ rounded out. [Two meters for the same midpoint scores](paired-bins.csv) at width 0.02 give 0.752657 and 0.776356. These are different meters that agree on both full **binned** probe histograms. Their output densities in the plot are histograms divided by bin width.

For every outer endpoint the code constructs three-dimensional effects by congruence from the proof. The largest numerical negativity is below $7.0\times10^{-12}$, the largest identity discrepancy below $5.4\times10^{-11}$ and the largest calibration error below $6\times10^{-17}$. An independent [constrained solver](paired-optimizer.csv) optimizes the two square-root probability vectors simultaneously without the allocation rule or scalar multiplier. Across twelve five-bin cases its objective agrees within $9\times10^{-14}$, against a prespecified $10^{-8}$. Separate controls cover empty bins, atoms and impossible perfect sign discrimination.
