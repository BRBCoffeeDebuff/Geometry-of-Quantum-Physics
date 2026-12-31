# Optimal tetrahedral visibility from octahedral width

[Reader](fourcorners.md) · [Checks](fourcorners-check.md) · [Literature and protocol](fourcorners-protocol.md)

### Domain and test

Use tetrahedral unit directions $n_i$ given by the sign triples of positive product divided by $\sqrt3$. Put $d=\sqrt{8/3}$, their edge length. The qubit effects $E_i=(I+v n_i\cdot\sigma)/4$ give $p_i(x)=(1+v n_i\cdot x)/4$. At $v=1$ use a four-mode isometry with rows $\langle n_i|/\sqrt2$ and one excitation in the two input modes. Lower visibility mixes in uniform replacements. The [known projective-mixture threshold](fourcorners-protocol.md) is $\sqrt{2/3}$.

For each of the 12 ordered pairs, use $x_{ij}=(n_i-n_j)/d$ uniformly. Score $i$ by zero, $j$ by −2 and either remaining label by +1. Thus the ideal family gives $S=v/\sqrt6$. For general qubit effects $a_i I+b_i\cdot\sigma$ a direct sum over ordered edges gives $S=\sum_i n_i\cdot b_i/\sqrt6$. Indeed constant terms cancel over all pairs. The first label terms vanish by definition, and the two orders cancel for a label outside the pair. For a projective binary branch with deterministic postprocessing the last sum is at most $d/2$ since the slopes are $\pm z/2$ for a unit axis $z$. Mixing and stochastic processing preserve this bound. The equal mixture of edge tests attains it.

### The best possible sphere reader

Use a single [cosine record](spherepair-proof.md) on the sphere and any stochastic reader of its direction $u$. Let $t_i=n_i\cdot u$. The conditional score contribution for reporting label $i$, before a common factor $4/(12d)$ relative to uniform sphere probability, is

$$
F_i=\sum_{j<k,\ j,k\ne i}|t_j-t_k|-2\sum_{j\ne i}(t_j-t_i)_+ .
$$

Sort the four numbers as $A\ge B\ge C\ge D$. For the two highest labels the result is $2(B-D)$. For the third it is $2(B-D)-4(B-C)$ and for the last it is no larger. Hence no reader improves on a fair coin between the two highest. An invalid response scored −2 cannot help. This is a pointwise bound at just the twelve preparations.

For this reader $f_i(u)$ is one half on the region where $i$ is among the top two, zero elsewhere. Ties have zero area. Since $f_i(u)+f_i(-u)=1/2$, integrating against $4(x\cdot u)_+$ with uniform sphere probability yields

$$
p_i(x)=1/4+x\cdot b_i,\qquad b_i=2E[u f_i(u)].
$$

Tetrahedral symmetry forces $b_i=v_* n_i/4$. Therefore

$$
v_*=\sum_i n_i\cdot b_i=E(A+B)
=E\max_{i<j}(n_i+n_j)\cdot u
=\frac{2}{\sqrt3}E\max(|u_1|,|u_2|,|u_3|).
$$

The pair sums give the six coordinate axes of length $2/\sqrt3$. The convex hull of the signed unit axes is a regular octahedron of edge $\sqrt2$ with width $2\max_i|u_i|$. The [known unit-edge mean width](fourcorners-protocol.md) yields

$$
v_*=\frac{\sqrt6}{\pi}\arccos(1/3)=0.9597751201\ldots .
$$

For a direct check, fold the sphere onto the sector $u_1\ge u_2\ge u_3\ge0$. With polar axis 1, longitude $0\le\phi\le\pi/4$, the polar angle ends at $\arctan(1/\cos\phi)$. Integrating the largest coordinate gives $(6/\pi)\int_0^{\pi/4}(1+\cos^2\phi)^{-1}d\phi=(3\sqrt2/\pi)\arctan(1/\sqrt2)$. This is the same value after multiplication by $2/\sqrt3$.

This one reader attains the bound for all input directions, so the score of any cosine reader is at most $v_*/\sqrt6$. The bound is sharp even if only the twelve input distributions are required. Lower visibilities follow by dilution. Nearest-vertex reporting also wins the score at each point yet gives zero at input $-n_i$ for label $i$, in conflict with $(1-v_*)/4>0$. A sharp upper bound alone need not identify a successful table.
