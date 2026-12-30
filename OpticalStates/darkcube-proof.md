# Three independently adjustable readers near one zero

[Reader](darkcube.md) · [Screen](darkcube-protocol.md) · [Radius and basis](darkcube-design.md) · [Checks](darkcube-check.md)

## Claim and short construction

Take the [49C output](phaseprice-proof.md) with input phase zero and no dilution. Start at $\phi=(\pi/3,-\pi/3,0)$ and choose equatorial angles $\phi_i+2\arctan x_i$ independently, $|x_i|\le2R/3$, $R=10^{-4}$. On this entire cube there is a single countably supported distribution of shared instructions of finite Shannon entropy, independent of the angles. Each reader uses only the instruction and its own angle to specify a continuous Bernoulli probability and samples independently. The eight joint sign probabilities agree exactly with the quantum channel. A finite list is impossible by the slice $x_3=0$ in [49F](localdial-proof.md).

The key is to vary a triple probability without changing any lower marginals. If $f,g,h\in[0,1]$ are local probabilities, use the following seven equally weighted triples of minus probabilities.

| First | Second | Third |
|---:|---:|---:|
| $f$ | $g$ | $h$ |
| $1-f$ | 1 | 0 |
| $f$ | $1-g$ | 0 |
| 0 | $1-g$ | 1 |
| 0 | $g$ | $1-h$ |
| 1 | 0 | $1-h$ |
| $1-f$ | 0 | $h$ |

Each column sums to 3. Each pair product sums to 1, since for example $fg+(1-f)+f(1-g)=1$. Triple products sum to $fgh$. Thus **any** nonnegative decomposition $K=\sum_\ell w_\ell f_\ell g_\ell h_\ell$ of total coefficient mass $W$ can be placed at cost $7W$ into a probability law, provided that much mass is available. It uses $3W$ of each single rate and $W$ of each pair rate. Below we realize $W=.001$ and fill in the remaining probabilities.

## Dark event and positive products

Write $x,y,z$ for $x_1,x_2,x_3$. For the probability $K$ of three minuses set $P=128 K(1+x^2)(1+y^2)(1+z^2)$. Put $d_i=1+x_i^2$ and

$$
(c_i,s_i)=(1-x_i^2)(\cos\phi_i,\sin\phi_i)+2x_i(-\sin\phi_i,\cos\phi_i).
$$

From the three multilinear moments in [49G](switches-proof.md) with $v=1$,

$$
P=16d_1d_2d_3+\sum_{\rm cyc}[-10c_i d_j d_k+(8d_i-3c_i)(c_jc_k+s_js_k)] .
$$

This has separate degree at most two in each coordinate. Its constant and linear terms vanish. Its quadratic part is
$$q=10x^2+10y^2+4z^2+8xy+4xz+4yz.$$
The Hessian eigenvalues are $12,18\pm2\sqrt{33}$, so $q\ge3(x^2+y^2+z^2)$. The origin is an isolated zero. The other signs at the origin have probabilities $10/32$ for all plus, $15/64,15/64,1/32$ for exactly one minus in each indicated position, and $1/32,5/64,5/64$ for exactly two minuses in the order $12,23,31$.

### Partition into products

At scale $r=R2^{-j}$ use the windows $W_r$ of [49L](darkpatch-proof.md). To avoid confusion, $W=.001$ without a subscript is a probability. For $i=1,2,3$ multiply $W_{r/2}$ on coordinates before $i$, $W_r-W_{r/2}$ on coordinate $i$ and $W_r$ on later coordinates. Sum these three products. The result is the difference of the outer and inner cube windows. Summing over scales gives one except at the origin, where $P$ already vanishes. Coordinate $i$ in a nonzero product has magnitude greater than $r/3$.

### Reproduce the polynomial using local functions

At spacing $b=r/12$ put
$$
B(t)=
\begin{cases}
3/4-t^2& |t|\le1/2,\\
(3/2-|t|)^2/2&1/2<|t|<3/2,\\
0&\text{otherwise}.
\end{cases}
$$

The three identities below follow by substituting $t=k+u$, $|u|\le1/2$, and summing the central term and its two neighbors.

$$\sum_m B(t-m)=1,\qquad \sum_m m B(t-m)=t,\qquad
\sum_m(m^2-1/4)B(t-m)=t^2.$$

Apply them independently along the three axes. Each product of splines $B(x_i/b-m_i)$ is multiplied by a coefficient $P_m$ formed by expanding $P$ and replacing $x_i$ by $m_i b$ and $x_i^2$ by $(m_i^2-1/4)b^2$ **in each monomial**. Only $|m_i|\le13$ need be kept. For the window difference coordinate we need only $|m_i|\ge3$ since $|x_i/b|>4$ there. Thus the number of possible terms per level including the three choices of that coordinate is $N=3\cdot22\cdot27^2=48114$.

