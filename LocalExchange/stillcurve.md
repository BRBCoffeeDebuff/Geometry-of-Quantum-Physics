# 81Z · Whole amounts and their destinations are different tests

[Index](README.md) · [Prior work and test design](stillcurve-protocol.md) · [Program](stillcurve.py) · [Data](stillcurve-data.csv) · [Curves](stillcurve-scan.csv) · [Finite](stillcurve-finite.csv) · [Test](stillcurve-power.csv) · [Trials](stillcurve-trials.csv) · [Replay](README.md#replay)

An ordinary splitter can send one or two units, with equal chances of the two totals. A different source sends a first unit and sends a second **only if the first went right**. At a balanced splitter these sources give the same total histogram, the same mean on each side and the same noise in the difference. They even pass the same continuous set of tests described below. Yet a one-unit pulse from the second source *always* goes left.

**We can separate evidence for a common unit from evidence for ordinary allocation.** Both can in principle be recovered from just two series of payments, at one fixed splitter angle, despite arbitrary detector memory. The price is a strong assumption about the source and access to very accurate probabilities.

![One curve misses the stopped source. Moving away from that curve separates the predictions.](stillcurve.png)

## What the two instruments would record

Use a narrow common frequency. Convert deposited energy to action by dividing by angular frequency. Sum all settled deposits locally over $L$ launches to get $A_L,B_L$. Bound all remaining usable action at each site by an independently calibrated range $W_A,W_B$. Include residual waves, batteries, work, disposal and line losses. Assume no omitted flows or transfers. The same inventory is reused during a train. The left and right incident amounts $(X,Y)$ have an unknown bounded nonnegative law, iid across launches. They need not be independent of each other. Let $S=X+Y$, with $\mu=ES>0$, and fix the optical fraction $0<p<1$, $q=1-p$.

Treat the raw records as physical amounts. Define

$$
 F_L(t,u)=L^{-1}\log E e^{t A_L+u B_L}, \qquad
 F(t,u)=\log E e^{tX+uY}.
$$

The weights have units of inverse action. Then

$$
 |F_L(t,u)-F(t,u)|\le (W_A |t|+ W_B |u|)/L. \tag{1}
$$

Indeed the departure from each incident sum is at most the local inventory range. Bound the exponential above and below, take expectations and use independence of the incident pairs only. For a quantum input the same reasoning applies by resolving the two commuting conserved local totals. The initial packet and inventory energies commute as separate observables, and the final settled payments and other energies commute. Within each sector the final weight differs from the total-sector weight by a bounded amount. At the initial end the same bound uses the opposite inventory interval. Together the difference uses each full range once. The independent-sums assumption concerns the distribution of joint incident energy measurements. No joint histories of noncommuting observables are necessary.

Thus the entire limiting growth surface measured at the outputs identifies the **incident law**, by uniqueness of bounded transforms. It need not describe an individual recorded launch, as a [one-pulse delay](oneanglebank.md) illustrates. Taking a derivative of a finite-$L$ approximation requires care. For the standard deviation of the centered contrast $D=qX-pY$, the same bounded-change argument and triangle inequality instead give

$$
 \left|{\rm sd}(q A_L-p B_L)/\sqrt L-{\rm sd}(D)\right|
 \le (q W_A+p W_B)/\sqrt L.
$$

For the spectral argument couple the initial and final readings conditionally on the conserved total sectors. The unconditional statement uses no intermediate paths.

## Three levels of evidence

**1. Noise fixes a candidate scale.** Check $EX=p\mu$. For a trial step $b>0$ the ordinary packet law has $S/b=N$ a nonnegative integer and $X/b\mid N\sim\operatorname{Bin}(N,p)$. It predicts

$$
 b={\rm Var}(D)/(pq\mu).
$$

The unknown distribution of $N$ cancels. A continuously divisible noiseless wave has $D=0$. But in units with $b=1$, choose $S$ one or two, and independently $Z=q$ with probability $p$, $Z=-p$ otherwise. Set $X=pS+\sqrt{S}Z$ and $Y=S-X$. This is nonnegative and has exactly the packet variance with fractional readings.

**2. A curve tests for whole units.** With $r\in(0,1)$ set $t_r=b^{-1}\log(r/p)$ and $u_r=b^{-1}\log((1-r)/q)$. If

$$
 F(t_r,u_r)=0
$$

on even an open subinterval then both $X/b$ and $Y/b$ are integers almost surely. Real analyticity extends the identity to all interior $r$. Write $x=X/b,y=Y/b$ and $d\rho=p^{-x}q^{-y}\,dP$. Then $\int r^x(1-r)^y\,d\rho=1$. This is the [44F positivity lemma](../OpticalStates/changing-proof.md). After excluding the lower gaps between integers in $x$, subtract slices $x=0,\ldots,j$ from one. The remainder is analytic at zero and $o(r^j)$ by dominated convergence on $x>j$, hence $O(r^{j+1})$. Positive mass in $(j,j+1)$ contradicts this bound by Fatou's lemma. Start at $j=0$, then swap ports. Bounded support justifies each analytic step. This condition is stronger than being on a lattice.

The stopped example has probabilities $p,pq,q^2$ at $(1,0),(1,1),(0,2)$ in step units. Its exponential mean on the curve is $r+r(1-r)+(1-r)^2=1$. The ordinary splitter with the same total distribution also passes. The curve cannot force ordinary allocation for random totals. For a sharp total, however, the identity is a degree-$N$ Bernstein polynomial and coefficient uniqueness gives the binomial probabilities.

**3. The whole surface tests allocation.** Define $H(v)=F(v,v)$ and

$$
 g_b(t,u)=b^{-1}\log(p e^{bt}+q e^{bu}).
$$

Then the packet law with ordinary conditional allocation holds **if and only if**

$$
 F(t,u)=H(g_b(t,u))
$$

throughout a neighborhood of zero. Forward is the standard [multinomial generating function](stillcurve-protocol.md). Conversely the neighborhood contains a segment of the zero curve, hence all amounts are whole in step units. Conditional binomial division with this same total law now gives the measured transform. Uniqueness proves the claim. In particular the step is fixed by level 1. With finite $L$, replace both functions by the corresponding observed values. Under the identity, the residual is bounded by the right side of (1) plus $(W_A+W_B)|g_b|/L$ before statistical error. Moving both weights by one fixed offset, as in the plot, is a disproof tool. Passing two curves does not prove the neighborhood identity.

## A feasible comparison without exponential weighting

Large exponential moments can be dominated by unrecordably rare events. For one primary comparison use $p=1/2$, total one or two with equal chances, independent launches and widths one per arm in calibrated units. Count blocks for which $|A_{256}-B_{256}|\ge20$. An incident absolute difference of at least 22 guarantees this event. The ordinary packet model gives a conservative floor **0.2726566**. This bound is sharp if initial and final inventories can be coordinated with the incident block and all payments settle at the end. One can shift the difference two units toward zero on every extreme block, by using one charged and one empty store and swapping them. Such advance coordination is unnecessary for the bound.

With initial charge difference $c$ independent of the block, the best possible final correction has magnitude one about $c$. Thus $|D_{\rm in}+c|\ge21$ is unavoidable, with $D_{\rm in}$ the raw incident left minus right total. Symmetry and integer support give the minimum for $0<|c|<1$, namely $\Pr(D_{\rm in}\ge21)+\Pr(D_{\rm in}\ge22)=0.2841262$. At $0$ or $\pm1$ the probability is larger. This stronger floor is attainable allowing a common block-end controller informed of both totals and a fixed starting difference, e.g. $1/2$. Leave both stores unchanged on small differences and shift extreme differences toward zero using final levels zero and one. This needs no transfer between pads but may require information from the other side. No optimality claim for a strictly isolated online reader. Exact smooth half division has event probability zero.

Use [the conservative test](stillcurve-power.csv) on 100 independent reset blocks. Sixteen or fewer events reject the specified packet mixture and inventory model at size at most 0.00580. Power is one for exact smooth division, 0.9794 if the actual rate is 0.1. Before use, measure source mixing and balance, set bounds on local capacity and check the differential calibration with known energy pulses. Use the smallest justified probability over these uncertainties, include missing blocks as possible events, and recompute the cutoff. One extra unit of possible error changes the required incident threshold. A null constrains that joint model. Classical independent grains and ordinary number-state optics agree exactly, and these comparisons concern analog energy rather than click multiplicity.

## Checks and conclusion

[Direct convolution and conditioning](stillcurve.py) agree on both tail probabilities within $10^{-12}$. The [noise calculations](stillcurve-data.csv) match finite differences within $10^{-7}$ also at 30%. [Curves](stillcurve-scan.csv) for the stopped and ordinary laws both vanish to rounding, while the stopped law misses the shifted check by up to 0.20522 at balance. [Finite blocks](stillcurve-finite.csv) leave half the last arrival in each store and satisfy (1). In [16,000 independent simulated blocks](stillcurve-trials.csv) per model, the event frequencies were 0.31425 for ordinary packets, 0.30781 stopped and 0.30481 fractional. These last two controls demonstrate why the easy comparison does not establish quantization. Run `python3 LocalExchange/stillcurve.py` with seed 81026 in the [replay environment](README.md#replay).

The long-run method removes the need for count calibration in the mathematical reconstruction. It assumes physical action calibration, iid incident pairs and an ideal family of measurements. The shortest conventional calculation still begins with a known optical quantum. We should seek a smaller test that uses a spatial symmetry in place of the full surface.
