# Full-circle locality with finite shared entropy and infinite support

[Overview](allangles.md) · [Protocol](allangles-protocol.md) · [Checks and code](allangles-check.md)

## Claim

Take the phase-zero input $(|0\rangle+|1\rangle)/\sqrt2$ and the three Kraus operators in [49C](phaseprice-proof.md). Reader $i$ chooses any angle $\theta_i$ and measures $X\cos\theta_i+Y\sin\theta_i$ with outcomes $\pm1$. Use identical phase origins. Equivalently, for directions $a,b,c$ on the unit circle the sign moments are

$$
F_1(a)=5a_x/8,\quad F_2(a,b)=a\cdot b/2,\quad
F_3(a,b,c)=3(a_x b\cdot c+b_x a\cdot c+c_x a\cdot b)/16.
$$

The shortest quantum derivation is $\operatorname{tr}[\rho\bigotimes_i(I+s_iM_{\theta_i})/2]$ with $\rho$ the output. Expansion gives the moments above and their inverse sign transform from [49E](twodials-proof.md). All signs are included.

There is a single countable probability distribution $p_\lambda$ chosen independently of the settings and three continuous local probability functions per instruction such that

$$P(s_1,s_2,s_3|\theta_1,\theta_2,\theta_3)=
\sum_\lambda p_\lambda\prod_{i=1}^3 P_i(s_i|\theta_i,\lambda).$$

Its Shannon entropy is below 16.27 bits. **No finite support suffices**, even allowing discontinuous local functions. That last statement is exactly [49F's mixed derivative obstruction](localdial-proof.md) on a two-angle slice of the same distribution. For fixed nonzero independent efficiencies the same statements hold with a local erasure of signs. The impossible finite factorization would otherwise also factor the scaled triple detection event. Locality of the extended record does not assume a coincidence filter.

## Step 1. Finite law, with room for corrections

Use [49P's angles](tangentbox-proof.md) and the [49Q modified table](extrasigns-proof.md). Number labels 0 through 17. The first four of each consecutive six belong to roles 0, 1 and 2 centered at $-60^\circ,0^\circ,60^\circ$, respectively. On three distinct inner groups set the all-minus probability to zero, keeping singles and pairs fixed. Keep every other moment unchanged.

For each bijection of readers to roles reserve probability $W=1/500$ per proper subset of the three readers. Members give minus on their own assigned group, nonmembers plus. Outside it they give plus, with **one modification**. With probability $33/100$ the reader assigned to role zero gives minus on label 17. Reflect the whole reserve with probability $1/2$, independently of this mark. Use [49R's signed reflection](realends-proof.md). On reflection the role permutation is reversed, the last two labels change sign and swap, and the marked reader now has role two and gives plus at 16. As we sum over all bijections this can equivalently be implemented for already reflected roles. These outside responses are fixed across all seven subsets.

The following is a computer-assisted certificate for the modified table, including the reserve.

1. Include [7,660 rows](allangles-cards.csv) with integer charges divided by $10^{14}$ and uniform random permutations of their three sign strings. Total charge is 91,598,705,001,216.
2. Include the above reserve of total mass .084 and the reflected allowed sparse plans of 49R with weight $10^{-9}$ apiece.
3. Compute every remaining minus moment $R_I$ by subtraction, including the empty moment. For the unreflected plan giving minus only at one specified label of each named site use the exact probability $\sum_{J\supseteq I}(-1)^{|J|-|I|}R_J$ as in [49Q](extrasigns-proof.md). These weights complete all the moments, including normalization.

For reproducibility the [integer and interval verifier](extrasigns.py) uses each charge as an integer and computes the target from trigonometric intervals for the label coordinates. To count reserve contributions for fixed roles and variant, a required minus on a fixed plus gives zero. Delete requirements on fixed minuses. If $l$ requirements remain on matching roles, the number of proper subsets satisfying them is $2^{3-l}-1$. Average the four variants with probabilities $67,33,67,33$ over 200. For the 384 forbidden triples, there are zero integer contributions and the reserve has at most two matched minuses. Reflected sparse plans cannot cover such a triple either. The [remaining 6,475 probabilities](allangles-budget.csv) pass strict interval bounds $10^{-12}<w_I<10^{-6}$, with extrema around $7.81\cdot10^{-10}$ and $2.16\cdot10^{-9}$. This certificate depends on the specified deterministic computation, independent of whether the optimization reached a true optimum.

## Step 2. Turn the finite law into the continuous one

Use the [49S product decomposition](cutprice-proof.md) for three different physical arcs. Its total weight $W_*<.002$ fits. Replace $W_*$ in each of the seven rows by the local responses of [49M](darkcube-proof.md), keeping unused mass $W-W_*$ per row. Pass the product factors to roles $2,0,1$ in that order. Do this for each role permutation and outside variant in its stated proportion. A change affects the statistics only when all three assigned groups match. On that box it adds exactly $K$ to the triple-minus moment, while the sum over the seven rows leaves all lower moments intact. This statement holds for **each** outside variant because its outside responses are fixed. There is no global check of a match in the reader algorithm.

On every gap use the local random interpolation of [49R](realends-proof.md), including restored physical endpoints. The local conditional sign mean is the weighted mean of its requested signs. Missing weight gives an independent fair sign. Extend by a sign reversal after a half-turn. The proof there gives every required probability on the entire domain.

For each fixed instruction, the ordinary inner interpolation is continuous and becomes the unit weight on its endpoint there. The product responses are continuous on their closed arcs. Each gap interpolation uses a shared vertex with weight one at a join of two sectors, or the same restored response at a physical endpoint. Sign reversal at the wrap is built into the same interpolation. This proves continuity instruction by instruction. There is no uniform derivative bound. The [regularity restrictions](manyturns-proof.md) remain relevant.

## Step 3. Count the information

Before specifying a dyadic interval, allow $6\cdot7660+2\cdot6475=58910$ ordinary labels. Within the reserve allow six role assignments, four outside variants, seven rows and $24+3+1$ choices for a residual product, a square family or unused weight. In total at most 63,614 coarse labels, below $2^{16}$. Only a square needs refinement. It has four further bits of entropy [by 49S](cutprice-proof.md), and the probability of needing one is $42(224/3)\tan^2(\pi/60)/128<.0675$. Thus the total is below $16+4(.0675)=16.27$ bits. This is an upper bound on entropy, not a limit on the maximum message length, physical storage, response precision or expected calculation time.

## Domain

A source with another **fixed known** phase can be handled by a common rotation. An unknown preparation delivered as just one qubit poses a different question. No affine dependence of the probability law on that input has been obtained. The theorem also leaves out polar measurements off the equator, general instruments, timing and the physical origin of action quantization.
