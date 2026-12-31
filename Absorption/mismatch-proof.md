# 30Y · Control of relative phase error by the measured tail

[Example](mismatch.md) · [Prior work and frozen comparison](mismatch-protocol.md) · [Code](mismatch.py)

## The failure at arbitrarily small error

Use the [30X scores and dimensions](grid-proof.md). The early reading is along $\theta$, the late reading along $\theta+\delta(\theta)$ after nominal phase correction. Let $|\delta|\le D$ with no dependence on the unknown state. In this proof D is the maximum relative angular error, not Dawson's integral. Put $X=(y-e)/\sqrt2$ and $Z=(y+e)/\sqrt2$. A constant shift can be attributed to a different fixed late mode. A shift that varies across the menu can act differently on the same input wave.

Take a product of coherent states with equal displacement $(H,0)$ on both sites, at scale $A=.70$. These can be obtained by passive splitting of a bright auxiliary wave. For $b=.06$, $L=.76$, choose

$$
x_* = 1.5\sqrt{L+A},\qquad
H=\frac{\sqrt2\,x_*}{2Db},\qquad
\delta(\theta)=\frac{2Db\sin\theta}{b^2+\sin^2\theta}.
$$

The relative error never exceeds D. The mean of X is $m=H[\cos(\theta+\delta)-\cos\theta]/\sqrt2$. It differs from $-x_*\sin^2\theta/(b^2+\sin^2\theta)$ by at most $HD^2/(2\sqrt2)$. The latter bound vanishes as D tends to zero. The quadrature noise variance remains $A/2$. Thus at each angle the conditional mean of the score is $L f_{L+A}(m)/(L+A)$ by Gaussian integration. At the specified menu the numerical average is −.24524, against +1.04110 at perfect matching. There is no uniform continuity over arbitrary displacements.

Even the sign failure in the small-D limit can be checked without numerical integration. Where $\sin^2\theta\ge 9b^2$, the limiting argument in units of $\sqrt{L+A}$ lies between 1.35 and 1.5 in magnitude. By [30X](grid-proof.md) the largest value of $f_1$ on that interval is at an endpoint. At $z=1.35,1.5$ use
$D_{\rm aw}(z)\ge z e^{-z^2}\sum_{k=0}^7 z^{2k}/[k!(2k+1)]$ for Dawson's integral. The exponential series with its geometric tail after term 12 gives $e^{z^2}<6.19,9.49$ respectively. Both endpoint scores are below −.5. The remaining angles have fraction at most $2\arcsin(.18)/\pi+1/8192<.116$ on the nominal menu. Even giving each of those a score of 2 leaves a negative average bounded away from zero, before multiplying by $L/(L+A)$. The exact quantitative example only needs the displayed finite sum. No approximation in D is used to compute the table.

## Bound the amount of large displacement, not its energy

For the lower exclusion use the two-mode Husimi distribution at any candidate $a\le A$. For the upper exclusion rescale both modes to $B=1.25$ as in 30X. This decreases the magnitude of each physical reading by the factor $\sqrt{B/a}$ for $a\ge B$, so the auxiliary tail at B before blurring cannot exceed the unscaled measured tail. It increases the concentration score. A passive mixture of mode projections measured along different local axes remains a pair of commuting readings. Adding independent vacuum noise to both coordinates then mixing is equivalent to mixing and then adding independent noise. This applies even for entangled modes.

Let $\beta$ be the probability in the positive two-mode representation that the late vector has length at least $R=20$. For each such vector a uniform axis has probability at least $2/3$ to give absolute projection above 10. This is the fraction with absolute cosine above 1/2. The menu, with $M=8192$, common error $\epsilon=.000020$ and additional $D=.000003$, gives probability at least

$$
h=2/3-2[1/(2M)+(\epsilon+D)/\pi].
$$

This uses the variation two of an interval indicator on a circle, or a direct count of points near its two endpoints. The Husimi projection equals a physical reading at the tested or rescaled value plus independent normal noise of variance at most B/2. If the physical magnitude is at most six and the added magnitude is at most four the projection cannot exceed ten. Consequently, if alarm probability is at most .0001 and unreported exceedance probability at most .000001,

