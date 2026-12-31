# 35J · A two-meter test of a fixed amount per independently routed mark

[Reader explanation](portion.md) · [Prior work and frozen controls](portion-protocol.md)

## Conditional theorem

Let a pulse carry a finite random list of **positive** amounts $e_0 a_i$, $i=1,\ldots,N$, with independently specified $e_0>0$. The list may be empty and the amounts may depend arbitrarily on one another and $N$. Given the whole list, send each term independently to the large arm with probability $p=(\sqrt5-1)/2$, otherwise to the small arm with probability $b=1-p=p^2$. Read additive energies without further exchanges. Write the readings in units of $e_0$ as $A,B$, $m=A+B=\sum a_i$, $H=\max(1,m)^2$. No moment or upper cutoff on $N$ is assumed.

This hypothesis is stronger than the [35I quiet law](divide-proof.md). That law alone says nothing about sizes or how splitting depends on them. All probabilities here apply to one single-input splitter, not to arbitrary interfering inputs.

Compute on each launch

$$
 G=1_{\{A=0\}}-2p^m1_{\{B=0\}}+p^{2m}, \qquad
 S=\frac{(A-pm)^2/[p(1-p)]-m}{H}.
$$

The exact claim is

$$
 \mathbb E G=\mathbb E S=0
 \quad\Longleftrightarrow\quad
 \Pr(\text{all present amounts equal } e_0)=1 .
$$

**Proof.** Conditional on the list, the small arm is empty with probability $p^N$ and the large one with probability $p^{2N}$. For an empty pulse both events hold. The total $m$ is fixed before routing. Thus

$$
 \mathbb E[G\mid\text{list}]=(p^N-p^m)^2 .
$$

Vanishing expectation forces $m=N$ almost surely. Independently, $A-pm$ is the sum of the $a_i$ times independent centered Bernoulli variables. The cross terms vanish. Hence

$$
 \mathbb E[S\mid\text{list}]=
 \frac{\sum_i a_i^2-m}{H}
 =\frac{\sum_i(a_i-1)^2+m-N}{H}.
$$

After $m=N$ is known, this is nonnegative with equality exactly at the stated amounts. Conversely unit amounts make both means zero. The proof is an order of inference on the same ensemble, with no selection on a measured value. The denominator keeps the scores bounded even for unbounded inputs. The two terms on the far right need not be separately integrable without a cutoff or $m=N$.

The first mean alone allows any positive redistribution of the correct total. The second mean alone vanishes for $a=(1/2,(1+\sqrt2)/2)$ because the two values of $a_i^2-a_i$ cancel. The individual scores, especially $S$, can be negative. Only the first mean is unconditionally nonnegative under this model. If nonempty pulses occur with positive probability there is at most one candidate energy passing both equalities for a given input list and routing. This does not numerically set the energy scale. Scaling both physical readings and $e_0$ by the same factor leaves every score unchanged.

## How much do approximate zeros imply?

Let $\gamma=\mathbb E G$, $\sigma=\mathbb E S$, and let $L\ge1$ be an integer. For $C=\{N\le L,m\le L\}$ and $W=\sum_i(a_i-1)^2/H$,

$$
 \mathbb E[W1_C]\le
 \sigma+\frac{p^{-L}}{|\log p|}\sqrt\gamma
 +\frac{\gamma}{p^{2L}(1-p)^2}
 +\frac{\Pr(m>L)}{L}. \tag{1}
$$

Indeed on $C$ the mean value theorem gives $|m-N|\le p^{-L}|p^m-p^N|/|\log p|$. Apply Cauchy–Schwarz. On $m\le L<N$ the two powers differ by at least $p^L(1-p)$, so this event costs at most the third term in probability. On $m>L$ the conditional partition mean is at least $-1/L$, and everywhere at least $-1$. Substituting into the conditional identity proves (1). This controls the probability of any deviation of at least $\delta$ in the units of $e_0$ on $C$ by $L^2/\delta^2$ times the right side. To cover all pulses add the two excluded probabilities, bounding the hidden one as above. Use simultaneous upper confidence limits for the three population inputs and choose $L$ in advance or ensure simultaneous coverage.

