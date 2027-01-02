# 69P · What choosing partners late can certify

[Index](README.md) · [Prior work and test design](latepair-protocol.md) · [Program](latepair.py) · [Data](latepair-data.csv) · [Checks](latepair-checks.csv) · [Correlations](latepair-markov.csv) · [Bins](latepair-bins.csv) · [Trials](latepair-trials.csv) · [Replay](README.md#replay)

**A surprise choice of partners tests a batch.** Suppose 16 signals carry one amount and four carry another. Line them up in equal pairs. Compare only neighbors in those designated pairs and they will always agree. Instead draw any two slots after the source is finished. On 64 of the 190 possible pairs the amounts differ. In the [crossed-axis sign test](crossedpairs.md) that costs half a wrong answer on average per mismatch. Best accuracy falls to **83.16%**.

Now give all 20 signals the same value, chosen afresh per batch with 80:20 odds. Any individual slot can have exactly the same statistics as before, if the first batch was randomly permuted. Every pairing now agrees. No number of different pairings inside one batch can tell this from a fixed scale.

![Sorted batches can fool a fixed neighbor test. If a source sometimes draws afresh, distant members can be compared](latepair.png)

## The argument without independence

Assume a joint law of N scalar labels before selecting two slots. This can be a joint spectral measure of commuting observables on different systems. Neither choice of pair nor of axis changes those labels. In each sign alternative the chosen pair has that same marginal law. The other slots cannot act as momentum references or send extra information to the sign reader. These are requirements on the apparatus. Changing the labels to agree after the selection trivially defeats the test.

Start with distinct axes, equal frequencies and zero additional momentum. Only equal ratios contribute at the common spatial momentum zero. The two branches have the same energy distribution there, so the [69O](crossedpairs.md) sector argument bounds $2S-1$ by the chance that the selected ratios agree. This needs no independence. The ideal sector reader attains it for pure branches with unrestricted operations within common sectors.

For a realized batch with multiplicities $n_a$, sample two different slots uniformly. Then

$$
2S-1\ \le\ \mathbb E\frac{\sum_a n_a(n_a-1)}{N(N-1)} .
$$

This is [Simpson's sampling identity](latepair-protocol.md). The expectation averages batches. In particular if M is the largest multiplicity divided by N, then $\sum n_a^2\le MN^2$ implies

$$
\mathbb E M\ \ge\ 1-2(1-S)(N-1)/N .
$$

At 99% success with 20 slots the mean largest fraction is at least 98.1%. This is an ensemble statement. It does not give an individual label or guarantee that every trial is good. Perfect success implies all slots agree almost surely. Conversely, putting the same random positive A on all slots of a batch preserves **every** homogeneous momentum balance for which a fixed A works. Comparing freely chosen directions or regrouping those slots cannot remove that variable. A device with an independent absolute scale would change the experiment.

For a residual radius $\rho$, define $g=2\rho/(\omega\sin\theta)$ as in 69O. Only ratios within g can contribute to the common region. Replace M by the largest batch fraction in a closed interval of width $2g$. Each selected member has at most $NM-1$ eligible partners. The same bound on the expectation holds.

## What extra physical fact would suffice?

Full independence is stronger than necessary. Suppose the two labels X,Y have the same marginal law. For each interval B of interest, let $p_B=\Pr(X\in B)$. Suppose an independent argument bounds their agreement on that interval by

$$
\Pr(X\in B,Y\in B) - p_B^2\le c\,p_B(1-p_B),\qquad 0\le c<1.
$$

This is a bound on ordinary connected correlations of **the same indicator** in two places. A bound on maximal correlation would suffice. It need only apply to the chosen bins. A shared variable whose value can be read locally without error violates it.

For any partition into such intervals, sum the inequalities to get
$$
\Pr(\text{same bin})\le c+(1-c)\sum_B p_B^2.
$$
Take nested partitions of vanishing mesh with a common c. The same-bin events decrease to equality, and the squared sums converge to the equality chance for independent draws. Thus at zero recoil
$$
2S-1\le c+(1-c)\sum_a p_a^2 .
$$
This is sharp. Copy the first draw with probability c and make an independent draw otherwise. The two-branch states can be pure superpositions with the indicated joint probabilities. Even without a uniform rate, exact agreement plus strictly imperfect correlation for every nontrivial threshold rules out a dispersed marginal. For almost perfect comparisons with growing separation, vanishing covariance for each fixed threshold and unchanged marginals also suffice. A nontrivial threshold would predict a strictly positive mismatch in that limit.

For positive g, choose a partition with width $W>g$ and average its origin uniformly over one bin. This is an analysis of the law. There is no need to measure the labels in the sign experiment. Two given values at distance d share a bin for fraction $(1-d/W)_+$ of shifts. If $q_W$ is the largest marginal mass of a width-W interval then

$$
(1-g/W)\max(0,2S-1)\le\Pr(\text{same bin averaged over shifts})
\le c+(1-c)q_W.
$$

The first inequality uses the common-region bound on near matches for the same two marginals in the two alternatives. The second uses $\sum_B p_B^2\le q_W$. Restricting to bins well above the recoil width loses resolution. When c is near one the constraint loses power.

**Physical limit.** Clustering of all these local indicator observables would supply the missing comparison. Clustering of visible optical labels alone says nothing about hidden sectors. A theorem about a gapped ground state does not automatically apply to a prepared beam. Similarly, [holographic discussions of fixed sectors and averaging](latepair-protocol.md) help explain the distinction between a property within one sector and one after averaging. They supply no reason to identify these labels with gravitational variables.

## Checks and instrument

In an analogue freeze each batch before randomly selecting the pair. Construct the two counterpropagating alternatives with unchanged ratio labels. Keep the choice hidden from the writer and exclude access to the other slots. Calibrate the sign rotations and total momentum support on standards. Ordinary quantum mechanics gives the sector success above. Classical complex amplitudes reproduce the same intensity sums in a wave array. Neither calculation explains the origin of each detector click.

At zero additional momentum the registered null caps every multiplicity at 16 out of 20. Moving one member from a smaller group to a larger group increases the sum of squares, so the most favorable allowed counts are 16 and 4. Failure is at least $64/380$. Reject for 15 or fewer errors including missing reports in 300 independent fresh batches. Allowing .005 favorable bias, the risk is at most $1.36\times10^{-9}$. For the shared alternative with .01 true error plus adverse bias, the miss risk is .0000164. [Exact binomial tails and 50,000 simulated batches](latepair-trials.csv). Loss and momentum leakage beyond the calibrated allowance invalidate that numerical design.

[Pair enumeration](latepair-data.csv) distinguishes early pairings, late selection and shared values. [480 long-tailed samples](latepair-checks.csv) check the mean bound. A [stationary chain](latepair-markov.csv) redraws with probability $1-c$ each step. After d steps its copying probability is $c^d$ and the indicator bound is saturated. A [shift integration](latepair-bins.csv) checks the finite-width inequality on 720 irregular samples by splitting at every bin change. Seed 69016, $10^{-9}$ algebraic tolerance and five sampling standard errors.

**Decision.** Late pairing removes independence for the within-batch conclusion. The inference across preparations still costs an assumption about physical correlations. No angle comparison so far fixes a universal absolute action. The next question is whether the topology of polarization can supply a scale or a count for a single propagating signal.
