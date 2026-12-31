# 66P · Two half pulses and one full pulse

[Index](README.md) · [Prior work and test design](blankcurve-protocol.md) · [Program](blankcurve.py) · [Data](blankcurve-data.csv) · [Sectors](blankcurve-sectors.csv) · [Checks](blankcurve-check.csv) · [Trials](blankcurve-trials.csv) · [Replay](README.md#replay)

Can we test the interaction with a laser instead of preparing exactly two photons? Give the receiver the same total light in two ways. Use one full pulse and one empty slot, or two half pulses. Start afresh before **every** slot. Ask how often both slots finish blank.

If photons act independently with a fixed efficiency, the two methods tie. Let the efficiency wander randomly from shot to shot, with the same distribution for every setting. Then concentrating the light can only **increase** the chance of two blanks. The one-step junction gives **4.69 to 4.87 fewer double blanks per thousand blocks** at the early read time. A detector that becomes more efficient with intensity can do that too.

![Response by photon number and double blank difference as a function of strength](blankcurve.png)

## The simple comparison

Suppose a slot of coherent mean $x$ stays blank with probability

$$
 B(x)=\mathbb E[Ae^{-Hx}],
$$

where $0\le A\le 1$ includes the chance of avoiding a false light and $H\ge0$ includes attenuation and efficiency. A common joint distribution permits correlation of $A$ and $H$. It can also absorb common multiplicative calibration noise. Slots are independent. Cauchy–Schwarz gives

$$
 W(x)=B(0)B(2x)-B(x)^2\ge0.
$$

Equivalently, divide by $B(0)^2$ when positive to get the variance of $e^{-Hx}$ under weighting by $A$. The ladder of [66N](tallmark.md) with a yes-or-no display gives zero for a fixed efficiency. Equally probable efficiencies .2 and .6 give $+.00659$ at $x=.5$ with $A=.99$. If $H=.35+.05x$ on this interval the answer is $-.01663$. The last example dispenses with one common distribution. Thus even a large violation need not be a quantum effect.

## Calculation for the blocked link

Take the [66O](blockedpair.md) site-0 preparation at $s=.8$. Number conservation and the material readout kill cross terms between total-number sectors. With $b_n$ the chance of a blank before independent dark events,

$$
 B(x)=.99 e^{-x}\sum_{n\ge0} b_n x^n/n!, \qquad
 W(x)/.99^2=x^2(b_2-b_1^2)+O(x^3).
$$

The leading term alone is insufficient for a finite pulse. The [sector calculation](blankcurve-sectors.csv) gives $b_1\simeq .60546$, $b_2\simeq .33613$ and a rise from roughly .04390 to .05691 between five and six. Thus even monotone response to photon number can fail at a fixed transient read time.

**Wall error.** Retain the two side states and chain sites $-L$ to $L$. In a normalized $n$-photon state of the truncated system let $U_k$ be the square root of the expected number on sites $j\ge k$ for $1\le k\le L$. Only one bond changes that number. Its current in absolute value is bounded by twice the product of the square roots of the two endpoint populations, by Cauchy–Schwarz and the norm-one shift at the junction. Thus

$$
 |(U_k^2)'|\le2U_kU_{k-1},\quad U_0=\sqrt n,
 \quad U_k(s)\le\sqrt n\,s^k/k!.
$$

Integrate first for $\sqrt{U_k^2+\epsilon}$ and take the limit. Initial exterior populations vanish. The same argument applies on the negative side counting sites $j\le-k$, with the side states excluded. Acting on this truncated solution, the missing bonds create particles in two orthogonal empty exterior sites. The norm of the discrepancy is at most $\sqrt{2n}\,s^L/L!$. Duhamel integration bounds the state error by $\sqrt{2n}\,s^{L+1}/(L+1)!$. Double this for probability error. With $L=7$ and $1\le n\le6$ we round the prefactor up to 8, giving less than .00003329. This controls the infinite system independently of agreement between box sizes.

**Arithmetic.** A monomial $\prod_j(a_j^\dagger)^{m_j}|0\rangle/\sqrt{n!}$ has norm squared $\prod_j m_j!/n!$. A hop out of $j$ multiplies its coefficient by $m_j$ times the hopping entry. Sum integer powers in these orthogonal coordinates, omitting states with two or more on the right. At $s=.8$ the scaled time-generator entries are rational with denominator 625. The degree-52 state remainder is bounded by $(2.2ns)^{53}/53!$ as in 66O, giving probability error under $10^{-15}$ here. A separate sparse exponential uses normalized occupation vectors and square roots. Differences on this box are below $10^{-9}$.

**Photon tail.** For $0\le z\le1$ enclose $e^{-z}$ by the alternating partial sums through degrees 21 and 20. Include the full unused Poisson mass as possible blank or light. It is at most .00008325. Rational bounds at $x=.5$ give

$$
 .8096689\le B(.5)\le .8096959,\quad
 .6573158\le B(1)\le .6574400,\quad
 -.0048647\le W(.5)\le-.0046982 .
$$

The table uses the unrounded intervals, including the exactly known vacuum. The graph uses the upper bound of the link curve.

## Instrument budget

Independently randomize the two block types. Prepare the same normalized mode, latch the bit at the prescribed time, measure and reset. Calibrate the **ratio** of mean intensities, waveform, loss and clock, dark probability, correlations between slots and any missing readouts. The absolute mean is also needed to compare with the link. Count all blocks. Score one for two confirmed blanks and zero otherwise. With 15 million independent blocks in each arm and adverse error on $W$ bounded by .0005, reject the common mixture for a difference below −.002. The one-sided Hoeffding bound is $e^{-33.75}$ and the link miss risk is at most $\exp[-15\,000\,000(.0046982-.0025)^2]$. Simulated blocks use the interval midpoints as illustrative probabilities and give −.004824. They are separate from the analytic enclosure.

This costs 60 million slots and demanding calibration. It eliminates the pair source requirement, with a much smaller signal. The [outgoing coincidence comparison](tallmark.md) is preferable when the transmitted light is accessible. The test concerns receiver dynamics using standard coherent states. It supplies neither the origin of the photon nor a universal action scale.
