# 90W · Why deliberately lose an eighth of the pulse?

[Index](README.md) · [Prior work and test design](missingstep-protocol.md) · [Program](missingstep.py) · [Data](missingstep-data.csv) · [Lists](missingstep-enumerated.csv) · [Rates](missingstep-rates.csv) · [Power](missingstep-power.csv) · [Replay](README.md#replay)

**Sending a little light to a dump lets us compare two settings on one launch.** Consider a splitter in eighths. At 3/8 the first lamp says yes. At 4/8 suppose it would say no. If full splits always give exactly one light, the second lamp would then say yes to its 4/8 share. Give the first lamp 3/8 and the second 4/8 simultaneously, losing the remaining eighth. Both would light. A single photon cannot do that in ideal counting.

Try the same comparison at every neighboring pair of interior settings. The first lamp's hidden instructions can now change only from no to yes. **One random cutoff suffices and, within this local model, is forced.** Nobody has to assume that adding light helps a lamp fire. Ordinary photon theory has a shorter starting point here. It assumes one excitation and applies the squared-amplitude rule to the two lamps and the dump.

![A reversed pair of answers and the fraction of ordered instructions certified in several counting scenarios](missingstep.png)

## The premise doing the work

Choose fractions $0=p_0<p_1<\ldots<p_n=1$, independently of previously prepared information. Deliver powers proportional to $p_i,1-p_j$ for $i\le j$ with the remainder $p_j-p_i$ lost, all in a calibrated common pulse. A lamp sees only its own local pulse and information available before the setting. In particular the second lamp must receive the same local input whenever $j$ is repeated. Any phase, timing, stray field or gain that reveals the partner setting invalidates this comparison.

Include private random tapes in the hidden draw. Let the two lists of binary responses be $A_i,B_j$ with the second list indexed **backwards**. No independence between lists is required. A global choice comparing two shares directly need not furnish these local lists.

## Threshold theorem and minimal loss settings

At each full split impose the ideal probabilities $(p_i,1-p_i)$ of the two sole events. Thus $B_i=1-A_i$ for all $i$ almost surely, $A_0=0$ and $A_n=1$. At each $(i,i+1)$ with $1\le i\le n-2$, require no doubles. Then
$$
 A_i B_{i+1}=A_i(1-A_{i+1})=0 .
$$
There are finitely many constraints, so they hold together with probability one. Consequently there is a single $K$ such that
$$
 A_i=1_{\{i\ge K\}},\qquad B_j=1_{\{j<K\}},\qquad
 \Pr(K=k)=p_k-p_{k-1}.
$$
Conversely these lists give the full probabilities at every permitted pair, including the correct blank probability. This is [30N's construction](../Absorption/locality.md) recovered from probabilities alone, without the energy minimum in [79S](conefill.md).

**Each interior comparison is needed**, even if every other permitted pair is checked. Delete $(i,i+1)$. The largest possible hidden probability of a downward step there is
$$
 r_i=\min(p_i-p_{i-1},p_{i+2}-p_{i+1}).
$$
Indeed a reversal forces $A_{i-1}=0$ and $A_{i+2}=1$ by the surviving longer comparisons. It uses part of both neighboring upward steps. For equality take mass $r_i$ from each of the original threshold rows $K=i$ and $K=i+2$. Change the two-bit blocks at $i,i+1$ from 11 and 00 to 10 and 01 respectively. Keep the second list complementary. All marginals are unchanged and only the omitted pair can now give doubles.

### What is shared?

If the two devices use a discrete common seed and otherwise conditionally independent private randomness, each list separately determines $K$. Conditional independence and perfect agreement force $K$ to be a function of the common seed almost surely. Its entropy is therefore at least $H(K)$, attained by sharing $K$ itself. This is $\log_2 n$ bits on an equal grid, three bits for eight intervals. Count any prior shared preparation as part of that resource. This is an entropy requirement for this representation. It does not measure heat, derive the uniform probabilities or require fresh independent information on successive uses.

## Imperfect observations

Score a failure at an interior full split for a blank or double, at either endpoint for any response other than the correct sole event, and at an adjacent loss setting for a double. Denote these probabilities by $e_j$ over the full list of settings. The fraction of instructions on this grid following some common threshold is at least
$$
 \left[1-\sum_j e_j\right]_+.
$$
A union bound suffices. It holds for any local representation fitting the data. It does not ensure that such a representation exists or that the threshold weights are exactly uniform. Observed marginal rates must be checked too. The total deviation of the first cumulative rates from any chosen good-row extension at each individual index is at most the bad mass.

Use $n=8$ with 15 settings, independently prepared attempts and 10000 triggers per setting. Compute simultaneous one-sided Clopper–Pearson upper limits at risk $.005/15$ each. Add .005 total independently bounded systematic error to their sum. Claim at least 90% ordered only when this sum is at most .10. Keep every trigger, counting missing or unresolved events as failures. Check indistinguishable repeated pulse shapes, dump isolation and timing, response drift, dark signals and recovery. At zero errors the resulting lower bound is .9830.

The [conventional forecast](missingstep-rates.csv) uses 0, 1 and 2 photon probabilities in the [scenario table](missingstep-power.csv), common efficiency $\eta$ and independent dark probability $d$ in a fixed window after full recovery. For combined share $q$ of a set of $m$ ports the no-click probability is $(1-d)^m\sum_k P_k(1-\eta q)^k$. Subtraction gives all four records. With .5% inefficiency, .1% vacuum, .05% pairs and $10^{-5}$ dark probability, the certification succeeded in .9476 of 5000 forecasts (standard error .0032). At 1% inefficiency in the specified noisier scenario it never passed. Those are illustrations of sensitivity, not evidence that the devices carry hidden thresholds.

Run **python3 -B LocalExchange/missingstep.py** in the [pinned environment](README.md#replay), seed 90023. Enumerating all 65536 paired instruction lists on eight levels leaves 64 after the exact full structural checks and seven after adding the loss tests. Independent linear programs verified the omission bound through seven intervals on equal and unequal partitions to $10^{-8}$.

**Decision.** The geometry of excluded pairs explains the order of a possible response table. The observed marginal weights supply the distribution. No energy unit follows from the argument.
