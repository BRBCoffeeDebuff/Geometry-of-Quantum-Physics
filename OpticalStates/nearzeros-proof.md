# Sharp leading loss of overlap, with no dimension or differentiability assumption

[Reader](nearzeros.md) · [Checks](nearzeros-check.md) · [Literature and protocol](nearzeros-protocol.md)

### Claim

Consider one real coherent amplitude $a$ in units of the square root of mean photon number. A classical probability law $P_a$ is fixed before a free choice of $b$. Any measurable randomized reader is allowed, with no further input information. Require for every $a,b$

$$
\Pr(\text{quiet}\mid a,b)=e^{-\eta(a-b)^2},\quad 0<\eta\le1.
$$

Write $D(P,Q)=1-\int\sqrt{dP\,dQ}$. This is half the squared distance of square roots. Fix $\eta$ and let $h\to0$. **Every** such common record obeys

$$
D(P_a,P_{a+h})\ \ge\ \frac{\eta}{2}h^2\log(1/|h|)-O_\eta(h^2).
$$

One translation covariant family attains the same leading term for all $a$ with an $O_\eta(h^2)$ remainder. No bounded quadratic cost, including the wave cost $1-e^{-h^2/2}$, is possible. The theorem does not require classical Fisher information to be defined. Each measurement separately is an ordinary coherent projection after loss, compatible with wave overlap.

### A finite comparison without assuming nested events

Let the two input laws be $P,Q$. Each available event or randomized test has coordinates $(x,y)=(P(\text{yes}),Q(\text{yes}))$. Take any concave polygon of such points from $(0,0)$ to $(1,1)$ with nonnegative edge increments $(u_j,v_j)$ in decreasing order of slope. Vertical edges are allowed. Then

$$
D(P,Q)\ge\tfrac12\sum_j(\sqrt{u_j}-\sqrt{v_j})^2.
$$

Indeed, for every $k>0$, the maximum of $y-kx$ over all record tests is $\int(dQ-k\,dP)_+$. The maximum over the chosen vertices is $\sum_j(v_j-ku_j)_+$ by slope order. Apply the same argument with axes exchanged and events complemented. Integrate both comparisons over $k\in[1,\infty)$ with weight $1/(4k^{3/2})$. For nonnegative $u,v$ the sum of the two weighted positive-part integrals equals $(\sqrt u-\sqrt v)^2/2$ by direct integration, including zero arguments. Nonnegativity permits the interchange of integrals. This proves the claim and avoids identifying different clicks as nested subsets of a single physical run.

### The two sides of the dark setting

Translate and exchange the inputs so they are $0,h$ with $h>0$. Rescale coordinates by $\sqrt\eta$ and set $t=\sqrt\eta h$, $q(s)=1-e^{-s^2}$. Use $0<t\le.25$, $c=.4$. For $0\le s\le c$, the left displacement $-s$ in scaled units gives click coordinates $(q(s),q(s+t))$. The right displacement $t+s$ gives quiet coordinates $(1-q(s+t),1-q(s))$. Include endpoints and connect the two sides at $c$ with slope one. This is a concave increasing curve. Indeed $q(c)+q(c+t)<1$, and on the left

$$
\frac{q'(s+t)}{q'(s)}=(1+t/s)e^{-2st-t^2}
$$

decreases and stays above one since $s+t<1/\sqrt2$. The right side has reciprocal slopes in reverse order. The endpoints add a vertical and a horizontal edge. Applying the finite comparison to finer partitions gives, with $f(s)=\sqrt{2s}\,e^{-s^2/2}$,

$$
D(P_0,P_h)\ge q(t)+\int_0^c[f(s+t)-f(s)]^2\,ds.
$$

The limit uses uniform continuity of the square roots of averaged derivatives on this compact interval. For the leading term, $f(s)=\sqrt{2s}+r(s)$ with $r'(s)=O(s^{3/2})$ near zero. Squared and cross contributions involving the remainder integrate to $O(t^2)$ by the mean value bound and $\sqrt{s+t}-\sqrt s=t/(\sqrt{s+t}+\sqrt s)$. The first interval $[0,t]$ costs $O(t^2)$. On $[t,c]$ the leading squared difference is $t^2/(2s)+O(t^3/s^2)$. Thus the integral is $(t^2/2)\log(1/t)+O(t^2)$. Changing back to fixed amplitude units gives the stated coefficient.

### Attainment with one family for all pairs

Let the endpoints be $a-R_-,a+R_+$ with independent lengths having survival $e^{-\eta s^2}$ for $s\ge0$. Membership gives the required probability even at the center. One endpoint has shifted affinity $B(t)=\int_0^\infty f(s)f(s+t)\,ds$. Independence gives record affinity $B(t)^2$. Expanding the square,

$$
2(1-B(t))=q(t)+\int_0^\infty[f(s+t)-f(s)]^2\,ds.
$$

The tail above $c$ is $O(t^2)$ by Cauchy–Schwarz and $\int_c^\infty |f'|^2<\infty$. Finally $1-B^2=2(1-B)-(1-B)^2$. This proves matching leading cost, without claiming exact finite-separation optimality. Using a single shared radius instead would reveal $a$ exactly from the midpoint, giving cost one for any nonzero separation despite identical rates.

For finitely many real components, take independent intervals and require membership in every coordinate. Quiet probability becomes $e^{-\eta\|a-b\|^2}$, and affinities multiply. Along a fixed unit direction the leading coefficient stays $\eta/2$ since squared components sum to one. The lower bound follows by restriction to that line. This extends the binary vacuum test to both quadratures. It does not simulate arbitrary measurements or photon states.

### Why any positive background changes the conclusion

For background probability $0<d<1$ in one dimension write $Z\sim N(a,v)$ with $0<2\eta v\le1-(1-d)^2$. Read quiet with probability

$$
\frac{1-d}{\sqrt{1-2\eta v}}\exp\!\left(-\frac{\eta(Z-b)^2}{1-2\eta v}\right).
$$

It is bounded by one and Gaussian integration gives $(1-d)e^{-\eta(a-b)^2}$. The record cost is $1-e^{-h^2/(8v)}$. Thus finite speed is possible. This is an upper bound on cost at positive background. The optimum as $d$ falls remains a separate question.
