# 82L · What a control fringe tells us about a combined pulse

[Index](README.md) · [Prior work and test design](fringesum-protocol.md) · [Program](fringesum.py) · [Data](fringesum-data.csv) · [Checks](fringesum-checks.csv) · [Phase](fringesum-phase.csv) · [Trials](fringesum-trials.csv) · [Replay](README.md#replay)

There are two very different experiments called “interference” here. In the first, a control selects which of two wave amplitudes is prepared, and we recombine the **control**. Its fringe can tell us how much information about the choice is left in the rest of the apparatus. In the second we combine two identical pulses and measure their **total amount** once.

**The control fringe gives a bound. It does not force the meter to reach it.** If the measured overlap reaches that bound, a single payment size follows with the assumptions below. In the simulation, changing from one size to two sizes leaves the control fringe exactly unchanged. It changes the amount distributions.

![The errors from two meters add, while the single meter tolerates twice the error width. The control fringe changes with phase while the amount distributions remain fixed.](fringesum.png)

## Prepare and read

1. Use a single frequency and two alternatives with aligned real amplitudes $r,\sqrt2r$. Their raw amount laws are $P$ and $Q=P*P$ on finite nonnegative amounts. Zero belongs to the support of $P$. On a separate calibration, interfering a true zero-amount alternative with the first preparation with nonzero visibility would imply even a zero atom by the same bound below.
2. In control trials vary the relative phase between the alternatives of an equal-weight two-path control. Record both control exits including failed readouts. Use the balanced visibility $V$ after independent calibration. An example is the [oscillator displacement experiment](fringesum-protocol.md) with a two-level control. In coherent-state notation prepare $(|0\rangle|\alpha\rangle+|1\rangle|\beta\rangle)/\sqrt2$, where the first coordinate is the control, and measure it in equatorial bases. This is a substantive preparation assumption.
3. In amount trials concentrate two identical copies from the same alternative with the balanced mixer $(z,z)\mapsto(\sqrt2z,0)$. Require that the output amounts for the two alternatives have laws $Q$ and $R=Q*Q$. Check the otherwise empty exit and the [independent addition rule](threescores.md). Use **one** meter after the mixer with independent additive error $J$ positive in density almost everywhere on $(0,w)$ and zero outside $[0,w]$, after subtracting its calibrated lower edge.
4. Compare $\Gamma=\rho(Q*J,R*J)$, the unsquared [overlap](equalchange.md) of the amount distributions, to $V^2$. This squaring comes from two independent copies. The same $\Gamma$ is available if the two higher amplitudes are generated directly and the preparations are equivalent.

## The geometric bound

For the raw meter and the two control paths assume a joint positive quadratic response. With reference measure $P+Q$, the diagonal densities are $p,q$. Let $c(x)$ be the complex cross term. Positivity for every choice of path weights says
$$
 \begin{pmatrix}p&c\\\bar c&q\end{pmatrix}\succeq0,\qquad
 |c(x)|\le\sqrt{p(x)q(x)} .
$$
The balanced exit probabilities are $(1\pm\operatorname{Re}(e^{i\theta}\int c))/2$, with the same reference measure understood. This assumes that reading or ignoring the raw marker does not alter the unconditional control fringe. A wave model with coherent vector amplitudes in each amount sector has this Gram matrix. Ordinary quantum measurement has it by positivity of each measurement effect. If the raw amount is purely hypothetical, the joint response is an additional premise.

Taking absolute values, using the product rule and then discarding information twice gives
$$
 \boxed{V^2=\left|\int c\right|^2
 \ \le\ \rho(P,Q)^2
 \ \le\ \rho(Q,R)
 \ \le\ \Gamma .}
$$
The middle operation maps two raw readings into their sum. The last adds one meter error. The first inequality is a form of the [measurement bound on fidelity](fringesum-protocol.md). Balanced control positivity alone would allow $c=(p+q)/2$, giving unit visibility even for disjoint $P,Q$. Such a choice violates positivity for general weights. For example, a sector with $p>0,q=0$ cannot have any cross term.

**Conditional characterization.** If $\Gamma=V^2$ and the signal is nontrivial then
$$
 P=\mathcal L(b\,\mathrm{Poisson}(\lambda)),\quad
 b\ge w,\qquad \lambda=\frac{-2\log V}{(\sqrt2-1)^2}.
$$
In particular the fringe fixes a dimensionless count scale. To infer $b$ one still needs an independent amount calibration, for instance $E_P X/\lambda$. Conversely such a law reaches the bound when the cross term has magnitude $\sqrt{pq}$ and common phase wherever nonzero.

**Proof.** Equality through both processing steps means that, with equal priors on the two settings, the raw pair posterior is a function of the noisy sum alone. This follows by strict Jensen as in [82J](noisysum.md). It forces $Q\ll P$. Otherwise a first reading drawn from a positive $Q$ part null under $P$, paired with a second $Q$ reading in $[0,w/2)$, would give a posterior certain of the brighter alternative. Restrict the error independently to $(0,w/2)$. This event has positive bright probability and its processed law is absolutely continuous inside $\operatorname{supp}Q+(0,w)$, where the processed dim density is positive almost everywhere. The processed posterior cannot be certain there.

Writing $\ell=dQ/dP$, we therefore have $\ell(x)\ell(y)=H(x+y+j)$ almost surely under $P\otimes P\otimes J$. Average over $j$ to get the [82H](hiddencount.md) hypothesis. The resulting Poisson sum has its count encoded by the total. At count $n$ across a pair the likelihood ratio is $e^{-2\lambda}2^n$. The noisy sum must still distinguish all these count levels. As in [82J, step 3](noisysum.md), two distinct positive amounts in the single-payment support would have integer multiples with distinct counts closer than $w$. The open error intervals would overlap. Hence there is one amount, and neighboring counts require $b\ge w$. The Poisson affinity then gives the displayed rate. The converse follows by reading the count and equality in the two inequalities for $c$. Silence requires $V=1$ to pass.

This comparison needs one error width of separation. [Adding two meter readings](justadd.md) needs two widths. At $w=0.75$ and $b=1$ one meter preserves the overlap 0.842339. Two reports added together give 0.845790.

## A worked failure

For conventional coherent states the conditional control fringe has visibility $e^{-|\alpha-\beta|^2/2}$. For direct detection the probability of $n$ at amplitude $\alpha$ is $e^{-|\alpha|^2}|\alpha|^{2n}/n!$. At $\alpha=1,\ \beta=\sqrt2$ the aligned amplitudes give $V=0.917790$. For independent readout errors uniform on $[0,0.2]$ the calculation gives

| Model | $V^2$ | Separate raw pair overlap | Concentrated measured overlap |
|---|---:|---:|---:|
| One unit each | 0.842339 | 0.842339 | 0.842339 |
| Equally likely 0.5 and 1.5 per count | 0.842339 | 0.855536 | 0.866990 |
| Independent 70% efficiency | 0.842339 | 0.886831 | 0.886831 |
| Relative phase $\pi/3$ between the alternatives | 0.204787 | 0.842339 | 0.842339 |

These are model calculations. The loss and unequal conversion act after preparation. All inaccessible modes must be retained when computing control coherence. Moving loss into preparation can change the fringe. An ordinary scan of **beam intensity** would give contrast $2|\alpha\beta|/(|\alpha|^2+|\beta|^2)=2\sqrt2/3$. Squaring it would exceed the first row's measured overlap. Substituting that observable creates a spurious contradiction.

One can also implement the joint table classically. Give the two alternatives components $\sqrt{p_n}$ and $\sqrt{q_n}$ in mutually orthogonal channels labeled by integer $n$. Recombine their control amplitudes channel by channel, sample according to output power and apply the same classical marking or loss. This construction assumes the channel weights and a sampling rule. Neither a positive nor a negative gap distinguishes fundamental theories by itself.

## Precision and reproduction

For the calibrated first two rows, count every lower concentrated report below 1.25 units. At rate two, one size gives $3e^{-2}=0.406006$. Two sizes require no large payment and at most two small ones, giving $2.5e^{-2}=0.338338$. At the held-out rate four both give $5e^{-4}=0.091578$. The brighter control is blind to this difference. Reject the calibrated first model below 0.372172 on the lower setting. Allow absolute bias at most 0.005 on either predicted fraction. With 2,770 independent shots the one-sided Hoeffding bound is below 1% for either error. Verify number response with independent injections, phase and transfer with mixer calibration, and control contrast with both alternatives identical. Inefficiency, drift and clipping can change these rates. No other table comparison has a registered rejection rule. Exact affinity equality would require separate control of statistical, binning and calibration errors.

Run `python3 LocalExchange/fringesum.py` in the [recorded environment](README.md#replay). The program exponentiates truncated oscillator displacement generators at dimensions 24 and 48 and checks the control using a separate number expansion. Probabilities from a generating function recursion agree with explicit marked-count allocations within $10^{-12}$ in total absolute error. Count tails through rate four above 35 are below $3\times10^{-22}$. A single uniform error is integrated between knots. Two errors use triangular densities and 72-point Gauss quadrature per interval. The repeated tests use seed 82012 and 30,000 replicates per model.

**Decision.** The optical comparison supplies a separately measurable lower bound and a way to falsify saturation. It leaves the equality as a physical input. Requiring the same fixed amount meter to preserve the full wave geometry in all phase directions already fails for ordinary counting. How much of that failure is unavoidable for any single readout?
