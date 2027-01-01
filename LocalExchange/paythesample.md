# 81W · The price of turning a sample into energy

[Index](README.md) · [Prior work and test design](paythesample-protocol.md) · [Program](paythesample.py) · [Data](paythesample-data.csv) · [Programs](paythesample-masks.csv) · [Power](paythesample-power.csv) · [Controls](paythesample-controls.csv) · [Trials](paythesample-trials.csv) · [Replay](README.md#replay)

Start with five optical units each time. The [sampled meter](recount.md) pays out in steps of 2.5. On a trial when the left pad gets only two units it might be asked to pay five. It needs a reserve of three. Can a store of that size also cope with the reverse problem, when a payment is too small and the leftover energy must fit somewhere?

**Yes, if the initial fills and the sampling choices can be coordinated before the pulse.** Prepare a list of two marked positions among five. The left reader uses the first few positions and the right reader the remaining ones, according to the numbers reaching them. A list whose marks are early requires more available energy on the left at the beginning. A list whose marks are late requires more room to store energy there. Each side can work locally. With sharp fixed initial fills the width required on each side doubles.

![Two predictions for the all-left rate and the ten possible programs of a store of width three](paythesample.png)

## Exact statement

Take $L$ pulses, each a known $n$-excitation input in one port and vacuum in the other, with common optical unit $b$ of action. Use this unit for all amounts below. For equal angular frequency the corresponding energy unit is $b\omega$. Use independent input pulses and lossless splitters with a common fraction $p$. Allow unknown phases. The incoming number at one site has binomial distribution on each pulse, and the local total has law $\operatorname{Bin}(nL,p)$. The number law follows also for arbitrary mixtures of the relative phases. No upstream measurement of number is required.

Ask for **physical**, nonnegative, retained payments at the two sites, $(nJ/m,n-nJ/m)$ with $1\le m\le n$ and independent $J\sim\operatorname{Bin}(m,p)$ across pulses, for the entire sweep of $p$. For each site include every other accessible energy in a store with range $[0,W]$ after subtracting an offset. No uncounted work, disposal, external replenishment or intersite transfer. Allow unlimited energy-degenerate records and program bits. They need not be erased during the block. Use local additive energy conservation and stable observations at settled boundaries.

With unknown initial inventories, prepared independently of the inputs but allowed shared randomness and correlations with their programs, the least possible common capacity is

$$
 W_{\min}=L(n-m).
$$

For initial inventories each **fixed at one sharp value** chosen optimally, the minimum is $2L(n-m)$. This concerns the entire block. If the initial energy varies with a private program, recording that value for later analysis does not make it a fixed fill. A fresh reset between launches counts as another energy source or sink.

### Lower bound from a rare extreme

The event that the left pays $nL$ requires at least $nL-W$ units of incident action there. Consequently

$$
 p^{mL}\ \le\ \Pr\{\operatorname{Bin}(nL,p)\ge\lceil nL-W\rceil\}.
$$

For a classical account this is conservation directly. For a quantum account the initial subspace with total local energy below $nL$ has zero transition matrix element into this record. Conservation and nonnegative residual energy give that support condition. The positive event effect is bounded by the projector on the allowed incident subspace tensored with the inventory identity. Superpositions across the cutoff cannot raise its expectation beyond that projector's probability. This includes coherent memory and reservoirs entangled with one another. See the [battery and support references](paythesample-protocol.md). It uses the local energy distribution of the stated input and a true energy record, not a thresholded lamp.

As $p$ tends to zero, the binomial tail starts at order $p^{\lceil nL-W\rceil}$ when the threshold is positive. That exponent cannot exceed $mL$. A width below $L(n-m)$ fails. For fixed initial level $A$ replace $W$ above by $A$. The zero-payment event on the same side requires enough headroom to absorb the entire local input, giving the analogous lower bound on $W-A$ by letting $1-p$ tend to zero. Here all other **outgoing** energy is in the local account too. The two requirements add. A single balanced setting need not give either exponent.

### Causal construction

One slot suffices. Select a uniformly random subset of $m$ marked positions among $n$. If $k$ units arrive on the left, let $j(k)$ count the marks among the first $k$ positions. Compute on the right only the marks in the suffix of length $n-k$, using the right input alone. Pay $n/m$ per mark. The resulting hypergeometric rule gives exactly the [sampled law](recount.md) under binomial illumination. The version with a discrete local number input can be implemented by a number-controlled operation. Recording the number in a degenerate memory does not consume the input energy.

For the fixed program put $d(k)=nj(k)/m-k$. Both endpoint values vanish. Across increasing $k$ the positive steps total $n-m$ and the negative steps total $-(n-m)$. The range is therefore at most $n-m$. Put $A=\max_k d(k)$ on the left initially, $n-m-A$ on the right. The final left inventory $A-d(k)$ lies in $[0,n-m]$ and the right holds the complement. If initial inventories must be fixed, start both at $n-m$ in stores of width $2(n-m)$ instead. For $L$ launches take $L$ independent programs and add the corresponding fills. Each component can be updated separately, so every intermediate inventory fits. The construction even works for different settings on different launches.

An energy-preserving implementation may store the program and incoming count in orthogonal degenerate labels. For each allowed local basis input, transfer energy to the prescribed blank payment register and updated store. Within each total-energy sector the maps are isometries on the initialized subspace because the count and program labels distinguish outputs. Complete to a unitary sector by sector with adequate degeneracy. This requires available levels in steps of $1/m$ optical units or equivalent energies, and allows free memory in this accounting sense. No claim about a natural detector spectrum or the cost of resetting the records follows.

## One finite check

With $n=5,m=2,L=1,p=.08$ and $W<3$, paying all five on the left has probability at most .0045252608. The sampled rule needs .0064. For 200,000 independent starts with the same conditions, **977** or more such payments reject the ideal limited-store hypothesis at one-sided risk .00925 or less. Under the ideal sampled law the binomial miss probability is about $3.41\cdot10^{-19}$. At only 10,000 starts power is about .567. The large-sample calculation assumes perfect calibration. With uncertainty, recompute the upper tail using the largest allowed $p$, all allowed false positives and contamination, and a conservative minimum definite amount paid. Keep every start. Count only definite events. Uncertain thresholds allowing an extra incoming number sector may erase the separation. Account independently for source number purity, unused modes, gate overlap, saturation, losses, recoveries, transfer and clock work. A violation first challenges that physical account. A silent result can reject the fully specified sampled alternative only with a calibrated lower detection bound.

At the balanced setting the same tail comparison permits .50 versus the requested .25, so the weak illumination matters. Reusing one subset through two launches gives conditional probability .1 rather than .01 of two full payments given two incident counts of two. This distinguishes the programs on count-controlled probes. Given one fixed subset, independent binomial inputs give independent outputs with a subset-dependent distribution. Averaging over a shared subset can correlate those outputs. Only the independent fresh-subset construction above guarantees both the full product law and the conditional sampling kernel.

## Checks and limits

An independent linear program seeks a common initial-fill law and a coupling to each number history's required final displacement. It enforces only the last boundary, allowing even noncausal assignments. In ticks of $1/m$ all displacements are integers. At integer widths rounding the initial fills down preserves every inequality. Any feasible real width would likewise round down in ticks. Across 26 small cases this relaxation matched the causal construction. The other tables enumerate masks and run both local accounts for up to seven gates. The primary 200,000 simulated trials gave .00617 with the full width of three. Run `python3 -B LocalExchange/paythesample.py` with the [recorded environment](README.md#replay), seed 81023.

For indefinite reuse at bounded capacity this rules out $m<n$ **if** the independent rescaled binomial law is the target. A memoryless conventional number detector passes with zero reserve. The field's optical step and the incoming number law were given. Can a single fixed angle identify the output distribution without assuming an angular optimum?
