# 78M · Which repeated answer can we lose?

[Index](README.md) · [Prior work and test design](unsafeport-protocol.md) · [Program](unsafeport.py) · [Data](unsafeport-data.csv) · [Mixtures](unsafeport-cert.csv) · [Full tables](unsafeport-checks.csv) · [Moving exception](unsafeport-moving.csv) · [Controls](unsafeport-controls.csv) · [Tails](unsafeport-trials.csv) · [Joint simulation](unsafeport-joint.csv) · [Replay](README.md#replay)

**The name of the unreliable path matters.** Keep all labels and blanks in [the seven measurements](samerow.md). If one fixed path can give different answers on its two appearances, the total number of single marks can be perfect. The *distribution* of those marks still restricts the imitation.

![How the largest imitable efficiency depends on which repeated answer may differ.](unsafeport.png)

| Which path can give different answers? | Highest uniform photon efficiency whose complete record can be copied |
|---|---:|
| None | $6/7$ |
| One fixed path of ideal weight $1/4$ | $12/13$ |
| One fixed path of weight $1/2$, or any two distinct paths | $1$ |
| Just one quarter-weight path, but its identity may change between trials | $1$ |

These are exact limits for the specified preparation and answer tables. They show where an observable label check helps. They also show why it cannot replace every assumption about what a receiver can learn.

## Four lists defeat a moving exception

Read across the seven possible settings. The entry is the path that would fire there. A repeated number normally occurs twice, once per setting sharing that path. Draw a line uniformly before the experiment. The only number that breaks the pairing is bold.

| 1 | 2 | 3 | 4 | 5 | 7 | 8 |
|---|---|---|---|---|---|---|
| **13** | 25 | 34 | 34 | 25 | 78 | 78 |
| 15 | 24 | **13** | 24 | 15 | 78 | 78 |
| 15 | 28 | 37 | **48** | 15 | 37 | 28 |
| 17 | 25 | 34 | 34 | 25 | 17 | **48** |

Every column has exactly the [required photon probabilities](samerow-data.csv). For instance 13 occurs once among four choices in each of columns 1 and 3. It never occurs in both columns on the **same** list. The exception need only alternate between 13 and 48. The setting itself need not be known before the draw.

## Proof for every fixed subset

The state and measurements are those of [78G](samerow.md), with uniform efficiency $\eta$, no spurious marks and no coincidences. Label the seven settings by vertices and the ten supported paths by edges. Let $p_e$ be a path's ideal probability at each of its ends. Say a path is *trusted* if it is guaranteed the same binary answer at both ends, conditional on all earlier common causes. A free path may have arbitrary answers, whether or not they differ. The trusted set $T$ is fixed. Let $W=\sum_{e\in T}p_e$. The necessary and sufficient condition for reproducing every label and blank is
$$
 \boxed{\eta W\le3,\qquad 0\le\eta\le1.}
$$

**Necessity.** There are no multiple marks in the target distribution, so every list of positive weight lights disjoint trusted pairs. At most three disjoint pairs fit among seven vertices. Their expected number is $\eta W$.

**Sufficiency.** Give trusted edge $e$ weight $x_e=\eta p_e$, with all other weights zero. By [Edmonds' matching theorem](unsafeport-protocol.md) these weights can be realized by randomly choosing disjoint edges if they are nonnegative, each vertex carries weight at most one, and each odd subset of $s$ vertices carries at most $(s-1)/2$ of internal edge weight.

The vertex condition follows from the photon probabilities. For one vertex the internal weight is zero. For three vertices, any two distinct internal edges have an endpoint in common. Their optical vectors are mutually orthogonal, so squared projections sum to at most one. For five vertices, start with the full unattenuated sum $7/2$ over all edges. Removing the other two vertices subtracts one at each and adds back their shared weight, if any. That weight is at most $1/2$, giving at most two. Deleting edges or reducing efficiency cannot increase any of these sums. Only the seven-vertex condition remains, exactly $\eta W\le3$.

After drawing a matching, fill each still-empty vertex independently with its own free outcomes or a blank. Divide the target probabilities of these possibilities by the probability that this vertex was empty. They sum to one after division. If the denominator is zero, no fill is needed. This gives precisely the full law. The same proof works for unequal losses when each trusted edge still has equal probabilities at its two ends and every probability is no higher than its own ideal value. Use the actual trusted probabilities in the sum and the actual residual law at each vertex.

In particular, deleting a single quarter-weight edge leaves $W=13/4$. Deleting a half-weight edge leaves $W=3$. This also explains why simply refusing to trust any of the six quarter-weight paths loses the test. An **unknown fixed exception** is a different statistical hypothesis.

## An observable test with one unknown fixed exception

For each of the six quarter-weight names, compute the number of launches giving exactly one supported mark **other than that name**. A sole mark on the excluded name is a failure. Keep every launch in all six denominators. For the true exception, seven successes on one prewritten list are impossible since the remaining names occur in pairs. The conditional score is at most $6/7$ even if blanks and extra marks occur in the apparatus. The other scores need not obey this bound.

The photon comparator at .95 efficiency has mean success $.95(1-2(1/4)/7)=.88214286$ for each omission. Allow .005 additional adverse probability per gate on either side. In **32,768 scheduled trials**, reject the union of six fixed-exception models only if **all six scores are at least 28,444**. Under any such model the chance of rejection is at most the true exception's upper tail, .0009471. No sixfold inflation on this side is needed. For power use a union bound on the six lower tails. The protected power is at least .999998. These bounds use successive conditional probabilities as in [78G](samerow.md). With .001 joint calibration risk the nominal allocation from 77S through 78M is .032. No additional decision is based on which other subsets fit.

Record the four simultaneous flags, optical setting, gate and failure history. Independently check source purity, timing, end-to-end efficiency, afterpulsing, incomplete recovery, accidental coincidences and direct cross-talk. Crucially the proposed tally requires independent reason to trust all but one weak path **for the whole experiment**. Arbitrary unobserved imperfections do not satisfy this premise by default.

## Why extra calibration alone can fail

An output row $u$ and $e^{i\alpha}u$ have identical direct intensities on **every** input. However small $\alpha$ is, a phase-sensitive local receiver with a reference can tell the two waves apart on any known nonzero input in an ideal noiseless model. Choose distinct tiny phase offsets for distinct names and, on a free name, distinct offsets for its two appearances. The prepared classical amplitude proportional to $\psi$ is nonzero at every supported output. A generic choice gives distinct local signatures wherever intended. At the four physical receivers a lookup rule and the shared list can now implement the assigned answers. Repeated signatures on trusted names retain the same bit. Guards are silent.

If all supported occurrences are free, a local signature can identify the full setting whenever a mark is needed. An unrestricted common seed can sample a list of the desired conditional outputs in advance. This is a counterexample to inferring context blindness from direct power checks, even infinitely many. It does **not** defeat an exact phase-sensitive calibration, nor a physically justified restriction to phase-blind responses. A finite set of additional distinct nonzero signatures can also be handled by a finite table if there is no physical precision or regularity limit. Coincident signals that genuinely force a common answer are exactly the issue. Matching unconditioned calibration rates need not test the same hidden state.

## Independent checks

Run **python3 LocalExchange/unsafeport.py** in the [recorded environment](README.md#replay), seed 78013. All 1,024 trusted subsets were solved independently over the 51 matchings. Rationalized weights were rechecked exactly, including the endpoint cases. A second optimization over the 12,288 blank-or-label lists of [78H](lostone.md) verifies the selected cases including every single exception. Its moving-exception solution above is checked in fractions. Complex propagation of 4,101 inputs preserves output powers to below $10^{-15}$ at phase tags as small as $10^{-10}$ radians in maximum amplitude angle. The [joint simulation](unsafeport-joint.csv) uses 100,000 multinomial batches per reference. Discarding blanks would artificially raise the nominal omitted-name rate to $13/14$. The proof uses the unconditional probabilities.

The fixed-state projection calculation is shorter than the imitation. The label test salvages one specific failure of repeatability. It leaves the most interesting physical question open. Can a **lack of any accessible phase reference** enforce the same answer whenever only the phase of a local wave differs?