This bound can be vacuous. A stronger obstruction is direct. With even $n$ marks, half at .5 and half at 1.5, $\gamma=0$ and $\sigma=1/(4n)$. With $n$ amounts of 2, $\gamma=(p^n-p^{2n})^2$ and $\sigma=1/(2n)$. Thus **both means can approach zero while every amount is wrong**. The [large-pulse table](portion-tail.csv) exhibits both failures. This limitation concerns these scores at finite precision. The full energy histogram can contain more information.

## Independent checks and the physical comparator

* [Subset enumeration](portion-outcomes.csv) sums all assignments, calculating both readings before constructing either score. The [data](portion-data.csv) include held-out triples and quadruples. [Continuous variations](portion-curve.csv) keep either the total or equality fixed. Positive amounts are required since invisibly added zeros would change $N$ without affecting the meters.
* [Quantum numbers](portion-number.csv) propagate the output creation amplitudes from vacuum in orthogonal occupation sectors, up to 512 incident quanta. For a single monochromatic input, vacuum in the other arm, passive lossless mixing and complete absorption at $e_0=\hbar\omega$, expansion of $(\sqrt p\,a^\dagger+\sqrt{1-p}\,b^\dagger)^n/\sqrt{n!}$ gives the binomial law directly. Number-diagonal measurements remove coherence between sectors. The full source distribution is free. Numerical tolerance $10^{-9}$. Finite bandwidth changes the energy per excitation and requires a separate error allowance.
* A continuous noiseless wave divided proportionally has $A=pm$, $B=(1-p)m$. At fixed $m>0$ it gives $G=p^{2m}$ and $S=-m/H$. A continuous wave followed by counters with independently produced unit payouts can instead give both zeros if the instrument is measuring those payouts. No microscopic conclusion follows without a calibration of energy flow from the signal.
* [Lost terms](portion-loss.csv) can change the count all the way to zero without spoiling the equalities. Routing four halves as two locked pairs gives exactly the two-unit distribution. Replacing every output by one unit per arriving mark, with the difference exchanged with a local battery, also defeats inference about the incoming energy. Both are explicit broken controls in the solver. A physical split of .65 scored at the nominal $p$ even gives negative mean $G$. A wrong gain of 1.02 shifts $S$ to .00980 on two units.

## Decision for the two nominated controls

The first score lies in $[-1,2]$ since $0\le p^m\le1$. The second lies in $[-1,p/(1-p)]$ by $|A-pm|\le pm$. With one double term the first mean is $(p-p^2)^2=.05572809$. With the unequal pair the second mean is .125. Test the null of unit amounts with the specified routing and readout by rejecting if **either** sample mean exceeds half its assigned gap. Allow an absolute .002 adverse bias per score. For each range $R$ and gap $d$, use

$$
 n=\left\lceil \frac{R^2\log(200)}{2(d/2-.002)^2}\right\rceil .
$$

The [simultaneous design](portion-test.csv) uses the larger result, 35,642 independent launches, both scores on every launch. Hoeffding and the union bound give size at most .01, and miss probability at most .005 for each named alternative. The full family of other departures is not covered by the power calculation. A negative score outside the error budget is diagnostic of calibration or model failure and is not an extra rejection rule here.

Zero identification is the most delicate premise. A pulse smaller than the blank threshold, missed energy, gain drift or reset power can invalidate the test. Use independent calibration injections and dark gates to bound these contributions. For instance a fraction $\rho$ of arbitrary replacements alone costs at most $3\rho$ in the first score and $(1+p/b)\rho$ in the second. The proposed budget cannot tolerate even .001 of arbitrary unresolved replacements. Propagate analog energy intervals through the score formulas as well, including both zero indicators if ambiguous. Repeated trials cannot fix an unknown systematic offset. No physical precision claim is made.

**Comparison cost.** If a meter already resolves every multiple of the unit, simply inspecting its spectrum tests spacing. Spacing alone allows packets of two units always arriving together. The two scores address independently routed amounts, with extra assumptions about zeros and partition statistics. Neither proves elemental indivisibility or a common action across frequencies.