$$
\beta\le
\frac{.0001+.000001+2\Phi(-4/\sqrt{B/2})}{h}
<.00015217 .
$$

No claim is made about a maximum radius or the mean square of the tail. [Rare pulses](mismatch-rare.csv) can increase the mean action without limit at fixed probability. For classical pre-existing fields use their own positive measure, with no auxiliary Gaussian.

## From that probability to the two score bounds

Compare the auxiliary functions used in [30X](grid-proof.md#a-positive-measure-for-the-bound) at each late vector under its actual and nominal directions. On the short part of the ensemble each mixed projection changes by at most $RD/\sqrt2$. On the rest use the range of the auxiliary function. For the lower test its absolute derivative is at most $L\sqrt\pi/(L-A)^{3/2}$ by differentiating the cosine integral and integrating $Lk^2\exp[-(L-A)k^2/4]$. Its range has width at most $4L/(L-A)$. For the upper test maximize the derivative of the adjusted Gaussian. The corresponding estimates are $\sqrt{2s/\mathrm e}/(1-sB)$ and $1/\sqrt{1-sB}$, with $s=.5$.

| Error allowance in the mean | Lower | Upper |
|---|---:|---:|
| Common angular menu | .010246 | .000221 |
| Small radius, relative error | .003889 | .000069 |
| Large radius, bounded range | .007710 | .000249 |

The [unrounded bounds](mismatch-test.csv) give small-scale mean at least −.021844 and large-scale mean at most .785002 before further readout bias. This argument uses the measured late component, whose axis moves relative to the first. A common calibration error was already charged to the menu. Predetermining the two axes independently of the mode state and of the actual readings is essential. An unknown local gain law is not included in the angle estimate.

## One test, no rejection of individual pulses

Use 262,144 independent identically distributed pulse pairs and independently randomized directions. Retain both raw projections, the common angle and every overflow. Set an alarm for $|y|>6$ including saturations. Independently validate the missed-alarm budget using injected strong fields in both signs. Test linearity, gain ratio, pairing and both reference axes. Include all uncertainty outside the angular model, including any score clipping on saturation, within .005 absolute bias per mean. The assumed limits are demanding. If the amplifier can hide arbitrarily bright launches without reporting an overflow, no such guarantee has been established.

1. If more than four alarms occur, report no endpoint exclusion.
2. Otherwise use **all** the readings. Reject $a\le.70$ for the lower mean below −.044. Reject $a\ge1.25$ for the upper mean above .800.

If the actual alarm probability exceeds .0001, probability of passing step 1 is at most $\Pr[\mathrm{Bin}(262144,.0001)\le4]$. Otherwise the population bounds above hold. Use ordinary unconditional Hoeffding tails for the two scores, with ranges 4 and 1. No assumption of independence of the scores and alarms is involved. [Alarm bounds](mismatch-tail.csv) and [score bounds](mismatch-test.csv) sum conservatively to family size below .000065. For the .95 forecast the leaked fraction is at most $.95(D/2)^2$ by 30W. The effective spare occupation w gives Gaussian-score mean $(1-sw/(1+s))/\sqrt{1+s}$. Include .005 adverse bias and true alarm probability up to .000002. The probability of five or more alarms is below .000214, and the combined power exceeds .99978. The two earlier designs and 30V–Y together would incur nominal family size below .0018 plus calibration risks.

[Reproduction](README.md#replay) uses mismatch.py and mismatch_plot.py. [Angular sums](mismatch-data.csv) from 512 to 16,384 points agree with adaptive integration to $10^{-12}$ for the smooth score, including both held-out errors. Direct subtraction versus a sine product agrees to $2\times10^{-10}$. The discontinuous alarm at the **means** in this table is a diagnostic, distinct from noisy recorded flags. [Sampled readings](mismatch-sample.csv) use seed 3002501. Three planned comparisons of bounded sample means use simultaneous 99% Hoeffding radii. The bright conditional simulation comparison uses the sampled angles as fixed inputs. The silent alarm variant deliberately violates the monitor guarantee while retaining exact score readings.
