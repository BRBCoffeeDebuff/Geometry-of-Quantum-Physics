# 78H · Fourteen cards reproduce every label

[Index](README.md) · [Prior work and test design](lostone-protocol.md) · [Program](lostone.py) · [Data](lostone-data.csv) · [Deck](lostone-deck.csv) · [Labels](lostone-labels.csv) · [Completion](lostone-lift.csv) · [Controls](lostone-controls.csv) · [Trials](lostone-trials.csv) · [Replay](README.md#replay)

**Can we uncover a fake by keeping the name of every receiver?** For [these seven measurements](samerow.md) with uniform loss the answer is no at or below six sevenths efficiency. A deck of just fourteen cards reproduces every recorded probability, including the blanks. Draw one card at random before the apparatus chooses a setting. Draw afresh, with replacement, on each launch.

| Setting left blank | First card | Second card |
|---|---|---|
| 1 | 25 34 78 | 25 37 48 |
| 2 | 15 34 78 | 15 37 48 |
| 3 | 15 24 78 | 17 25 48 |
| 4 | 13 25 78 | 15 28 37 |
| 5 | 13 24 78 | 13 24 78 |
| 7 | 15 28 34 | 15 28 34 |
| 8 | 17 25 34 | 17 25 34 |

A pair such as 25 means “light the path shared by settings 2 and 5 if either of those settings is chosen.” The [wiring table](samerow-data.csv) translates every pair to a physical receiver. Each card has three disjoint pairs covering six settings. If it lists no pair containing the chosen setting, report nothing. Keep the duplicate cards.

For example in setting 1 the path 15 occurs six times, 13 and 17 three times each, and two cards give a blank. Divide by fourteen. The result is exactly the photon probabilities $(1/2,1/4,1/4)$ multiplied by $6/7$, with the missing $1/7$ recorded as a blank.

![Using every possible matching once gives some wrong labels. The weighted deck is exact. The right panel shows the minimum probability of changing a repeated answer among joint couplings.](lostone.png)

## Proof for every efficiency

Use the [78G preparation, physical addresses and scheduled raw flags](samerow.md). Write $p_e$ for the ideal squared projection on a supported ray $e$. The rays 15, 25, 34 and 78 have $p_e=1/2$. The other six have $p_e=1/4$. Each setting sums to one. At uniform efficiency $\eta$ the required probabilities are $\eta p_e$ at each occurrence, $1-\eta$ blank and zero for all other records. These laws include all four receiving devices. No timings, pulse energies or other preparations are being fitted.

The deck gives each ray exactly $12p_e$ copies and each setting two blanks. Thus it attains the full law at $6/7$. For $0\le\eta\le6/7$, use the deck with probability $7\eta/6$ and an entirely blank card otherwise. This is a joint table with identical answers at repeated paths. It also permits a contrived local realization in [78G's unrestricted class](samerow.md). With the same fixed generic wave, the eighteen incident row powers are distinct. A common hidden card can set the three narrow response bands before the independent setting choice. No explanation of such a device is assumed. Independent card draws reproduce independent trials even if the experimenter selects the next setting based on earlier records.

Above $6/7$, [the parity argument](samerow.md) rules out such a table. Thus the efficiency boundary is **exact for every statistic of this record**. Equal loss, the single fixed input and the specified settings matter. Keeping the names is still worthwhile for diagnosing failures of those assumptions.

## How much disagreement is unavoidable?

Imagine one hypothetical list of seven answers, one per possible setting. It may now give different answers for the same ray in its two appearances. Average over lists in any way that recovers the observed setting-by-setting distributions. This is a mathematical coupling of alternative experiments. Only one answer on each list is ever observed.

Let $D$ be the number of supported rays with conflicting bits on the list, and $K$ the number of settings with a valid single mark. Any coupling has $\mathbb E K=7\eta$. If $D=0$, $K\le6$ by parity. Always $K\le7$. Thus
$$
 7\eta \le 6+\Pr(D>0)\le6+\mathbb E D.
$$
Both lower bounds are attainable together,
$$
 \boxed{\min\Pr(D>0)=\min\mathbb E D=\max(0,7\eta-6)}.
$$

At efficiency one draw a card and fill just its blank setting $i$ by choosing an incident ray according to the ideal probabilities $p_e$. That ray was absent from the whole card because $i$ was unmatched. Its other occurrence remains off. Exactly one pair now disagrees. Each setting gets an additional $p_e/7$ for each of its rays, raising $6p_e/7$ to $p_e$. For intermediate efficiencies fill the blank with probability $7\eta-6$. Below the transition use the first construction.

At .95 efficiency at least 65% of hypothetical lists must contain a conflicting pair, and exactly that fraction suffices. This does **not** mean a detector has been observed changing an answer in 65% of physical trials. Even the full-efficiency construction gives exactly equal measured probabilities in both appearances of each ray. It refutes the inference from identical marginals to a common assignment.

The use of matchings, normalized inequality violations and joint couplings has [substantial prior work](lostone-protocol.md). The explicit deck and one-entry completion are the parts needed to check sharpness for this irregular, unequal-probability instance. We make no priority claim.

## Independent checks and limits

Run **python3 LocalExchange/lostone.py** in the [recorded environment](README.md#replay), seed 78008.

* Search for cards by pairing disjoint edges. There happen also to be fourteen *distinct* matchings of size three. Using every matching once fails. It gives path 34 five copies instead of six and path 37 four instead of three. The blanks and total rate still look right. Exact fractions verify the successful [deck](lostone-deck.csv) and [completion](lostone-lift.csv).
* Allow each of the six three-outcome settings a blank or one of three supported labels, and the remaining setting a blank or one of two. This gives $4^6\cdot3=12,288$ joint records without assuming matching structure. All other records have zero probability in the target law. Independently recompute the optical projections from the integer vectors. Minimize the two costs separately by linear programming with the single-setting marginals as constraints. At ten efficiencies the two optima agree with the formula within $10^{-8}$, with marginal residuals below $2.1\times10^{-15}$. Rational verification carries the proof.
* Simulations of the construction at five efficiencies with 4,096, 32,768 and 262,144 trials passed the six-standard-error diagnostic. Deleting just one occurrence of 25 creates a measurable marginal difference of $1/14$. Discarding blanks makes the raw score appear perfect.
* This is an identifiability calculation for the same [registered test](samerow-protocol.md). It adds no experimental decision. The exact boundary assumes no multiphoton contamination or dark reports. For such errors keep the adverse allowance and rejection threshold in [78G](samerow.md). Do not use the ideal disagreement formula as a confidence bound on measured imperfections.

**Assessment.** A deck makes the role of loss easy to see. The photon rule predicts the same raw probabilities with a shorter description and extends to other states and bases. The deck encodes the target weights by construction. It is a counterexample to identification, not a physical theory of a quantum. The next physical question is whether the repeated wave can be made identical by the apparatus itself without first assuming a smooth detector law.
