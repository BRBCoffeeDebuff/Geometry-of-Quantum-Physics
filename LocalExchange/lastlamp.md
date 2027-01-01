# 78C · Keep the name of the counter

[Index](README.md) · [Prior work and test design](lastlamp-protocol.md) · [Program](lastlamp.py) · [Data](lastlamp-data.csv) · [Mesh](lastlamp-mesh.csv) · [Power](lastlamp-power.csv) · [Controls](lastlamp-controls.csv) · [Trials](lastlamp-trials.csv) · [Replay](README.md#replay)

**Keep the identity of the receiver that fired.** Send equal power to three counters. If one is even slightly easier to trigger, it can light on every launch. A log saying “exactly one mark” looks perfect. A log saying “always A” gives away the trick.

There is a simple protection if one physical receiver always has the highest threshold. Imagine raising the other two thresholds to match it. Our chosen receiver can only get **more** opportunities to be the only one lit. And multiple marks can only become less frequent. We can use the [equal-threshold bound](quietpair.md) on this imagined apparatus.

![A single biased counter and changing priorities look different when we keep the physical labels. Power depends on the weakest reference efficiency.](lastlamp.png)

We need not know which counter is hardest, or the value of any threshold. The cost is a longer test. If the instruments can take turns being easiest, even tiny threshold differences can defeat this procedure.

## Proof with unequal or drifting thresholds

Keep [78A's three paths and independent common Haar rotation](threeports.md). At each scheduled launch let the incident field, hidden variables and three positive thresholds be committed before the choice. They may be arbitrarily correlated with the previous history. Require that one fixed physical index $j$ always has a highest threshold. Ties are allowed. The other two thresholds may cross and all three may change.

Let $p_j$ be the probability that only $j$ fires, and $M$ the probability that at least two fire. Couple to a hypothetical experiment at the same matrix and mixer, using the highest threshold at all ports. Write $S_*,M_*$ for the sole and multiple probabilities in that experiment. Then
$$
 p_j\le S_*/3,\qquad M\ge M_* .
$$
The first event is contained in the event that $j$ alone passes the common cutoff. The other two can only be switched off. The factor $1/3$ follows from exchangeability of the three hypothetical outputs under a fresh Haar mixer. The multiple event at common cutoff implies an actual multiple. These inclusions are pointwise. The common threshold need not be independent of the field.

At penalty $w=1/5$ the [78B bound](quietpair.md) gives $S_*-4M_*\le18/23$. Hence
$$
 \boxed{3p_j-4M\le18/23}.
$$
This holds conditionally on all prior trials. It is sharp for three equal thresholds at $11/23$ of a rank-one field's total action. More generally for $0<w\le1$ the same proof gives $3p_j-(1/w-1)M\le1-1/(4+3w)$. The comparison depends on a common **ordering** in time. Relabeling the outputs by software can destroy the meaning of the index.

## A fixed test when nobody knows the hardest index

Calculate three scores per launch. For counter $i$ give 3 if it alone fires, $-4$ if at least two fire, and 0 otherwise. Count every trial, including empty gates. Set $c=18/23+.007$. The .007 allowance covers a conditional failure probability of .001 moving a score by up to seven points. For each index compute
$$
 L_i=\sum_{k=1}^{220000}\log[1+.01(s_{ik}-c)].
$$
**Reject only if all three $L_i$ are at least $\log(1000)$.** The factors are positive. At the actual hardest index the conditional expected factor is at most one. Iterating gives $\mathbb E\exp L_j\le1$. Markov's inequality bounds the probability of rejection by .001, because rejection implies that particular product reached 1,000 at the fixed end. A separate .001 covers joint calibration risk. There is no factor of three on false rejection. This is an [intersection-union test](lastlamp-protocol.md). Across the registered decisions from 77S through 78C the allocated risks sum to at most .020.

**Power calculation.** Prepare one photon, rotate uniformly and record physical labels. The ideal unconditional probabilities are .82/3 at each sole receiver, .18 for silence and zero for a multiple. More generally each receiver needs its own lower efficiency guarantee, including leads and losses. Uniform mixing gives each an average of one third of the incident photon probability. A harmonic or time mode with a different response requires appropriate calibration. The [same gate and coincidence controls](quietpair.md) apply. Independently verify that the receiver ordering in the proposed wave law is maintained, for example by a stable hardware separation at one fixed port. An observed ordering of click rates alone cannot certify it.

A single index's log increment takes values $v_s=\log[1+.01(s-c)]$ for $s=3,-4,0$. For a lower comparison move .001 from the highest value to the lowest. This gives probabilities $p=(.82/3-.001,.001,1-.82/3)$ in that order. This distribution is stochastically no larger than each actual conditional increment under the protected reference. For $a>0$, the miss probability at one index is at most
$$
 \exp(a\log1000)\left(\sum_s p_s e^{-a v_s}\right)^{220000}.
$$
At $a$ near .63657 this is below .000371. The union bound for **power** now costs a factor of three, leaving at least .99888. [Conditioning a multinomial on the number of multiples](lastlamp-power.csv) checks the one-index comparison separately. With efficiencies .72, .87 and .87 the mean is still .82, but the first receiver's score is too low. That reference does not satisfy the uniform guarantee.

## Where the labeled test fails

Set $A=I$ so every rotation delivers one unit at each port. Pick a fresh physical index uniformly, with threshold $1-\epsilon$ there and $1+\epsilon$ elsewhere. This respects precommitment and works at any $\epsilon>0$. On .82 of trials send this field and otherwise send zero. Each port alone now fires with unconditional probability .82/3, there are no multiples and the blank probability is .18. This matches the [coarse records](lastlamp-controls.csv), even independently from trial to trial, without a permanent hardest index. It spends three units on a populated trial. There is no external power cap here. The construction also matches the conditional label law of a maximally mixed single photon with uniform efficiency. It need not match the dependence of a pure photon's label on the full analyzer matrix.

## Checks and decision

Run **python3 LocalExchange/lastlamp.py** in the [replay environment](README.md#replay), seed 78003. The simulation forms the powers from independent complex Gaussian QR matrices and checks the pointwise inclusions in five ordered settings. At [262,144 trials](lastlamp-data.csv), the equal optimum gave pooled score .78221 against .78261, while the fixed easy counter gave 1 pooled and zero at a hardest counter. [Deterministic triangles](lastlamp-mesh.csv) with cyclic index rotations agreed within .000016 on the finest mesh. [100,000 independent count batches](lastlamp-trials.csv) gave .99997 rejection when harms were concentrated on A, and zero when A had .72 efficiency. The risk guarantee comes from the product proof.

The extra bookkeeping avoids a numerical calibration of relative cutoff values. It still needs a stable ordering and does not explain a threshold or an action unit. Can an independently chosen common attenuation reduce the effect of small mismatches even when the order changes?
