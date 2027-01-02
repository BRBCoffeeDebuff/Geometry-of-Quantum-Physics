# An exact local law on the eighteen auxiliary labels

[Reader](extrasigns.md) · [Protocol](extrasigns-protocol.md) · [Reproduction](extrasigns-check.md)

## Claim

The modified $6^\circ$ table of [49P](tangentbox-proof.md) on its eighteen labels per party, **without** duplicate endpoints, is local. It requires more flexibility than a single sign change per reader. This establishes feasibility of a finite auxiliary problem only.

For each of $-60^\circ,0,60^\circ$ in order, the six labels relative to the center are the left endpoint, the two inner tangent vertices, the right endpoint, then the intersections of the tangents at $6^\circ,30^\circ$ and at $30^\circ,54^\circ$. An inner group contains its first four labels. Use the modified table in which three minuses are forbidden for three different inner groups. It is invariant under reader permutations.

## Certificate

Draw a [card](extrasigns-cards.csv) with unconditional probability its integer charge divided by $10^{14}$. Permute its three strings uniformly, counting all six assignments even in ties. Each site reads its sign at the local label. These rows form a subprobability law, leaving some weight unspent.

Index minus moments by triples of labels, with a star for any site not queried. Write $R_I$ for the target probability of all specified minuses less the contribution of the cards. The empty coordinate is one less the total assigned probability. The [verifier](extrasigns.py) computes the card contributions by counting unpermuted minus indicators and adding the six transposes, with denominator $6\times10^{14}$. The target follows by expanding $\prod_{i\in I}(1-S_i)/2$ in the [49P moments](tangentbox-proof.md). For the forbidden triples it is exactly zero, and the integer counts vanish.

For each tuple $I$ add a plan answering minus only on the indicated label of each named reader. An omitted reader always answers plus. Give it probability

$$
w_I=\sum_{J\supseteq I}(-1)^{|J|-|I|} R_J .
$$

Here an extension fills zero or more stars, always keeping already specified labels. Indeed a plan contributes to the moment $I$ precisely when its own index extends $I$. Summing $w_J$ over extensions cancels all terms beyond $R_I$ by the binomial identity. Applying this also at the empty tuple proves normalization. This is ordinary inclusion-exclusion, implemented by subtracting the sum of non-star entries from the star entry along each of the three axes in turn.

Of the $19^3$ plans, 384 are forbidden and have zero weight. For all other 6,475 plans the verifier bounds the weight strictly between $10^{-12}$ and $10^{-6}$ with outward interval arithmetic at 27 decimal digits. The observed tight range is approximately $1.92$ to $2.01$ times $10^{-9}$. All weights are defined by the formulas, never rounded to the displayed values. This proves feasibility over the reals. Inverting the moments gives all the joint signs.

## Why the earlier inequality fails

The [one-switch certificate](tangentbox-dual.csv) was bounded on a restricted list of columns. This distribution violates its ceiling on average by more than .020832, hence at least one of its deterministic sign assignments exceeds that ceiling. The transformed sign changes used in 49P can occupy several entries. The target is unchanged. No physical nonlocality follows.

If endpoints are duplicated and their new copies treated as regular labels, feasibility of the smaller table alone cannot imply feasibility of the larger. To use this construction on actual circles we also have to restore the altered triple rates. The required extra probability reserve was not forced in this certificate.
