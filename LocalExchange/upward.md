# 73B · Counting levels without running the apparatus backwards

[Index](README.md) · [Prior work and test design](upward-protocol.md) · [Program](upward.py) · [Data](upward-data.csv) · [Matches](upward-checks.csv) · [Precision](upward-size.csv) · [Wrap](upward-wrap.csv) · [Trials](upward-trials.csv) · [Replay](README.md#replay)

**A one-way test can count the minimum number of steps in a receiver. It cannot tell us which way the apparatus will run when reversed.**

Imagine a lift that moves up one floor each time an excited atom gives up its energy. When it reaches the top, one model stops. A second model uses an external drive to send the lift from the top all the way down. Either outcome at the top fails our test. Starting in thermal equilibrium, the top is so rarely occupied that both devices look excellent.

Now run the devices in reverse. The bottom floor is heavily occupied. The second device makes a large jump from the bottom all the way to the top. This happens often. In our 12-level example, a ground-state probe comes back excited with probability about .25 in the first device and exactly one in the second.

![The best forward failure rate versus chain length, and the radically different behavior of two receivers with identical binary forward scores.](upward.png)

The calculations below use a thermal input, calibrated gap and closed unitary dynamics as in [73A](unknownreceiver.md). A reversible classical permutation suffices for the two examples. These are tests of an instrument, with no departure from ordinary quantum theory.

## Sharp one-way limit

Send only excited probes. Accept if the probe ends in its ground state and the measured energy gain of the receiver agrees with its gap to within h. Use dimensionless energies $e_i=\beta E_i$, $s=\beta\Delta$ and the **true** discrepancy criterion $|e_j-e_i-s|\le h<s$ for now. Count degeneracies separately. No restriction is placed on the work of failed trials. Write $\delta$ for the failure probability, $p_i=e^{-e_i}/Z$, $r=e^{-s}$ and $l=e^{-(s+h)}$.

A chain is a list of states in increasing energy order with each successive gap between $s-h$ and $s+h$. Its length counts states including both endpoints. If all chains have at most d states, then
$$
 \boxed{\quad\delta\ \ge\ F_d=\frac{(1-l)l^{d-1}}{1-l^d}.\quad}
$$
For an arbitrary d-dimensional receiver the bound is **sharp**. Choose a single chain with spacing $s+h$ and swap each excited input below the top with the ground input one step up. Leave the unmatched endpoints fixed. This uses the entire allowed tolerance at each transfer. At positive h it requires control work. At zero h it is the usual truncated thermal swap. For $h\ge s$ a driven probe flip with an unchanged receiver would pass, invalidating the reasoning.

### Why interference cannot improve this test

Let $B=\langle g|U|e\rangle$. The accepted matrix M has entries $|B_{ji}|^2$ on admissible edges and zero elsewhere. Its row and column sums are at most one by unitarity. The goal is to maximize $\sum_{ij}p_i M_{ji}$. By the [standard partial permutation theorem](upward-protocol.md), one can match distinct starting states to distinct receiving states with at least this total weight. Equivalently, complete a finite substochastic matrix to a doubly stochastic one with dummy rows and columns, decompose into permutation matrices and keep the best assignment on real admissible edges. Conversely disjoint swaps between excited inputs and ground outputs realize any such matching. This does not assert that the actual unitary is a permutation.

For a countably infinite trace-class Gibbs input, order levels from the bottom. There are only finitely many states in each bounded energy interval. For each finite prefix of sources include all their possible targets, of which there are finitely many. Take optimal finite matchings and extract a subsequence stabilizing on each prefix by diagonal selection. The omitted source mass goes to zero, so the limiting matching achieves at least the original success probability. An infinite matching can also be realized by a direct sum of disjoint swaps.

In this ordered problem one can simply take each source in turn and give it the earliest available target inside the window. If a competing optimal choice uses a later target, exchange the two assignments. A later source using the earlier target can accept the later one since its two window endpoints are no lower. If the current source was unmatched, it has at least the weight of the displaced later source. This proves the rule by induction, with the same prefix limit. Ties in energy are harmless.

The resulting arrows form disjoint chains because energy strictly increases, each state has at most one incoming and one outgoing arrow, and H is lower bounded. A missing outgoing arrow costs the final state's probability. On a chain of length m the ratio of successive weights is at least l. Its total mass is at most its last weight times $\sum_{j=0}^{m-1}l^{-j}$. Its last weight therefore accounts for at least fraction $F_m\ge F_d$ of that mass when $m\le d$. Summing proves the bound. In the chosen matching the total mass on chains of length at most d is at most $\delta/F_d$, even if there are longer chains. Repeated copies of a short chain do not help.

### What geometric weights survive

There is a relabeling by chain a and height n such that the Gibbs state is close to geometric weights times an independent chain label. Pad finite chains with zero mass. Let $p_{a,n}$ be their actual masses, z the vector of bottom masses supported at height zero and T the upward shift on these arrays. With t the matched terminal mass ($t\le\delta$), write
$$
 p=z+rTp+u,\qquad
 \|u\|_1\le r\{t+(e^h-1)(1-t)\}.
$$
Along each actual edge the ratio is between $r e^{-h}$ and $r e^h$. Immediately above each top the missing continuation contributes r times that top's mass. Invert $I-rT$ by the geometric series. The result differs from $\sum_{j\ge0}r^j T^j z$ in 1-norm by at most $\|u\|_1/(1-r)$. Normalizing that comparison adds at most the same error. Thus total variation from $(1-r)r^n z_{a,0}/\|z\|_1$ is bounded by
$$
 \frac{r}{1-r}\{t+(e^h-1)(1-t)\}\le\frac{r}{1-r}\{\delta+e^h-1\}.
$$
The same bound holds in trace distance in this padded energy basis. At $s=\log4$, $h=.025$ and the quiet-test limit below, the looser expression gives .00847. The chain label is constructed from spectral matching. Unlike the [two-way result](unknownreceiver.md), this representation is not required to describe the probe's real backward action.

## A precise failure of the reverse inference

Take exact spacing s and d levels. Put $P_n=(1-r)r^n/(1-r^d)$. In the stopping model the top excited state is unchanged. In the wrapping model swap it with the bottom ground state. Both unitaries have exactly the same binary failure probability $P_{d-1}$. The full forward observations differ only in trials beginning at the top. Their total variation distance is $P_{d-1}$, which tends to zero. The stopping model gives no flip there. The wrapping model flips and changes joint energy by $-ds$ in thermal units. If all forward outcomes are retained these are distinguishable with sufficiently many trials.

On fresh ground probes under the adjoint the first extraction succeeds with probabilities $1-P_0$ and one respectively. Reusing the receiver with no reset, the first model stops after exactly the initial occupation. The second never stops. The reverse drive supplies $ds$ whenever it wraps. At cap m the second device requires m probes, with all runs unfinished. Infinite operation would require unbounded resources. The large effect is explained by the bottom probability and the external drive. No finite-size probability is singular on reversing an actual nonzero exchange. A uniform upper bound on work in **both** directions would change the question.

## Numerical and laboratory checks

At $s=\log4$ use a reported .02 tolerance, with absolute readout error .005 except for probability .00002, including all unaccounted misses. A non-flag outside that exception implies a true mismatch no greater than .025. Independently calibrate temperature, gap, probe classification, isolation and endpoint energy resolution. Apply one-sided binomial inversion to independent fresh trials. With no flags in 100,000, a 99.9% upper bound on the true failure at .025 is
$$
 1-.001^{1/100000}+.00002=.0000890752\ldots .
$$
This excludes chains all having at most seven levels ($F_7=.00015891$). It does not exclude eight ($F_8=.00003874$). In the optimal matching at least 86.33% of the thermal mass is on chains longer than six. The conclusions use the same confidence event, with no threshold search or repeated tests. The [precision table](upward-size.csv) gives 49,727 quiet launches to exclude seven and 368,528 for eight under the same budget. Calibration uncertainty in the error bounds would require a separate allocation.

For the two 12-level controls, the [common flag rate](upward-wrap.csv) is $1.7881\times10^{-7}$. The independent [reverse test](upward-trials.csv) rejects the stopping model in this pair above .62499998. With .001 aggregate classification bias and Bernoulli variance at most .25, both worst-case Chebyshev bounds are below .000358 at 5,000 and .000018 at 100,000. The latter simulated reverse frequencies are .24851 and 1. All sampling checks passed. This comparison is conditional on the specific two devices. Other drive and detector failures can cause the same discrepancy.

Run `python3 -B LocalExchange/upward.py` with seed 73002 in the [recorded environment](README.md#replay). [249 finite spectra](upward-checks.csv) compare greedy assignment, unrestricted weighted assignment, a fractional linear program, exhaustive permutations through dimension six and random complex unitaries. Discrepancies among the optima are below $10^{-12}$. The main scan includes exact and tolerance-edge chains, repeated levels and lengths through 20. A $10^{-12}$ numerical allowance only resolves analytic endpoint ties. The 249 cases are mathematical checks, not experimental sample size.

**Decision.** Retain the elementary chain count as a simpler result. It gives a quantitative lower bound from just the excited arm. Reverse behavior does not follow uniformly. The next question concerns transfer of multiple distinct input labels to the same blank. Does storing the identity of each arrival cost additional levels?
