# 28F · General separability proof including impossible histories

[Reader's guide and identical pulses](support.md) · [Sources and scope](support-protocol.md) · [Exact implementation](support.py)

A single transfer can occur early or late. Their amplitudes can overlap. If an independent preparation explains this interference, each participating launch must itself allow both possibilities. Then some weight must remain available for neither and for both. In a longer train two different groups of histories can require the **same** intervening outcome. The test below determines whether its probability is large enough for both.

## 1. Remove the unknown port direction exactly

Consider the [28E model](train.md) at finite length L. Let $\tau$ be any temporal qubit state block diagonal in total additions. This part allows mixed blocks. Let $R$ be its lift by the common direction integral with any probability measure and $m\ge1$. Assume the same mapping of internal labels at every time, up to known local unitaries.

**Claim.** $R$ is fully separable exactly when $\tau$ is fully separable. The forward construction from scalar products is local at every site with shared randomness. The other implication needs more work since discarding an unspecified label locally could destroy interference.

Define a mathematical decoding map. On a basis string of register states separate the occupancy string from the list of its active labels in temporal order. This is an isometry into a tensor product of a bit register and the direct sum of label spaces indexed by list length. Trace the list. In each total sector of the lifted state every string has the same unit label tensor $\bar z^{\otimes s}$. The decoding gives back $\tau$. The decoder is global and need not preserve separability on arbitrary inputs.

Suppose R has a decomposition into pure site products. For every pair of sites its two-active part has zero weight on the antisymmetric label space, by the common direction representation. Each product component must have that same zero weight by positivity. In one such product write each factor as $\alpha_i|0\rangle+|w_i\rangle$, where $w_i$ is an active vector. Two nonzero active vectors must be parallel since their tensor product is symmetric. Thus within that product all active vectors are scalar multiples of one unit direction. This includes the case with at most one nonzero vector. Decoding this product leaves its scalar site product averaged over one common phase on the occupied levels, hence fully separable. By linearity $\tau$ is fully separable. This argument uses neither the number of ports nor a full-support assumption on their direction distribution.

## 2. Determine which strings can occur in a product

For the rest require each nonzero total sector to have rank one, as in the lossless coherent pulse train. In unnormalized notation write

$$
\tau=\sum_{s=0}^L |A_s\rangle\langle A_s|,\qquad
|A_s\rangle=\sum_{|S|=s} A_S |S\rangle .
$$

Here S is the subset of occupied times. Normalizing the whole state does not affect this test. Let $\mathcal S_s$ be the family of subsets with nonzero amplitude at s. In any pure product decomposition, each product projected to weight s is zero or proportional to $A_s$ because a sum of positive matrices of rank one can have rank one only when their nonzero ranges agree. Projecting a decomposition onto total-number blocks is equivalently a common-phase average and preserves separability.

A product has some sites F fixed occupied, some outside H fixed empty, and the remaining $H\setminus F$ allowing both. Its support is exactly all S with $F\subseteq S\subseteq H$. Every weight between $|F|$ and $|H|$ occurs. At both endpoints there is just one string. For each strictly interior weight there are at least two, their intersection is F and their union is H.

This forces the following procedure.

1. For each $\mathcal S_s$ with at least two members take their intersection F and union H. Keep each distinct interval $[F,H]$ once. A product explaining any part of this sector must have exactly these fixed and free sites.
2. Require every slice of that interval, endpoints included, to be the **entire** observed support at its corresponding weight. Reject if any subset is missing or extra. This condition also implies distinct intervals have disjoint weight interiors. They can meet only at a shared singleton endpoint. An isolated singleton needs only a basis product.
3. Write $d=|H\setminus F|\ge2$ and choose $r_i=A_{F\cup\{i\}}$ for each free site. For each $1\le t<d$ require
   $$ A_{F\cup T}=c_t\prod_{i\in T}r_i,\qquad |T|=t,\quad T\subseteq H\setminus F $$
   with one complex $c_t$ per slice. These equalities are necessary since the ratios of occupied to empty amplitudes in each product must be proportional to the same $r_i$ by its first interior slice. Any t-dependent phase in $c_t$ cancels inside the projector. A phase that varies *within* the slice must pass the same test as a magnitude.

Products with one free site contribute only to singleton sectors after the common-phase average. They can be replaced by basis weights. Thus all remaining choices concern the allocation of singleton mass.

## 3. Use a known symmetric test on each interval

Undo the invertible local filters $\operatorname{diag}(1,r_i)$ at the free sites and drop fixed sites. Grant this interval left and right endpoint weights $u,v$ in the original normalization. The candidate state becomes a sum of projectors on **unnormalized** Dicke vectors $\sum_{|T|=t}|T\rangle$ with coefficients

$$
h_0=u,\qquad h_t=|c_t|^2\ (0<t<d),\qquad
h_d=v/\left|\prod_i r_i\right|^2 .
$$

There is no extra binomial factor in these coefficients. The trace of a Dicke projector in this convention is $\binom dt$. By [Yu, Theorem 1](https://arxiv.org/abs/1501.02957) or [Rutkowski et al., Theorem 9](https://arxiv.org/abs/1810.05522), full separability holds if and only if

$$
(h_{i+j})_{i,j=0}^{\lfloor d/2\rfloor}\succeq0,\qquad
(h_{i+j+1})_{i,j=0}^{\lfloor(d-1)/2\rfloor}\succeq0 .
$$

This use of the symmetric theorem is justified by the ratio check above. It would generally be wrong to insert the measured total populations of an arbitrary nonsymmetric train.

## 4. Resolve shared endpoints without a search

Order the intervals by their left weights. Each singleton starts with its full observed squared amplitude. Give the current interval all remaining left mass u. Increasing u only adds an empty basis product, so this choice never makes the problem harder. Among both moment matrices, exactly one contains $h_d$ and only in its bottom right corner. Require positivity of the other. In the remaining matrix write the upper block as B and the final cross column as b. The minimum admissible last entry is $b^\dagger B^+ b$, provided B is positive and b lies in its range. Otherwise reject. This is the [generalized Schur complement](support-protocol.md). The code eliminates pivots exactly, requiring every row with zero diagonal pivot to have zero remaining off-diagonal entries.

Convert that minimum to a right mass by multiplying by $|\prod_i r_i|^2$. Reject if unavailable. Subtract this mass from the right endpoint and proceed. For the first interval this uses no more right mass than any feasible allocation. Inductively, having at least as much available left mass can only lower the minimum right demand. Therefore the greedy test succeeds whenever a decomposition exists. Conversely each successful interval is separable by the two matrix tests. Reapply its local filters and fixed bits, sum all intervals, and add leftover singleton projectors. This recovers the original state, proving sufficiency. Empty sectors require no special convention. When all histories are present there is just one interval with L free sites for $L\ge2$.

## A boundary example and checks

On four launches give unit amplitudes to 0000, 1000, 0100, 1110, 1101 and 1111. Give 1100 amplitude z and every other string zero. The two intervals meet at 1100. Their one-free-addition slices each have two terms. The two-by-two positive matrix tests require at least one unit of squared weight at 1100 from **each** interval. Thus full separability holds precisely for $|z|^2\ge2$. Taking $z=1+i$ attains the boundary. At $z=1$ either interval could be explained separately with the entire shared weight. Using it twice fails. This is a mathematical fixture, without a claim that the original pulse family synthesizes arbitrary sparse inputs.

[23 exact fixtures](support-data.csv) include missing slices, phase changes, rank-deficient positive matrices, an incompatible zero pivot and independently constructed mixtures from phase-averaged site products up to six sites. [All 255 nonempty three-site patterns](support-three.csv) with every present amplitude one gave 76 passes. A separate expansion of the density matrices found a negative partial transpose below $-10^{-8}$ in all other 179 cases. The support code assigns the least significant bit to 000, next to 001, through 111. These are finite checks. General positivity of partial transposes is not used as a sufficient test.

Two limitations matter. A pure equal superposition of 01 and 10 is entangled, while the corresponding diagonal mixture of the same two outcomes is separable. Applying the single-vector test to that mixed block invents coherence. Also a perturbation of just $10^{-30}$ to amplitude 110 of the all-unit three-site example breaks the ratio equality. Exact rational arithmetic detects it and double precision loses it. Empirical zeros, phase errors and near-singular matrices require uncertainty sets or a separate robust witness. Neither structural test is a statistically valid rejection rule by itself.
