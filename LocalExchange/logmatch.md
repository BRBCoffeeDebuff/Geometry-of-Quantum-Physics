# 64D · Use the spectrum itself as the test

[Index](README.md) · [Prior work and test design](logmatch-protocol.md) · [Program](logmatch.py) · [Data](logmatch-data.csv) · [Mesh](logmatch-steps.csv) · [Correlation](logmatch-series.csv) · [Replay](README.md#replay)

Draw the expected energy pattern for a single mark. A pulse with two narrow colors gives two peaks. Give each measured energy a score between zero and one equal to the height of the drawing at that energy. Give zero to a missed read and to every launch with a count other than one. **Average over every launch.**

On a logarithmic scale a different action per mark slides both peaks by the same distance. Exact alignment wins. A shift by one whole peak spacing can line up one color with the other, so an estimate of accuracy must include the smaller peaks in the right panel.

![A change of scale slides both peaks. The response has secondary maxima a whole peak spacing away](logmatch.png)

## Assumptions and preparation

Keep [64B](colorcost.md), a calibrated Poisson mean $\mu>0$ and no silent energy, verified separately by the [quiet test](twoprices.md). The new control is the ability to identify **exactly one** count. A single binary click cannot generally supply this. On $N=1$ the energy is distributed as $J\Omega$, with $\Omega$ drawn from the known normalized action spectrum and $J$ independently drawn from the unknown payment law. No time or frequency of that mark is otherwise available.

Independently specify the target action $d>0$, reference angular frequency $\omega_*$ and distribution of the instrument's additive error $\xi$ on a log scale. Thus the recorded positive energy is $Y=E e^\xi$. Require errors independent of the incident color and payment, and map a zero deposit to zero. Let $g$ be the bounded density of $\log(\Omega/\omega_*)+\xi$ including the instrument blur. A spectral stop or saturation is not generally described by this model. Raw readings erased without replacement can still be handled below.

## The comparison

On one count and $Y>0$ set
$$
 S=\frac{g(\log[Y/(d\omega_*)])}{\|g\|_\infty}.
$$
Use zero otherwise. Conditional on $J=j>0$ and one count, its expectation is
$$
 K(t)=\frac{\int g(x)g(x+t)dx}{\|g\|_\infty},\quad
 t=\log(j/d).
$$
Set the expected score for a zero payment to zero. The loss from misalignment is a squared distance,
$$
 K(0)-K(t)=\frac{\int [g(x)-g(x+t)]^2 dx}{2\|g\|_\infty}.
$$
Only $t=0$ gives zero, since a periodic nonnegative integrable density on the line cannot have integral one. Translations are continuous in $L^2$ and the overlap tends to zero at infinity by approximation with compactly supported functions. For every $u>0$ the gap $G_u=K(0)-\sup_{|t|\ge u}K(t)$ is therefore strictly positive. This is ordinary [matched filtering](logmatch-protocol.md) applied to possible changes of payment.

With $p_1=\mu e^{-\mu}$, equality $\mathbb E S=p_1 K(0)$ forces $J=d$ almost surely. More generally
$$
 \Pr(J\notin(d e^{-u},d e^u))\le
 \frac{p_1 K(0)-\mathbb E S}{p_1 G_u}.
$$
The bound is sharp with only this score available, up to the cap at one. Mix the target with an amount attaining the largest shifted peak outside tolerance. Any selective removal of readings that simply gives the affected launches score zero can only increase the upper bound. It may make an ideal receiver fail a two-sided calibration test. False classifications increasing the score require their own error allowance. Altering the incident spectrum or the detector response after calibration can also move the maximum.

## Two equally strong peaks

Use $d=\omega_*=1$, $\mu=1$. Prepare equal action in two intervals in log frequency of width $w=0.2$, centered at 0 and 1, with uniform action per log frequency. Add independent uniform log error on $[-h,h]$, $h=0.02$. The template divided by its maximum consists of two trapezoids. Each has a plateau of width $w-2h$ and two linear ramps of length $2h$. Integrating its square gives $K(0)=1-2h/(3w)=14/15$.

For shifts between $2h$ and $w-2h$ the central correlation is $1-|t|/w$ by averaging shifted rectangles over the symmetric blurs. Each isolated peak in the correlation decreases away from its center. This follows by writing either trapezoid as a superposition of centered intervals, whose pairwise overlap is nonincreasing under increasing separation. The peaks do not overlap in this example. At $u=0.12$ the central wing is 0.4 but the secondary peak at shift one is $K(0)/2=7/15$. Thus $G_u=7/15$. Treating only small shifts would overstate the evidence.

| Change to the payment or readout | Mean score per launch |
|---|---:|
| Unit payment | 0.34335 |
| Multiply by $e^{0.1}$ | 0.18394 |
| Multiply by $e$ | 0.17168 |
| Zero or the three-payment mixture from [64C](twoprices.md) on this new spectrum | 0 |
| Unit payment, twice the log error, correctly recalibrated | 0.31883 |

If the measured score agrees with the ideal center to within total one-sided uncertainty 0.012, meaning a lower confidence limit of at least $0.343354-0.012$, at most about 7% of marks can lie outside the factor $e^{\pm0.12}$ under the other exact calibrations. The method uses the same spectral density supplied to standard quantum optics. It neither predicts $d$ nor establishes discreteness of a wave from this drawing.

## Failure cases and reproduction

Run **python3 -B logmatch.py**. The [direct overlap integration](logmatch-steps.csv) agrees with exact integration of affine products to $10^{-8}$ after refinement. [Shifts](logmatch-series.csv) include both secondary peaks. In [100,000 simulated launches per row](logmatch-data.csv), seed 64004, errors relative to the specified predictions were below 0.0022. The very small nonzero numerical result for the triangle is roundoff at disjoint supports.

For the shifted model $t=0.1$, erasing all readings except those at the top of the template gives a conditional mean of **one** among survivors. The score per original launch drops to 0.14715. Conversely replacing 20% of nonsingle launches by fake single readings at the top raises the predicted score from 0.18394 to 0.31036. Count certification matters.

Use an energy measurement on each launch and a separately validated one-count flag. Check instrument response with known narrow lines at both colors and between them. Include source drift, gain drift, timing windows, missed and multiple events, dark readings and recovery in the score calibration. With 100,000 independent trials per row and 0.003 systematic allowance, a discrepancy above 0.012 has sampling risk at most $2e^{-16.2}$ for one specified response, or at most $28e^{-16.2}$ across all fourteen planned and control rows. The one-sided tail inference uses a lower score limit with all uncertainties included. The price of a sharper test is a calibrated analog profile, small fractional errors and a separately established count law.

The next question is whether the same alignment comparison can penalize silent payments and groups of reports directly.