All retained coefficients obey $0.1r^2<P_m<60r^2$. Indeed the quadratic part gives at least $3(r/4)^2-24b^2/4>.145r^2$, at most $40(13r/12)^2$. For the remaining terms the sums of absolute coefficients by degree 3 through 6 are $48\sqrt3,160,64\sqrt3,40$, respectively, by expanding the expression above. Each substituted monomial of degree $d$ has magnitude at most $(13r/12)^d$. Thus their total is below $.011r^2$ for $r\le R$. This also proves the nondegeneracy needed on the chosen cube.

Assign every term at level $j$ coefficient weight
$$w_j=\frac{W}{N(j+1)(j+2)}.$$
At each site take its local window times its local spline divided by $1+x_i^2$, multiplied by the **setting-independent** number $(P_m/(128w_j))^{1/3}$. This number is below one since $60R^2(2N)/(128W)<1$ and $(j+1)(j+2)4^{-j}$ decreases. These are valid probabilities and the sum of weighted products is exactly $K$. The three factors need no knowledge of whether the others are active. Use seven rows per term as above.

## Filling the other outcomes

Use $C_i=\cos\phi_i,\ S_i=\sin\phi_i$, and write current cosine and sine as $C_i+d a_i,S_i+d b_i$ with $d=2R$. Here $|a_i|,|b_i|\le1$ since the angular change is at most $4R/3$. These letters are separate from the spline spacing and the earlier polynomial notation. The desired single minus rate is $Q_i=(1-5(C_i+d a_i)/8)/2$. The pair minus rates have center values $q_{ij}$ given above and deviations

$$
Q_{ij}-q_{ij}=
d[(-5/32+C_j/8)a_i+S_j b_i/8+
(-5/32+C_i/8)a_j+S_i b_j/8]+d^2(a_i a_j+b_i b_j)/8 .
$$

For each pair call these six terms $t F_i G_j$, with either local function allowed to be constant one. Put $D_{ij}=\sum |t|<.0003$. The third reader outside this pair always says plus in these rows.

* Use mass $4|t|$ per term. Draw a shared fair sign $\sigma$ and use minus probabilities $(1+\sigma F_i)/2,(1+\sigma\operatorname{sgn}(t)G_j)/2$. The pair gets $|t|+tF_iG_j$ and each participating site gets $2|t|$.
* Add a deterministic double minus of mass $q_{ij}-W-D_{ij}>0$. The new pair block has mass $q_{ij}-W+3D_{ij}$ and contributes $q_{ij}-W+D_{ij}$ to each participating single. Including the seven-row blocks, all pairs now agree.
* Write $B_i$ for the center probability of **only** site $i$ minus. On mass $B_i+.001$ have only that site use minus probability
$$\frac{B_i-5d a_i/16-W-\sum_{j\ne i} D_{ij}}{B_i+.001}.$$
This lies in $[0,1]$ by $B_i\ge1/32$. Since $Q_i(0)=B_i+\sum_{j\ne i}q_{ij}$, each single now agrees too.

Total used mass is $22/32+4W+3\sum_{i<j}D_{ij}+.003<1$. Give the remainder to all plus. Probabilities of a minus on every member of a subset determine the full law by inclusion-exclusion. The shared entropy is finite because the scale probabilities decay as $1/(j+1)^2$ and the number of labels per scale is bounded. Each fixed instruction is continuous. The construction makes no claim about a shared derivative bound or the best modulus in three dimensions.

## What generalizes

The same local argument works for three binary readers when the subset moments are separately affine in each local cosine and sine, exactly one sign pattern is zero at a reference triple, the other seven have positive probabilities and the zero has a positive definite Hessian. Relabel outcomes first. With a finer fixed spline spacing if needed, the positive quadratic lower bound dominates the lost squared-coordinate terms and all higher orders on sufficiently small cubes. More explicitly, for spacing $r/m$ with large $m$, active centers have magnitude at least $r(1/3-1.5/m)$ and the quadratic correction is $O(r^2/m^2)$. Choose $m$ first, then fix $W$ smaller than a tenth of the smallest positive center probability, then reduce $R$ until the coefficient budgets hold and the sums of the absolute nonconstant coefficients in the single and pair expansions are below $W/10$ per expansion. The same pair construction works term by term. Give each single block mass $B_i+W$ and replace its numerator's $-5d a_i/16$ by the actual single deviation. Used mass exceeds the sum of the six nonempty proper center probabilities by at most $7.9W$, covered by the all-plus slack. This argument requires the usual subset independence from unused settings. It is a sufficient local result around the specified zero. It supplies no global compatibility across separated patches.
