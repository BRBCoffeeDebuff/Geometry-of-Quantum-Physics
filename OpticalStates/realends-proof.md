# A sufficient condition for exact simulation on the circles

[Reader](realends.md) · [Checks](realends-check.md) · [Protocol](realends-protocol.md)

Use [49Q's eighteen labels](extrasigns-proof.md) and its modified sign table. Put $W=1/625$. For each bijection from three readers to the three special arcs, assign probability $W$ to each of seven instructions. In the assigned group of four labels the readers answer minus on any proper subset of the three readers, one subset per instruction. Elsewhere they answer plus. Use a fair mixture with the reflected version. This gives $42W=.0672$ in total.

## Certifying the reserve

Index labels from zero. Reflection about the horizontal axis sends $i$ to $15-i$ for $i\le15$, and to $33-i$ with a sign reversal for the last two. It exchanges the two outer special groups and preserves the set of bijections. Consequently for half of each reserve the outside answers on the last two labels become minus.

The following pieces reproduce the modified table exactly.

* The [7,578 cards](realends-cards.csv) have total integer charge 93,278,705,001,108 with denominator $10^{14}$, using the six permutations as in 49Q.
* Include the reserved rows and the angular reflection of each of the 6,475 allowed sparse plans of 49Q with weight $10^{-9}$ per reflected plan.
* Subtract these contributions from all target minus moments, including the empty moment. Pay the residual by the 49Q inclusion-exclusion formula on the **unreflected** sparse plans. [The interval calculation](extrasigns.py) bounds the 6,475 nonzero probabilities between $7.9\cdot10^{-10}$ and $2.1\cdot10^{-9}$ (the code enforces the looser $10^{-12},10^{-6}$). The other 384 are exactly zero. These formulas define the real weights.

For example, if $l$ readers are required to give a minus on their assigned groups and the others are unused, the number of compatible proper subsets is $2^{3-l}-1$. An outside label with a fixed minus contributes no constraint, while a fixed plus makes that term zero. The reflected sparse counts are a three-axis application of the reflected local minus-indicator matrix to the allowed-plan mask. This checks the actual probability law independently of the optimization.

## Restoration

Let $K$ be the three-minus rate of the ideal source on the three distinct physical arcs, in their canonical order. Suppose
$$K(x,y,z)=\sum_j w_j f_j(x)g_j(y)h_j(z),\qquad
0\le f_j,g_j,h_j\le1,\quad w_j\ge0,\quad\sum_j w_j\le W.$$
The variables are local half-angle tangents about $60^\circ,-60^\circ,0^\circ$, respectively. Draw the index independently of settings. Replace $w_j$ of **each** reserved row by the corresponding [seven-row instruction](darkcube-proof.md) in the assigned groups only, retaining the outside answers. Split equally across the two reserve variants. The unused part stays as before. For any strict subset of matched readers the seven rows have unchanged subset moments, including when outside answers are fixed minus. When all match, the only altered minus moment is the triple, raised from zero to $K$. At most one assignment can fully match. This works also for any fixed outside answers if the corresponding finite-law reserve has been certified.

Inside an arc the ordinary labels are selected by private interpolation as in [49P](tangentbox-proof.md). All four labels belong to that group. For the new instructions the reader uses the physical angle instead. The original three-minus probability was zero for three different inner groups, since interpolation is convex. Every other combination of physical inner settings and exterior labels already has the desired multilinear moments. Consequently the repaired model reproduces the unmodified moments on this enlarged alphabet.

## Extending the alphabet to every direction

In a gap, select privately between the adjacent tangent vertices, including **physical** endpoints where applicable, and a fair sign at the origin. Use antipodal reversal when necessary. The geometric weights are nonnegative and sum to one because the unit arc lies in the corresponding fan of triangles from the origin to the circumscribed boundary. The expectation vector is the requested unit vector. Independent private draws and separate multilinearity recover every desired sign moment, including when several gaps call endpoints at once. Inclusion-exclusion gives every sign probability. Nothing here depends on knowing whether the other readers made similar calls.

This proves a conditional extension. It gives neither the stipulated positive factorization at this price nor an optimal price. Any such formula must have total weight at least the maximum of $K$, since each product is bounded by one.
