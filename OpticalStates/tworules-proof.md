# A finite family of elementary readers at the exact universal visibility

[Reader](tworules.md) · [Checks](tworules-check.md) · [Literature and protocol](tworules-protocol.md)

Use [57M](fourforces-proof.md) with $\alpha=\sqrt3/2$. We prove that the conclusion requires just the two kinds of nonconstant recipes described on the reader page. This also gives a shorter independent support argument after the four-direction lemma. A recipe is a whole analyzer. In a random mixture, choose the recipe independently of the input and of the stored point, with mixing weights allowed to depend on the requested analyzer.

### A small strengthening at the boundary

In the [four-direction lemma](fourforces-proof.md) one can replace the condition $x_i\cdot x_j>-1/2$ by $x_i\cdot x_j\ge-1/2$ for four spanning, positively balanced directions. The conclusion $x_i\cdot G_i>\alpha$ stays strict. Indeed all vertices of the projected triangle now have norm at least $R=1/\sqrt3$. Each side has a point of norm at most $R$ that is a **strict convex combination** of its two distinct endpoints. The perpendicular foot must remain interior, since a foot at or beyond an endpoint would put every strictly intermediate point at radius greater than $R$. The foot height is at most $R$. All half-sector angles $A$ are strictly below $\pi/2$, giving a strict sine comparison on each open piece even when the height is $R$. Four spanning directions with positive balance are necessarily distinct.

### Compare arbitrary linear scores

Write the target rates as $a_i+\alpha x\cdot b_i$ where $\sum a_i=1$, $\sum b_i=0$ and $\|b_i\|\le a_i$. Remove zero labels. Test tables of intercepts and slopes using arbitrary coefficients $c_i,z_i$ with score $\sum_i(c_i a_i+z_i\cdot\alpha b_i)$. For any $q$ this is at most

$$
\max_i (c_i+\alpha\|z_i-q\|).
$$

Minimize the right side, and call its value $M$. A minimizer exists by coercivity. Write $r_i=\|z_i-q\|$. Active indices are those attaining $M$. If an active radius is zero, simply return that label. Otherwise the active unit directions $x_i=(z_i-q)/r_i$ balance with nonnegative weights by the minimum condition. A minimal such subset has at most four directions by convexity in three dimensions.

A binary recipe for $i,j$ along $z_i-z_j$ scores $(c_i+c_j+\|z_i-z_j\|)/2$, with an arbitrary axis at zero difference. Thus it suffices if some active pair has $\|z_i-z_j\|\ge\alpha(r_i+r_j)$. For two or three balancing directions, a pair has dot product at most $-1/2$ by squaring the balanced sum. This pair suffices since

$$
\|r_i x_i-r_j x_j\|^2\ge r_i^2+r_j^2+r_i r_j\ge \alpha^2(r_i+r_j)^2.
$$

If all binary scores fall short we have four spanning directions with all pairwise dot products greater than $-1/2$. Use the four-label rule marked by these $x_i$. With $s_i$ the sign of membership in the top two, the conditional output is $(1+s_i)/4$. Under the cosine law its rate has intercept $1/4$ and slope $G_i/4$, with $G_i=2E[u s_i(u)]$ for uniform $u$. The directions $x_i$ mark this **recipe**, independent of the incoming pure state. By the lemma and $\sum G_i=0$ its score is

$$
\frac14\sum_i(c_i+r_i x_i\cdot G_i)>M.
$$

This proves membership of every target in the **closed** convex hull of elementary recipes. The next step is necessary because no minimum separation between the four marks was imposed.

### Remove the closure

Work in the affine space of normalized tables with the given labels. Fixed answers span the intercept directions. Binary choices on opposite axes span all slope differences, so the recipe hull has full relative dimension. Any relative interior point of its closure is in the actual convex hull. For example approximate the vertices of a small enclosing simplex in the closure by finite mixtures while keeping the point strictly inside.

If the target is on the relative boundary, take a supporting score nonconstant on this affine space. In the preceding argument equality with $M$ is necessary. Since all remaining weights are positive, **all** indices must be active. A zero radius together with a positive one would give a strictly better binary score, and all zero would give a constant functional. Therefore all radii are positive and $b_i=a_i x_i$ by equality in the length bound. Every pair has $x_i\cdot x_j\ge-1/2$ since a greater separation gives a strictly better binary score.

Decompose the given balance weights into extreme solutions with total one and zero vector sum on the given $x_i$. A minimal four-point component would span space and the strengthened lemma would beat the support score, impossible. A pair would be antipodal, also impossible. Every remaining component consists of three directions. Vanishing of the squared balanced sum with pairwise dot products at least $-1/2$ forces equal weights and all three dot products $-1/2$. These are trines. Each at visibility $\alpha$ is implemented by the [three binary branches](sixtrine-proof.md). Recombining them proves actual finite membership at the boundary too.

Finally the normalized tables have dimension $4m-4$. Carathéodory reduction leaves at most $4m-3$ branches. Lower visibility follows by dilution with fixed answers and the same reduction. No finite precision or finite memory bound for the stored real direction follows.

### Finding a recipe

At equality first check whether the target is a mixture of the described trines by listing triples of its saturated directions and solving a finite linear feasibility problem. Otherwise for a target at $\alpha$ without zero labels it is interior. Add binary axes and distinct four-mark configurations from countable dense lists, testing mixture feasibility at every finite stage. Direction moments vary continuously at distinct marks by dominated convergence. The simplex argument guarantees eventual success in exact arithmetic, with no uniform search length promised. The accompanying numerical examples use short candidate lists, finite tolerances and a residual check. A failed finite list alone does not prove impossibility.
