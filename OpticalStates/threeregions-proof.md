# A common source for three disjoint angular intervals

[Plain language](threeregions.md) · [Prior work and protocol](threeregions-protocol.md) · [Checks](threeregions-check.md)

## Claim

Use the ideal phase-zero [49C output](phaseprice-proof.md). Each of the three receivers independently chooses a category $c_i\in\{0,1,2\}$, corresponding to $\phi=(0,\pi/3,-\pi/3)$, and a tangent offset $x_i$ with $|x_i|\le1/120000$. Its actual dial reads $\phi_{c_i}+2\arctan x_i$. One setting-independent law of countably many shared instructions suffices for every joint sign probability in the 27 resulting boxes. Its Shannon entropy is finite. Given a shared instruction, responses factor into private Bernoulli laws. Flipping the local sign also gives the antipodal intervals.

The width is conservative. The result does not imply the existence of one law on the entire circle. No finite shared support suffices even on one of the six boxes containing a dark point, by [49F](localdial-proof.md).

## Reserve at the centers

Use the 64 coordinates indexed by triples $I$ from $\{*,0,1,2\}^3$. A star ignores that party, so each coordinate is the probability that every specified party gives minus on its indicated category. The empty coordinate is one. Inclusion-exclusion gives all 216 joint probabilities. From [the channel moments](switches-proof.md), writing $A_i=e(\phi_{c_i})$ for the specified sites and $k$ for their number, the coordinate equals

$$2^{-k}\left(1-\sum_i F_1(A_i)+\sum_{i<j}F_2(A_i,A_j)-\mathbf1_{k=3}F_3(A_1,A_2,A_3)\right)$$

with visibility one. The first components and dot products here are rational. Precisely six probabilities vanish among all 216, the three minuses when all categories are different.

There are $2^9$ deterministic plans, one minus bit for each reader and category. Exactly 265 avoid the six forbidden records. The [first rational law](threeregions-all.csv) verifies a positive probability of at least $1/2304$ on each. The [second rational law](threeregions-sparse.csv) gives at least $7/2048$ on **each** of the 58 allowed plans with at most one minus bit per reader. Those are the empty plan, 9 singletons, 27 pairs and 21 triples. Some other plans now get zero weight. To check either certificate sum the fractions over rows containing each specified set of bits. [verify_laws](threeregions.py) checks these 64 equalities, every individual sign and both probability floors with exact arithmetic. Only feasibility is used.

Start from the second law, holding each answer fixed throughout its category. The following replacements are made in the shared distribution before any angles are chosen. A site named in a replacement uses its designated response **only in the designated category** and otherwise gives plus. A site omitted from the replacement always gives plus.

## Correcting one non-dark coordinate

Take an index with $k\ge1$ named sites that does not describe a forbidden record. Its desired probability change is a sum of products $t\prod_i f_i(x_i)$ with $|f_i|\le1$. To see this, expand the tensor of minus effects about the centers. On each named site the three terms are the central projector, $-(d/2)X f^x_i$ and $-(d/2)Y f^y_i$ for $d=1/60000$. The two functions are the changes in cosine and sine divided by $d$. They have magnitude at most one because $|2\arctan x_i|\le d$. The bounded response for a central term is the constant one. Omit the product containing only central effects. Taking the state trace, the sum of the absolute coefficients $|t|$ is at most $(1+d)^k-1$ by submultiplicativity of the operator norm.

For each nonzero coefficient remove $|t|$ from each of the $2^k$ deterministic plans whose minus bits form a subset of the named bits. They are all allowed. Put the combined mass back using a uniformly random shared sign tuple $\sigma$ with product $\operatorname{sgn}t$. On a named site use minus probability $(1+\sigma_i f_i)/2$. The proper nonempty subproducts of the shared signs have zero mean. Thus all lower subset probabilities remain the same as before. On the full named subset the change is exactly $t\prod f_i$. Coordinates containing any other site or a different category at a named site get zero contribution both before and after the replacement. This is why a shared choice of target index never requires access to an actual remote dial.

## Correcting a dark coordinate

For a permutation of the three distinct categories we cannot debit the plan containing all three named bits. Use the [seven instructions of 49M](darkcube-proof.md) instead. At zero biases their sum of distributions equals one copy of each of the seven proper subset plans. For arbitrary biases the only changed minus coordinate is the desired triple product. In particular partial matches of the categories are harmless.

Reorder sites to the 49M convention $(1,2,0)$ for this designated triple. In that proof start at scale $j=3$, namely $r=10^{-4}/8=1/80000$. Its outer window still equals one on this smaller domain. For every term replace $w_j$ by $w_j/8$ and double each of its three local biases. Their weighted product stays fixed. The doubled biases are below one, since at $j=3$ the cube of their upper bound is at most

$$
\frac{8\cdot60\cdot48114\cdot4\cdot5\cdot1000}{128\cdot80000^2}<1
$$

and decreases afterwards. The sum of term weights is now $.001\sum_{j\ge3}1/[8(j+1)(j+2)]=1/32000$. Debit this amount from each of the seven proper subset plans for the designated target. Repeat for each of the six targets. All choices, including the designated permutation, are made at the source.

## Simultaneous cost and scope

Even if every replacement took its budget from the same row, the charge on that row would be at most

$$
9d+27[(1+d)^2-1]+21[(1+d)^3-1]+6/32000
<.002288<7/2048 .
$$

The [budget](threeregions-budget.csv) therefore remains positive. This establishes a common nonnegative normalized law. All nonempty coordinates have been corrected without cross effects. The infinite part is a finite collection of lists with a bounded number of terms per scale and tail weights of order $1/j^2$, so the shared entropy is finite. Independent local registration failure can be added by local postprocessing.

Only the stated preparation is covered. Knowing an instruction for one input does not define any dynamics on unknown inputs. Nor do the separate intervals cover an intermediate setting such as 30 degrees. Extending this law to all dials or excluding all such extensions remains a different problem.
