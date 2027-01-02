# 69G · Half a readable bit per marker

[Index](README.md) · [Prior work and test design](halftrain-protocol.md) · [Program](halftrain.py) · [Data](halftrain-data.csv) · [Checks](halftrain-checks.csv) · [Alternative](halftrain-edge.csv) · [Trials](halftrain-trials.csv) · [Replay](README.md#replay)

**Even a perfect joint reader can extract only about half a classical bit per marker from a long fair train.** All the routes are independent and equally likely. Each marker has two equally populated energy levels. They share one supply of definite energy, now removed. No individual route can be recovered. Yet a suitable measurement recovers many exact answers to questions like “did these two routes agree?”

Consider 512 markers. The [quantum information](relativebits.md) about the routes is 506.45 bits. The best possible ordinary readout lies between **246.98 and 256 bits** on average. The gap per marker between our two classical bounds goes to zero. The gap from the quantum total remains large.

![The half rate for fair markers and an alternative on the single-excitation sector](halftrain.png)

This result is for the prescribed independent signals. A sender allowed to choose a different code can achieve a higher rate. We have not changed the capacity of a quantum channel. The figure on the right also shows why counting perfectly answered questions misses some of the information.

## The geometry of a quarter-turn

After the supply is discarded, different total energies have no coherence between them. We may measure the total s first. This reveals nothing about the labels and allows a finer readout. Write $V_s$ for the subspace spanned by n-bit energy strings j of weight s. For input x the normalized sector vector has entries $(-1)^{x\cdot j}/\sqrt{\binom ns}$ there. The same vector applies to unequal single-marker excitation probability p, with the sector frequencies changed to $\Pr(S=s)=\binom ns p^s(1-p)^{n-s}$.

Refine a measurement into rank-one effects in these spaces. Refining cannot decrease classical mutual information. For an outcome with normalized vector v in $V_s$, Bayes' rule gives the posterior distribution
$$
 r_v(x)=2^{-n}\left|\sum_{|j|=s}\overline{v_j}(-1)^{x\cdot j}\right|^2 .
$$
This is the probability law for measuring v on every X axis. Turn every axis by a quarter of a cycle to Y. Each component of v gains the same phase $i^s$ up to convention. **The distributions are identical.** But X and Y product bases have all cross overlaps of modulus $2^{-n/2}$. The [Maassen–Uffink uncertainty inequality](halftrain-protocol.md) says their entropies sum to at least n. Any outcome therefore leaves at least $n/2$ bits uncertain. The two end sectors leave all n uncertain. Consequently
$$
 I_{\rm read}\ \le\ \min\left\{\chi_n,\ \frac n2[1-p^n-(1-p)^n]\right\}.
$$
The proof uses a continuous phase symmetry only to identify the two distributions. The binary outcome bases and the entropy rule are ordinary quantum inputs. The argument concerns a classical readout with no later disclosures.

## An instrument that approaches the bound

For any total s put $r=\min(s,n-s)$. Use all ways of choosing r disjoint unordered pairs. For each matching keep a basis string only when both members of every pair have **different** occupations. The leftover occupations then all agree. Each allowed basis string is compatible with exactly $C=\max(s,n-s)!/|n-2s|!$ matchings, by assigning each minority position to a distinct majority position.

1. Use the diagonal projector onto each matching's compatible strings divided by $\sqrt C$ as a measurement operator. The squared operators sum to identity on $V_s$. This is a coherent filter. Measuring all occupations and pairing afterwards would destroy the phases.
2. In each pair measure $(|01\rangle\pm|10\rangle)/\sqrt2$. Each sign gives the parity of the two input labels exactly. Within a particular matching the wave factorizes over the pairs since its phases are products and every orientation is allowed with equal modulus.
3. The matching probability is independent of x. The r parities are independent, so the result leaves $2^{n-r}$ equally likely labels and reveals exactly r bits in that sector. This accounts for every outcome, including empty lists.

A general collective instrument and a degenerate auxiliary record are allowed. The construction need not be efficient. For the fair binomial S, writing $t=\lfloor n/2\rfloor$,
$$
 \mathbb E\min(S,n-S)
 =\frac n2\left(1-\binom{2t}t4^{-t}\right)
 =\frac n2-\sqrt{\frac{n}{2\pi}}+O(n^{-1/2}).
$$
The first equality follows by summing $(n-2s)\binom ns=n[\binom{n-1}s-\binom{n-1}{s-1}]$ on the lower half and using symmetry. The second uses Stirling's formula. Together the bounds prove $\lim I_{\rm read}^{\max}/n=1/2$ at $p=1/2$. A preset pairing gives only $\lfloor n/2\rfloor/2$ bits. Changing p makes the constructed rate tend to $\min(p,1-p)$ by concentration. The present upper bound need not match away from balance.

## Two different senses of best

For each outcome the number of possible inputs is at least $2^{n-r}$. This is an instance of [Valyuzhenich's hypercube support bound](halftrain-protocol.md). A short proof suffices. The unsquared sum in the posterior is a nonzero multilinear polynomial of degree s in the input signs. Pick a highest monomial and fix all other signs arbitrarily. That coefficient remains nonzero, so at least one assignment of the chosen signs survives. This gives $2^{n-s}$ possibilities. Multiplication by the product of all input signs leaves the support alone and replaces s by $n-s$. The stronger of the two bounds follows, including for complex amplitudes. The pairing instrument attains it. Thus it maximizes the reduction in the logarithm of the list size, also on average after revealing the sector.

**A shortest list need not minimize Shannon entropy.** In the one-excitation sector project all X product vectors onto the sector to form a complete measurement. All outcomes have the same entropy by symmetry. The posterior for one is the uniform distribution times $u=(n-2k)^2/n$, where k is the number of negative input signs. The information is $\mathbb E[u\log_2 u]$ for a fair binomial k with zero terms omitted. At n=6 this is **1.009398 bits**, beating the pairing value one. Replacing only this sector improves the mean. Thus we have a finite counterexample to exact entropy optimality and a sharp limiting rate. The maximum Shannon information at general finite n remains open here.

## Measurement and checks

On four fair markers the joint instrument reports two exact signs on $6/16$ of trials. The preset one does so on $4/16$. The mean number reported is 1.25 versus 1. On 1,800 independent groups favor the joint law at 563 or more two-pair reports with both answers verified. Missing, partial and wrong answers score zero. Absolute bias at most .01 leaves directional binomial tails under .000002 for these two implementations. A device allowed to invent guesses can change this score. Verify matching labels, phase convention, number-sector filters and missing rates independently. This tests the proposed readers, without certifying optimality or exact zeros from finite observations.

The [direct matrices](halftrain-checks.csv) enumerate all matchings through six markers, check completeness, parity accuracy and posterior counts, and test X/Y distributions on complex vectors. The binomial formula is checked through 4,096 markers and the [alternative measurement](halftrain-edge.csv) through 2,048. Seed 69007, tolerance $10^{-9}$ and 30,000 simulated batches with a five-standard-error check on the primary score. A clock supplied after the source has disappeared cannot undo dephasing. A clock kept in relation to the markers during writing would change the state. Nothing in this calculation derives a scale D or the origin of an irreversible record.
