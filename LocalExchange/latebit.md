# 84V · One late bit rules out the proposed receiver

[Index](README.md) · [Prior work and test design](latebit-protocol.md) · [Program](latebit.py) · [Data](latebit-data.csv) · [Rational bounds](latebit-bounds.csv) · [Trials](latebit-trials.csv) · [Replay](README.md#replay)

**The right final frequencies are insufficient.** Imagine two ways to send a completely unpolarized single photon. In each, flip a fair coin to pick one of two perpendicular polarizations. Rotate both polarizations together between the two procedures. Any fixed receiver, even one with its own clock, must give the same overall records.

The [powered model](powered.md) fails this test if we give it each chosen pure state's gains. Ask only whether the receiver is still undecided when a bell rings. Without seeing either lamp's brightness or which lamp will win, this single bit is late about **50.3%** of the time in one preparation and **20.1%** in the other. We can prove a gap exceeding 24 percentage points even with the timing and corruption allowances below.

![The same bell catches different fractions of slow runs for the two mixtures. The left panel shows one member of each basis. The other member gives the reflected curve.](latebit.png)

This rules out using this particular visible clock on an unknown single excitation under the proposed conditional law. A classical network programmed with the gains has extra information and can perfectly well produce the difference. No physical signal between distant laboratories has been demonstrated.

## Measurement and unconditional comparison

Consider modes 1 and 2 and prepare each of the following real vectors with probability one half,

$$
 (\sqrt p,\sqrt{1-p}),\qquad (\sqrt{1-p},-\sqrt p).
$$

Use $p=.50$ or $.10$. The average projector in both cases is $I/2$. For any late event of any fixed instrument the probability is $\operatorname{tr}(E)/2$, where $0\le E\le I$ is its effect, including any local ancillary state, inefficient detection, dead time and timing errors independent of the preparation procedure. This argument compares full trials with a fresh instrument or fixed independent memory input. It does not predict a common numerical rate without an instrument model.

The alternative assigns the same fresh uniform $X$ and the corresponding squared gains to each pure input. Use the [constant pulse](earlyorder.md) for 1.5 and the [competition](powered.md) with $\beta=2,\kappa=1$. At growth time $T=\log(100001)$ after seeding report one bit for a runner-to-leader ratio greater than .1. Ties count as unresolved. Swapping gains and reflecting $X$ preserves the overall late probability. Thus the computed rate for one member is also the unconditional rate in its basis. Relative phases drop out.

| Fair basis lottery | Certified nominal late fraction | Uniform bound allowing $95000\le e^T-1\le105000$ |
|---|---:|---:|
| 50/50 | [.50224, .50417] | at least .49151 |
| 10/90 and its swap | [.19951, .20202] | at most .21015 |

Use every scheduled gate. Record late, ready and missing status and keep raw port and timing records separately when available. In the coarse bit assign missing to late by prior convention. Up to .02 of trials per preparation may have arbitrary incorrect bits, including misses, unmatched starts or spurious triggers outside the specified error budget. Using the exact bounds, even subtracting .04 leaves a difference of at least .2413720703125. Any fixed instrument predicting a common probability must differ by at least half this amount on one setting. This bound concerns the proposed pure-input law. An apparatus supplied the preparation label falls outside the comparison.

For the optional remote version use $(|11\rangle+|22\rangle)/\sqrt2$ and a complete measurement in either real basis on the other side. Its usual conditional vectors are those above. Assigning each conditional vector the proposed direct law would reveal the basis **without** remote labels, coincidence windows or discarding misses. This fails the [known decomposition check](gaincurve.md). It is a contradiction of the proposed extension. The two local lotteries are sufficient to expose the inconsistency. No Bell-local dynamics has been constructed.

## Finite proof

For leader seed $M$ and runner $m$ put $r=m/M$. At $r\le\eta=.1$ the time is zero. At a positive tie it is infinite. Otherwise [84T](powered.md) reduces in two dimensions to

$$
 e^{\tau_\eta}-1=\frac{M m}{(M-m)^3} J(r),\qquad
 J(r)=\int_\eta^r\frac{(1-u)^2}{u^2}du
 =r-1/r-\eta+1/\eta-2\log(r/\eta).
$$

Indeed $u=rh/(1-r+rh)$ in the [time integral](longdecisions.md) runs from $\eta$ to $r$. The right side increases with $m$ and decreases with $M$ since it is $r J(r)/(M(1-r)^3)$. These monotonicities give conservative event tests even on overlapping intervals of the two seeds.

[Exact rational enclosure](latebit-bounds.csv) using [the program](latebit.py) proceeds as follows.

1. Subdivide the unit $X$ interval. At the midpoint propagate $(c,\sqrt2 y_1,\sqrt2 y_2)$ with center row $(-1/5,1/5,1/5)$ and leaf coupling $2/5$. The infinity norm of time times the transformed generator is at most 2.1. Degree 18 of the exponential has amplitude remainder at most $2.1^{19}/[19!(1-2.1/20)]<10^{-10}$. The probability is half the squared transformed leaf amplitude, so twice this remainder suffices since the exact amplitude is at most $\sqrt2$.
2. In original coordinates, Duhamel's formula for the unitary evolution bounds amplitude variation by 1.5 times the largest pitch change. Bound probability variation by twice that. Both pitches are monotone in $X$, so endpoints suffice. Both sorted seeds have the same error bound. Round outwards to multiples of $10^{-8}$. In the integer coordinates the comparison threshold must be divided by $10^8$ because the time expression is homogeneous of degree minus one.
3. Enclose $\log(r/\eta)$ by the first 42 odd powers of $z=(r-\eta)/(r+\eta)$ in $2\operatorname{atanh} z$, with upper remainder $2 z^{85}/[85(1-z^2)]$. If neither late nor ready is certain, subdivide to depth 17 nominally and 15 at the two additional cuts. Count undecided intervals both ways. No assumption about the number of crossings is used.

The first implementation multiplied the cut by the scale. The independent random-draw check rejected its erroneous upper bounds of .00226 and .00409. The corrected version above uses rational units throughout the certificate. The [separate checks](latebit-data.csv) use 262,144 samples per preparation, seed 8422, diagonalization plus the closed time, and independent complex wave and receiver time integration with random phases on 32 trajectories. Maximum time disagreement was below $3.55\times10^{-11}$. Equal self- and cross-inhibition keeps the initial ratios and all simulated launches unresolved. A common minimum clock passes.

## Which clocks can survive?

Here is a wider conditional result. It uses no pulse shape. Let $W$ be the prescribed winner of $t_i=X_i/p_i$ with the uniform fixed-total shares and all $p_i>0$. Suppose the final label is exact and the extra time record, possibly random, depends on the ordered roles of the scores and port identities, **without** a separate gain input. For each possible winner $i$, fixed minimum $a=t_i$ and deadline $D$, assume the conditional probability $K_i(a,t_{-i};D)$ of still waiting is nonincreasing in each losing score. A weaker rival cannot delay the leader more. Allow a miss as time infinity while retaining the ideal label for this theorem.

**Claim.** A fixed quantum measurement with this joint sharp label and time law for all pure inputs is possible exactly when, for each $i,D$, the conditional tail kernel agrees almost surely with a function only of $i,a,D$, common to all gain settings. It suffices to check rational deadlines. The conclusion is about distributions, not a unique microscopic realization of random noise.

**Proof.** The label effects are the basis projectors by their probabilities on all pure states. Every refinement for a time event is a positive operator below its label projector. Hence it is a scalar times that projector. In particular the averaged late probability given $W=i$ must be independent of $p$.

Conditional on $W=i$, draw $a$ with density $(m-1)(1-a)^{m-2}$ on $[0,1]$ and independent uniform shares $Y$ on the $m-1$ remaining ports. Exactly

$$
 t_l=a+(1-a)Y_l/p_l,\qquad l\ne i .
$$

Indeed fix $X_i=p_i a$, subtract $p_l a$ from the other shares and rescale the remaining simplex of total $1-a$. The slice density includes a factor $p_i$ canceled by the probability of the label. At two ports $Y=1$.

Keep $a,Y$ fixed and divide every losing gain by $n$, returning the freed weight to $i$. This increases every losing score to infinity almost surely. The conditional tail decreases to its common infimum as the losing scores diverge, independent of their relative rates. For precision the infimum is over feasible losing lists at that $a$ with all entries above $a$ and maximum above 1. Any sufficiently large list is feasible by choosing positive gains with weighted mean score 1. A divergent list eventually dominates any fixed list. Coordinate comparisons can be made by increasing one coordinate at a time. The expectations are equal at every $n$ by the refinement argument. A nonnegative difference of mean zero vanishes almost surely, proving necessity for each setting. Conversely a minimum-only kernel averages over the same $a$ law at every setting. Drawing that averaged delay conditionally on the ordinary label realizes the statistics. Right continuity of probability tails extends the countable tests.

For example, seeding the same competitors directly with $w_l=1/(1+t_l)$ gives such monotonicity. At fixed winning score the time integral and its upper endpoint both decrease as losing seeds decrease, strictly on positive waits if all the losers weaken. It fails the test. The coupled star changes its shared drive when a pitch changes. We have **not** assumed that it belongs to this class. Its failure was proved directly above.

Without monotonicity the conclusion about the internal clock is false. At two ports let $a$ be the minimum and $s$ the other score. Return $1-a$ if $s-1>2(1-a)$ and $a$ otherwise. Given the label the branch of this rule is fixed by its gain since $(s-1)/(1-a)=p_i/(1-p_i)$ almost surely. Either way the time is uniform. This clock uses a losing score in its implementation, yet its joint statistics have a fixed measurement representation. The simpler passing version returns $a$ every time, as in the [common rotation](turnclock.md) up to a change of units.

## One preselected test

With independent launches in two randomized preparations, pair one of each by trial number only. Their difference in bits lies in $[-1,1]$. Test the difference in mean late rates against .12068603515625. With 949 launches per preparation, Hoeffding's one-sided error bound $\exp[-949(.12068603515625)^2/2]$ is below .001 on either side, for equal rates versus the specified gap. This assumes independent bounded readings with the stated allowances in expectation. With a deterministic contamination budget one can instead apply the bound to clean trials and subtract the budget from the observed difference on the alternative side. Verify the time unit by isolated growth, calibrate the ratio test, characterize loss, input side information, multiphoton contamination, memory, phase drift and resets independently. Account for any residual preparation mismatch on the equality side before using this cut. Other curves and control deadlines are diagnostics. [Synthetic repetitions](latebit-trials.csv) do not establish laboratory feasibility. [Replay](README.md#replay).

**Decision.** Abandon the powered clock as a visible account of one unknown excitation. It is useful for an engineered receiver with programmed inputs. The allowed minimum clock still presupposes a first-arrival comparison. The live question is whether a smooth physical recorder can retain that clock law without exposing the influence of its competitors.
