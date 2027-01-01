# 78O · How much one private phase can do

[Index](README.md) · [Prior work and test design](twoplates-protocol.md) · [Program](twoplates.py) · [Data](twoplates-data.csv) · [Cards](twoplates-decks.csv) · [Upper certificate](twoplates-dual.csv) · [Partitions](twoplates-mesh.csv) · [Samples](twoplates-samples.csv) · [Trials](twoplates-trials.csv) · [Replay](README.md#replay)

**Which detector answered is worth keeping.** Give one of four receivers a phase shift that nobody else knows. The classical readers can still arrange to give exactly one answer every time. But if we choose receiver B, the pattern of *which one* answers can expose the arrangement. With the original wiring their exact imitation of all the photon probabilities ends at **8/9** efficiency.

![The connections remaining after privately rotating B form a triangle with a tail. Limits on sole reports and on full-record efficiency for different placements.](twoplates.png)

The orange link 48 joins settings 4 and 8. One simple scoring rule is to count a solitary report on that path as a failure **when the setting is 8**. Keep the launch. Count any other solitary supported report as a success. A blank, a guard or multiple reports always fails. The classical ceiling is **6/7**. A photon with efficiency .95 gives **91.61%** success before additional faults, since just one quarter of one of seven settings loses credit.

This comparison is conditional on the optical assumptions below. It is a design and a mathematical counterexample to using just the number of marks. There are no experimental observations here.

## The two preparations

Use [the same instrument](samerow.md) with a uniform choice of setting after commitment. Each two-digit path name denotes the same optical row at the same receiver at its two occurrences, apart from potentially different **scalar phases**. For reference the supported names are

| Setting | A | B | C | D |
|---|---|---|---|---|
| 1 | 13 | 15 | 17 | – |
| 2 | 24 | 28 | 25 | – |
| 3 | 13 | 34 | – | 37 |
| 4 | 24 | 34 | 48 | – |
| 5 | – | 15 | 25 | – |
| 7 | 78 | – | 17 | 37 |
| 8 | 78 | 28 | 48 | – |

* **Photon.** One excitation in $\psi=(0,1,-1,0)/\sqrt2$. All output phases drop from the squared projections. The probabilities are $\eta/2$ for each occurrence of 15, 25, 34, 78 and $\eta/4$ for each other supported occurrence, with blank probability $1-\eta$. Dashes are measured guard ports with ideal probability zero.
* **Wave alternative.** Allow any precommitted classical field, receiver tapes and shared receiver clocks. Draw a common source angle uniformly and independently of these. Rotate the entire waveform at each selected private receiver by an additional independent uniform angle. Neither the setting nor the angle choices can reach isolated readers by any other channel. Responses are arbitrary measurable local functions. For upper bounds only the repeated-row identity up to phase matters, and guards can be silenced. The constructive lower bounds use particular small fixed phase changes and a pulse distinguishably close to $\psi$. These bounds apply to the **family** allowing those choices. A precisely known classical input direction or exactly equal phases can exclude the construction.

Condition first on everything fixed before the common angle is drawn. Private rotations make the private flags independent of all other flags and of the common angle. The marginal law at a private name is the same on both appearances. Sample a bit once per such name for the two hypothetical settings and condition on all these sampled bits. This preserves each actual setting's law. For every remaining name the two marginal probabilities are still equal by uniformity of the common angle. Joint flags at one setting may be very dependent.

## A short proof for B that allows simultaneous flags

Let $a,b,c$ denote the fixed private bits of 15, 28, 34 respectively. Use the scoring rule above. Write $+e$ for a required report on path $e$, and $-e$ for required silence. In each row suppose that all settings in the indicated argument succeed.

| $abc$ | Implication or conflict |
|---|---|
| 000 | 5 needs $+25$, so 2 needs $-24$. Then 4 needs $+48$, forbidden at 8. |
| 001 | 3 needs $-13$, so 1 needs $+17$ and 7 needs $-78$. But 8 needs $+78$. |
| 010 or 011 | 5 needs $+25$ and 2 needs $-25$. |
| 100 | 1 needs $-13$, so 3 needs $+37$ and 7 needs $-78$. But 8 needs $+78$. |
| 101 | 4 needs $-24$ and 5 needs $-25$. Then 2 is empty. |
| 110 | 2 needs $-24$, so 4 needs $+48$, forbidden at 8. |
| 111 | 1, 3 and 8 require $-17,-37,-78$, leaving 7 empty. |

Why can we compare answers across settings? The **links actually used within any one row form a tree**. Sample the flags at its root, then at each child conditional on the one answer it shares with its parent. Equal marginal probabilities ensure the child's original distribution is recovered. Zero-probability conditionings can be ignored. Unused links need no consistency in this artificial joint sample. Thus a failure somewhere in the tree is certain, so the sum of the original failure probabilities over its settings is at least one. Average over the private bits and the hidden preparation to get the $6/7$ ceiling. A single joint sample for the whole triangle is never assumed.

The photon score is $(27/28)\eta$. Equality with $6/7$ occurs at $\eta=8/9$. The following mixture **attains the entire law** there. Choose uniformly from nine cards. Seven cards each mark the three listed paths whenever present. Two are copies of the final card.

| Copies | Always on | Additional rule |
|---|---|---|
| 1 | 25, 34, 78 | — |
| 1 | 17, 25, 34 | — |
| 1 | 15, 34, 78 | — |
| 1 | 15, 28, 37 | — |
| 1 | 15, 28, 34 | — |
| 1 | 15, 24, 78 | — |
| 1 | 13, 24, 78 | — |
| 2 | 25, 48 | Choose one of the two triangle links at each of 1, 3, 7 with probabilities one half each, as below. |

All unlisted paths are silent. For example 13 occurs on one deterministic card and has half a chance on each of the two final copies, giving $2/9$. Using only the last card gives one report on every launch, while badly distorting the distribution. Extra common independent blanking covers all smaller efficiencies.

## All placements and the optical construction

| Privately rotated | Maximum sole supported rate | Largest uniform efficiency for exact imitation of all records |
|---|---|---|
| none, or D alone | 1 | 1 |
| A alone or C alone | 1 | $10/11$ |
| B alone | 1 | $8/9$ |
| any two or more | $6/7$ | $6/7$ |

With any two chosen receivers the remaining graph has no cycle, as one can check by repeatedly removing leaves. Glue *all* the remaining flags as above. A fixed table has an even total of supported marks across the seven settings. The [matching construction of 78H](lostone.md) attains the resulting limit. Giving all ports the same extra random phase instead would preserve the [78N imitation](sharedclock.md).

For one or zero private ports, the [explicit sets of cards](twoplates-decks.csv) use only disjoint whole links and cycles of half-weight links. To see why this is a natural search, assume first that no multiple reports ever occur. At fixed private bits the remaining marginal weights are nonnegative, sum to at most one at each setting, and vanish beside a fixed mark. At an extreme point, the strictly fractional links can only be disjoint odd cycles with weight one half. Here is the elementary argument. In a connected fractional component the number of independent tight vertex sums must be at least the number of edges, or a small two-sided perturbation is possible. A tight vertex has degree at least two. A tree has at least two slack leaves. With a cycle one needs exactly as many edges as vertices, all tight, hence just a cycle. An even cycle allows alternating perturbations, and an odd cycle forces halves. This is the special case of [Behrend's vertex result](twoplates-protocol.md). The program also permits redundant even cycles.

To implement **all cards with one fixed optical device**, perturb the real classical direction slightly so the powers for distinct names are distinct. The script normalizes $\psi+10^{-4}(1,3,13,41)$ and checks separation, including guards. A local power lookup can identify a name. More generally the finite set of accidental equalities lies on a finite union of proper hyperplanes. Choose even $K$ and add $+\pi/(2K)$ at the first appearance of every supported name and $-\pi/(2K)$ at its second. For a half-link, orient its cycle and use the sign of $\sin(K\arg z)$, inverting that sign if needed so the outgoing end answers when $\cos(K\theta)>0$. The incoming end then answers in the complementary half. Each cycle vertex has exactly one outgoing and one incoming link. Private links never need this rule. Real input signs disappear because $K$ is even. This is an optical realization in the allowed noiseless classical family with no access to other ports. It relies on unlimited discrimination and on specifically chosen phases. It says nothing about a generic uncontrolled phase error.

## Checking the bounds independently

The [data table](twoplates-data.csv) gives nonnegative scores for a sole mark on each name, with every other record worth zero. For B it gives the symmetric half-credit version for 48, the average of two valid rules each refusing credit at one end. The lab decision uses only the rule refusing credit at **8**. The separate [integer certificate](twoplates-dual.csv) covers precisely that rule. For A and C the half-credit scores have ceiling $5/7$ and photon mean $11\eta/14$. These are diagnostic bounds, with no additional statistical decisions.

The second calculation allows **any** distribution over simultaneous unrotated flags at each setting subject just to equality of the two marginals for every repeated unrotated name. For fixed private bits let $x_{v,S}$ be the probability of set $S$ at setting $v$. The constraints are normalization at each setting and the difference of the two marginals being zero. Maximize the sum of setting scores. The code checks exact rational primal probabilities and upper certificates. For example each row of the B certificate places a constant at each setting plus a coefficient for each reported unrotated path at its first appearance and the opposite coefficient at its second. This dominates the score pointwise. Summing expectations cancels the differences and leaves six. This test with arbitrary collisions is stronger than checking only mixtures without collisions.

One failed shortcut is worth keeping. Altering the coefficient of 48 in an arbitrary optimal symmetric certificate by half a unit need not prove a one-sided rule. A collision containing 48 still scores zero and its inequality can break. Re-solving for each one-sided score works. The direct tree proof avoids that choice entirely.

## Instrument and reproducibility

Choose B and one decision. Require **1,814 successes in 2,048 scheduled launches**. At .95 uniform photon efficiency and .005 adverse faults per trial on each side the protected rates are .862143 or less versus .911071 or more. With these conditional bounds the binomial tail is .000855 or less and power exceeds .99995. Allow .001 joint calibration risk, bringing the prospective allocation since 77S to .036. Independently audit single-excitation purity, loss, dark and coincident marks, time windows, recovery, phase distributions and every optical mode accessible at the receiver. A common shift can be supplied at the source and a private one at B. Phase-only equivalence and independence must survive conditioning on the hidden state and past. A perfect digital approximation does not follow from a fine grid. See [78N](sharedclock.md). The number of private controls here counts output locations in this fixed wiring, excluding the common source angle.

Run **python3 LocalExchange/twoplates.py** in the [recorded environment](README.md#replay), seed 78015. The code solves all 16 placements and checks both exact coefficients and independent optical simulations at $K=4096$. The 8, 64 and 512 cell partitions give maximum error below $10^{-9}$ across the 16 patterns. Erasing the phases breaks the cycle constructions. Independent 50,000-launch checks per setting in six configurations have maximum frequency error .00534. The standard photon calculation needs only the prepared state, the bases, the detector law and the efficiency. The imitating cards add substantial structure.

Can **changing which physical receiver gets each path**, while keeping both appearances together and each basis intact, make one private rotation enough even for the plain one-mark test?
