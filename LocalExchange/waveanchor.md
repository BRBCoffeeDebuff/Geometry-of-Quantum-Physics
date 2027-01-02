# 88A · A reference from the center

[Index](README.md) · [Prior work and test design](waveanchor-protocol.md) · [Program](waveanchor.py) · [Data](waveanchor-data.csv) · [Checks](waveanchor-checks.csv) · [Trials](waveanchor-trials.csv) · [Replay](README.md#replay)

**Take the wave left in the center and use it to see small differences between the branches.** A mirror network can exchange this wave with the average branch wave. All differences pass through. With three possible answers and a short sweep of duration .25, the swap gives 33.419% correct, compared with 33.333% by direct counting. The tiny improvement matches the leading term of the best possible one-photon decision. No training or external wave is needed.

It is a poor universal rule. At duration 4 the swap reaches 41.04%, well short of the sample optimum of 52.35%. At 8 the swap falls to 32.11%, below chance in this simulation. Even the reversed sign does better there.

![Three branch success versus sweep duration and gain divided by duration squared](waveanchor.png)

## One network, a short-time theorem

Use the [single photon experiment and notation of 87Z](unknownchoice.md). Let $C$ be the central amplitude at the turn, $z_i$ a corrected branch amplitude, $\mu$ their mean and $a_i=z_i-\mu$. A unitary exchange of the center and unit uniform branch direction gives output amplitudes $\sqrt m\,\mu$ at the spare port and $C/\sqrt m+a_i$ at the other ports. Assign a uniform guess on the spare port. The exact probability of answering $i$ conditional on the launch is

$$
 P_i=\frac1m+\frac2{\sqrt m}\Re(C^* a_i)+|a_i|^2-\frac1m\sum_j|a_j|^2.
$$

The normalization follows by summing. Changing the sign of the center before mixing reverses just the linear term. Direct counting gives the same expression with $C$ replaced in the cross term by $\sqrt m\,\mu$.

For fixed $m\ge2$ and uniform simplex shares with equal gains, put $\bar d=m^{-1}\sum_i d_i$. If $w$ is the minimum, then as $T\downarrow0$,

$$
 P_{\rm swap}=\frac1m+K_mT^2+O_m(T^4),\qquad
 P_{\rm best}-P_{\rm swap}=O_m(T^4),\qquad
 P_{\rm direct}=\frac1m+O_m(T^4),
 \qquad K_m=\frac{.2}{m}\mathbb E(\bar d-d_w)>0 .
$$

Here the three successes are averages over the preparation. This is a statement about answering a hidden label with one conventional quantum measurement. It does not describe the probability that the physical router deposits one unit.

**Proof.** Use the [common response integral](phaseorder.md) with departure time $S$ of density $2\sin^2(\pi s)$ and $A(s)=\int_0^s h_{00}(t)\,dt$. The central wave is $1-iT A(s)+O(T^2)$ and $\mathbb E(1-S)=1/2$. It follows that

$$
 z_i=-\frac{.2iT}{\sqrt m}-\frac{.2T^2}{\sqrt m}
 \left[\mathbb E A(S)+d_i/2\right]+O_m(T^3),\qquad
 a_i=\frac{.1T^2}{\sqrt m}(\bar d-d_i)+O_m(T^3).
$$

The bounded generator gives a uniformly convergent time-ordered series on bounded duration intervals, even at ties. Changing the sign of $T$ conjugates the state. Squared intensities after either real network are even, giving the fourth-order remainders. Direct counts lose the second-order term because their reference is only of order $T$ and in quadrature.

For optimality, put $L=(m-1)/m$. In the two coordinates of [87Z](unknownchoice.md), the vector $b$ equals the expectation of $(C,\sqrt m\,\mu)^t a_w^*/\sqrt L$. Its first component has real leading coefficient $.1\mathbb E(\bar d-d_w)/\sqrt{mL}$ at order two and imaginary order three. Its second component is order three. Thus $\|b\|-\Re b_1=O_m(T^4)$. The two contrast powers called $c,d$ there are $O_m(T^4)$. Since $0\le e\le L$, optimizing the cross term can improve on the swap by at most $2\sqrt{L/m}(\|b\|-\Re b_1)$, and optimizing the power terms can add at most order four. In fact for small enough positive $T$ the scalar optimum is at $L$ by the derivative criterion. Its reference has a nonzero uniform-leaf component at order $T$ after normalization because $\sqrt m\,\mu=-.2iT+O(T^2)$. Hence the unrotated swap already misses exact optimality for sufficiently small positive durations.

**An independent coefficient.** Both $X_1$ and $m\min X_i$ have survival $(1-y)^{m-1}$ on $[0,1]$ by translating and shrinking the simplex. They need not be independent. Applying their common marginal to the two terms gives

$$
 K_m=\frac{.2(m-1)}m\int_0^1(1-y)^{m-2}
 \left[\frac{my}{1+my}-\frac{y}{1+y}\right]dy .
$$

For three leaves this is .01379958. The empirical coefficient .01371145 has standard error .00009768. Dividing the primary simulated excess by $T^2$ gives .01366245, a .36% discrepancy from the empirical leading term. The corresponding optimum discrepancy is .035% or less.

## Independent checks and an instrument

Run **python3 -B LocalExchange/waveanchor.py**, seed 8801. The full star evolves before any label enters the scoring. Each dimension uses 4,096 independent draws shared across durations. Each sample optimum is for that empirical mixture symmetrized over branch labels. Its dual gap is below $10^{-14}$. Numerical changes on step refinement were below $1.8\times10^{-8}$ and differences against adaptive integration below $1.1\times10^{-9}$. Quadrature error estimates for the coefficient are below $10^{-13}$. The table gives standard errors of conditional probabilities and paired differences. These are descriptive simulation errors, with no claim of 21 independent confirmations. At three leaves and duration 8 the swap mean has standard error .00144. For this fixed setting a post hoc check using a simultaneous Hoeffding bound over 21 swap means would have radius .0287, too large by itself to establish below-chance performance.

A practical test uses just three leaves at duration 4, comparing swap against direct counting on fresh independent gates. Predicted ideal increase .08015, or .05771 with common .72 transmission and uniform guesses on misses. Use the [87Z count model and controls](unknownchoice.md#small-experiment-and-limits), including independent herald, offset and loss checks. With 5,000 independent gates per arm reject no improvement for an accuracy difference exceeding .02448 plus the hard differential bias bound, by one-sided Hoeffding at .05. The leading concern is a reference phase error. A null constrains the calibrated implementation. Ordinary wave optics gives exactly the same fractions, and the one-photon rule imports the probabilities of individual records.

The swap removes all fitted receiver settings. The common phase standard, gains, waveform, source and click law remain. Next ask whether one phase chosen from the pulse can make the *ranking of answer probabilities* correct on every launch over a useful duration interval.
