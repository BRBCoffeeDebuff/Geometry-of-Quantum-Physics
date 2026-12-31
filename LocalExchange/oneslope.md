# 64M · Can we check one action without supplying its value?

[Index](README.md) · [Prior work and test design](oneslope-protocol.md) · [Program](oneslope.py) · [Data](oneslope-data.csv) · [Ideal limit](oneslope-limit.csv) · [Replay](README.md#replay)

Take pulses of two colors and send each whole pulse at random to one of two energy meters. Suppose the meters may save light. We want to find out whether dividing each delivered energy by its angular frequency gives the same answer across the run. **We do not tell the estimator what that answer ought to be.**

After each launch add up all energy readings to date and divide by all the corresponding frequencies added together. Use this ratio to predict the next arrival. Subtract the prediction on the side selected by the physical switch. If these signed errors stay small, we can limit how much the actual energy per angular frequency varied, even allowing the meters to save energy. The key is that a new input cannot know which way the sign will go.

![An action that repeats every octave and a constant action agree at 1 and 2, while differing by 30 percent at the intermediate test frequency](oneslope.png)

Two cautions matter. A ratio that stays steady within one run can change between runs. And perfect agreement at two colors can miss the orange curve above. A universal constant is a much stronger claim.

## What is being certified

Each gate $j$ has known positive angular frequency $w_j$, true finite nonnegative energy $T_j$ committed before the fresh fair switch sign $s_j$, and action $J_j=T_j/w_j$. This scalar denotes action per prepared pulse. The quarter-turn of a wave is a different operation. Frequencies and energies below use fixed, independently calibrated units. For finite bandwidth an energy divided by carrier frequency is only an approximation to spectral action. We need narrow modes with independent error accounting.

Let $W_k=\sum_{j\le k}w_j$, and $m_k=\sum_{j\le k}T_j/W_k$, with the denominator outside the sum. Seek the relative spread
$$
 v=\frac{1}{m_N}\sqrt{\frac{\sum_j w_j(J_j-m_N)^2}{W_N}}.
$$
This is the frequency-weighted coefficient of variation in this run. It gives positive weight to every pulse. Zero energy is retained. The two actual meters can store at most one energy unit apiece. Bound absolute unobserved flows and errors across both meters in each block of $n$ launches by $e=.0001n$, including quiet gates, timing, loss, recovery and work. An invalid reading prevents certification. Define
$$
 f_k=\frac{\text{sum of readings through gate }k}{W_k},\qquad
 |f_k-m_k|\le b_k=\frac{2+e\lceil k/n\rceil}{W_k}.
$$
The initial and final stocks cost two units jointly. The whole budget for a partly observed block is allowed. Report $f_N\pm b_N$ as an interval for the mean.

## A same-run check

Start predictions at gate two. The first gate is included in $f_1$. For all later gates use $z_j=T_j-w_j f_{j-1}$. At each block start reset the mathematical sum to zero. Add measured first minus second meter energy and subtract $s_jw_j f_{j-1}$. Omit only the very first gate from this walk. Denote measured endpoints by $x_b$ and measured positions before steps by $x_{j-}$. Set
$$
 d=2+e,\quad h=d+\max |x_{j-}|,\quad
 \alpha=1/(32d^2),\quad
 Q=\frac{\sum_b(|x_b|+d)^2+\log(100)/\alpha}{1-2\alpha h^2}.
$$
For a positive denominator, [64L, Eq. (1)](twoerrors.md#the-two-identities) with negative sign bounds $\sum_{j\ge2}z_j^2\le Q$ except with probability at most .01. Use the actual equipment records as history. Each residual coefficient is fixed before the fresh sign. Unknown arrivals, meter memory and the evolving estimate are all permitted. Substituting the final fitted ratio in the same proof would invalidate that step.

Now expand the squared deviations after adding one datum to the previous weighted mean. The old residuals have weighted sum zero. Hence the [standard weighted update](oneslope-protocol.md)
$$
 \sum_j w_j(J_j-m_N)^2=
 \sum_{j\ge2}\frac{W_{j-1}}{W_j}w_j(J_j-m_{j-1})^2.
$$
Insert $J_j-m_{j-1}=z_j/w_j+(f_{j-1}-m_{j-1})$. The triangle inequality in this weighted Euclidean length gives the final limit
$$
 \boxed{
 v\le\frac{\sqrt{Q/\min_j w_j}+
 \sqrt{\sum_{j\ge2}w_j W_{j-1} b_{j-1}^2/W_j}}
 {\sqrt{W_N}(f_N-b_N)}
 }.
$$
Require both denominators positive. The terms under the two square roots in the numerator have units energy squared divided by angular frequency. The ratio is dimensionless. Only the comparison at fixed rates has the stated probability guarantee.

## How the design performed

Use 128 blocks of 8,192 pulses with frequencies alternating between 1 and 2. Run **python3 -B oneslope.py**. The [same-run estimates](oneslope-data.csv) use seed 64013. The variance recurrence agrees with direct calculation within $10^{-9}$ times one plus the unnormalized squared deviation. The primary goal is an upper limit below 5%. Claim no more than one primary certification. Other examples are controls.

* A source delivering action .83 gives a fitted mean $.83000\pm .000068$. The first, looser calculation replaced the factor $W_{j-1}/W_j$ by one in the second term. It gave **5.064%**, failing the target. Retaining the exact factor gives **4.913%**. This tightening is a deterministic consequence of the same confidence event. It uses no new rate, fit or data selection.
* [An independent limit for every switch sequence](oneslope-limit.csv) is 4.927% under the ideal preparation and lossless readings. All signed residuals vanish and $h=d$. For the second term use $b_k\le d/W_k+e/n$ since $W_k\ge k$. The squares of the weights on $d$ sum to $\sum_{j\ge2} w_j/(W_{j-1}W_j)=1/W_1-1/W_N$. The remaining norm is bounded by $e\sqrt{2N}/n$. This establishes ideal power one.
* Two simulated stores paying only in eighths while retaining the remainders gave 4.990%. A different constant of 1.42 also passed. A single random multiplier common to a run passed at 1.0375. This verifies no particular universal value.
* A fixed **energy** despite alternating colors, independently fluctuating amounts and 1% missing arrivals all gave inconclusive upper limits. A nonpositive denominator is no evidence for or against a sharp law.

## Counterexamples and physical meaning

For $w$ in the chosen units take
$$
 J(w)=.83[1+.15(1-\cos(2\pi\log_2 w))].
$$
The corresponding energy doubles at every octave. This example mimics a constant at 1 and 2 and gives 30% more action at $\sqrt2$. Adding that carrier raised the simulated true relative spread to 12.77%. The upper test became inconclusive. A separate lower comparison is needed to **reject** constancy from the measured data alone.

Under exact continuous Doppler response of energies and carrier frequencies, the distribution of their ratio is the same on a scale orbit. [64B](colorcost.md) permits any common law. The simple counterexample of a random multiplier shared by all pulses in a run also respects this symmetry. Two straight lines with different slopes both obey the same frequency scaling. [26M](../Fields/energy.md) removes one ambiguity by adding independent meter and conversion premises. No symmetry here identifies the magnitude.

One ordinary photon per prepared carrier, full capture and energy $E=\hbar\omega$ give the primary ideal calculation. A continuous wave prepared with those same energies also passes. The whole input goes to whichever meter was selected. No individual path selection, number of excitations or quantization has been derived. A conventional power meter must have a separately calibrated scale, and bounding absolute errors at the proposed level is demanding. The [experimental resolution literature](oneslope-protocol.md) supplies no proof that these budgets are attainable.
