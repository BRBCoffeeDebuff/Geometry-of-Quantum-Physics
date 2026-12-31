# 36W · A finite phase-sensitive synthesis

[Read first](prepare.md) · [Norm estimate and preparation proof](prepare-proof.md) · [Frozen test](prepare-protocol.md)

## Which record?

In the pre-loss coordinates take a pair of modes with common occupations $n,n$ and coefficients $\sqrt{1-p}\,p^{n/2}$, $p=.36$. Retain the first arm. Mix the second with the coherent amplitude $\beta=\mp i\sqrt p$ in an equal splitter, sum then difference. If the ideal occupation test gave one and zero in these outputs, only vacuum and single input terms would survive. The unnormalized remote vector would be
$$
\frac{\sqrt{1-p}\,e^{-p/2}}{\sqrt2}\left(\beta|0\rangle+\sqrt p|1\rangle\right).
$$
Thus the target is $(|0\rangle\pm i|1\rangle)/\sqrt2$, with [ideal acceptance](prepare-ideal.csv) $p(1-p)e^{-p}=.160745$. The reference amplitude in the measured units is $\sqrt a\,\beta$.

Replace each ideal test by a comparison from the [proof](prepare-proof.md#two-blanks-compare-occupations). For the one test supply a partner from a second pair with parameter $\lambda$ and require its herald to click. For the zero test supply vacuum. Demand quiet on all four amplified outputs. Finally ask if the retained signal leaves the receiver quiet against measured displacement $i/2$. The **primary event** is all six bits together. Keep every attempted preparation in the denominator. The ideal conditional last-bit prediction at transmission $a$ is $e^{-1/4}[(2-a)/2+a/8\pm\sqrt a/2]$. The finite comparison effects give the different rates below.

## Predeclared decision

With $a=.5,G=4,\lambda=.1$ the [finite predictions](prepare-data.csv) are .000576904 and .000331724 per launch. The prepared state before loss has target weight .77927 in either case. The five-bit preparation rate is .000687139. Dephasing the retained state in the number basis gives .000453907 in both cases. This is an ordinary quantum interference test. A classical lottery over the corresponding number alternatives with the same optical registration law also loses the sign. An ordinary coherent-wave mixture cannot realize the ideal single-containing target with finite support. An intensity-only model needs its own detector law.

For a single blind fixed sign, choose plus above .000454314. With independent trials and bias at most $.01$ times the gap, the [required sample](prepare-test.csv) is **339,854 launches**. The binomial Chernoff error in each direction is bounded by $\exp[-n D(t\|q)]$ with $D(t\|q)=t\log(t/q)+(1-t)\log[(1-t)/(1-q)]$, $t$ the midpoint and $q$ the corresponding rate shifted toward it by the bias. Use the smaller exponent and risk .01. The result can challenge these two calibrated phase prescriptions only. No other setting is confirmatory.

Calibrate the pair parameters and background on independent windows, check the phase through the two interferometers against the same reference, and measure gain, axis, losses, herald dark probability, recovery time and mode mismatch separately. Include missed windows and detector correlations. The total adverse error allowed is only $2.452\,10^{-6}$ in the raw probability. If exceeded, the rule is withdrawn. No such laboratory precision has been established.

## Costs and controls

| $a=.5$, gain | Auxiliary $\lambda$ | Accepted per launch | Pre-loss target weight | Measured target weight |
|---:|---:|---:|---:|---:|
| 4 | .1 | .00068714 | .77927 | .72150 |
| 32 | .01 | $2.1613\,10^{-8}$ | .99359 | .85080 |
| 128 | .001 | $8.5102\,10^{-12}$ | .99953 | .85338 |

Even with ideal preparation the transmitted target weight would be $(1+\sqrt a)/2$. Finite imperfect inputs need not be ordered by this transmitted score. The scale for two comparisons and one herald is $p_H C^2$, decaying as $\lambda/G^4$ at fixed positive transmission in the joint limit. An independent dark probability $d$ at the herald changes the probability of a click at occupation $n$ to $1-(1-d)(1-a)^n$. At fixed $d>0$ the accepted auxiliary tends to vacuum as $\lambda\to0$. At $G=128$, $\lambda=.001$, $d=.001$, the pre-loss target weight falls to .57630. This is a failure of this limiting construction under background.

## Independent checks

Run [prepare.py](prepare.py) and [prepare_plot.py](prepare_plot.py) as in [Replay](README.md#replay). Deterministic, absolute target $10^{-8}$. Held-out transmission .85 and ideal readout included.

* [Kernel](prepare-kernel.csv) expands the bivariate generating function by recurrence through index 47 and compares the averaged herald column with the closed geometric sum and [36V's thermal response](latent.py). The finite maximum column errors are diagnostics. The analytic bound is uniform.
* Launch the reference as two displaced outputs and add the idler excitations by creation operators. Independently sum the binomial assignments at total occupations through ten. This check caught an initial double application of the coherent normalization, giving .55814 in place of .66822 for the zero amplitude. Splitting the exponent equally between the two output waves restores the correct input norm. The regression assertion remains.
* Condition on the rescaled diagonal tests, store the retained density calculation, apply each possible number of lost excitations by binomial Kraus amplitudes and evaluate the final displaced quiet probability. Check the ideal acceptance, final rate and pre-loss overlap separately.
* [Cutoff](prepare-cut.csv) increases the total occupation entering the sum/difference splitter from 8 to 48. The omitted weight is $p^{N+1}+\sum_{n=0}^N(1-p)p^n\Pr(\mathrm{Poisson}(p)>N-n)$. The effect is diagonal in the two output occupations and preserves their total, so the missing contribution is positive. Its trace is bounded by this weight times the physical scale on the tested settings. Normalized target errors are bounded by the omitted weight divided by the included rescaled trace. The primary final cutoff bound is below $10^{-12}$.

The only required nonclassical preparation in this comparison comes from repeatable powered stretches under the assumptions of 36V. All comparisons use the established optical formulas. Neither deterministic universal control nor a physical origin of the action scale follows.
