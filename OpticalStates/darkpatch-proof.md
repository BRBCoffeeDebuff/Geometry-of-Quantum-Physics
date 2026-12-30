# A countable local law for all signs near the dark pair

[Reader](darkpatch.md) · [Screen](darkpatch-protocol.md) · [Checks](darkpatch-check.md)

## The claim

Use the phase-zero [49C channel](phaseprice-proof.md) at unit visibility. Let $u=\pi/3+a$, $v=-\pi/3+b$ be independent equatorial dials. Keep the third dial at zero. Put

$$x=\tan(a/2),\quad y=-\tan(b/2),\qquad R=1/40,\quad |x|,|y|\le 2R/3.$$

There exists a countable shared variable of finite Shannon entropy, drawn before the settings, giving **all eight probabilities** by independent local responses. Those responses can be continuous with a uniform square-root probability modulus $O(\sqrt\delta(1+|\log\delta|)^\gamma)$ for any prescribed $\gamma>1/4$. Here $\delta$ is a local change of dial angle. No finite shared alphabet works on any open neighborhood by [49F](localdial-proof.md). The endpoint $\gamma=1/4$ is impossible by [49K](manyturns-proof.md).

We specify both branches of the third sign, drawn in advance, so no selection of trials is involved. A local minus probability means a Bernoulli draw with that bias. Shared choices in the following formulas are all discrete and independent of the later dials.

## Third sign minus, probability $H=3/16$

By [the channel moments](twodials-proof.md) the conditional minus probabilities at the other two sites are $1/2-\cos u/6$ and $1/2-\cos v/6$. Their conditional double minus is $K/H$, where substitution in the [dark kernel](localdial-proof.md) gives

$$
\frac K H=\frac{P(x,y)}{24(1+x^2)(1+y^2)},\quad
P(x,y)=10(x^2+y^2)-8xy+4\sqrt3\,xy(x+y)+4x^2y^2.
$$

### Divide into scales

Let $W(s)=1$ for $|s|\le2/3$, zero for $|s|\ge1$ and $\cos^2((3|s|-2)\pi/2)$ between. At level $j\ge0$ put $r=R2^{-j}$, $W_r(x)=W(x/r)$ and $D_r=W_r-W_{r/2}$. Both are nonnegative. Use

$$
W_r(x)W_r(y)-W_{r/2}(x)W_{r/2}(y)=
D_r(x)W_r(y)+W_{r/2}(x)D_r(y).
$$

On the stated patch the sum over levels is one except at the origin, where $P=0$. This is a partition into **products of local functions**. The scale index is offered by the source, and either reader may independently give it zero weight. No joint knowledge of the two coordinates is used.

### Six terms per side at each scale

Where $D_r(x)$ is positive, either $x\in[r/3,r]$ or $-x\in[r/3,r]$. Use endpoints $l=\pm r/3,m=\pm r$ of the same sign for each case. Write $q=(x-l)/(m-l)$ and $B_i(q)=(1-q)^2,2q(1-q),q^2$ for $i=0,1,2$ respectively. Let $(s,t)$ take the corresponding values $(l,l),(l,m),(m,m)$. Define

$$
P_{st}(y)=10(st+y^2)-4(s+t)y+
4\sqrt3\,[sty+(s+t)y^2/2]+4st y^2.
$$

The quadratic Bernstein identity gives $\sum_i B_i(q)P_{st}(y)=P(x,y)$. The linear term uses $(s+t)/2$ and the square uses $st$. Each coefficient satisfies

$$0.5r^2<P_{st}(y)<30r^2\qquad (|y|\le r).$$

Indeed completing the square gives a lower bound $10st-.4(s+t)^2$ on its quadratic part, at least $(8.4/9)r^2$ for the three endpoint choices. The cubic term has magnitude at most $8\sqrt3 Rr^2$, and the quartic is nonnegative. The upper estimate follows from $28+8\sqrt3R+4R^2<30$.

Choose probabilities $p_j$ of total .05 as specified below. Put $A_j=r\sqrt{15/p_j}$. For each of the six sign and coefficient choices use one shared instruction of mass $p_j/12$, with the following two conditional minus probabilities

$$
A_j\,\frac{D_r(x)B_i(q)}{1+x^2}\mathbf1_{x\text{ on the chosen side}},
\qquad
A_j\,\frac{W_r(y)P_{st}(y)}{30r^2(1+y^2)} .
$$

Use zero wherever the windows are zero. For the other six exchange $x,y$ and replace the window on the coefficient side by $W_{r/2}$, keeping $D_r$ on the Bernstein side. The prefactor in each product is $(p_j/12)A_j^2/(30r^2)=1/24$. Summing gives exactly the required conditional double minus.

### Fill in the singles

Write $U(x),V(y)$ for the unconditional contributions within this branch to the two minus probabilities from those lists, including their masses. They lie in $[0,.05]$. At mass .475 let only the first reader have minus probability $(1/2-\cos u/6-U(x))/.475$, and at another .475 let only the second have minus probability $(1/2-\cos v/6-V(y))/.475$. These lie strictly between zero and one since $|a|,|b|\le1/30$ and the target marginals differ from $5/12$ by at most $1/180$. Thus both singles and the double event are correct. This determines every pair probability in the branch.

## Third sign plus, probability $13/16$

The conditional means are $M=9\cos u/13,\ N=9\cos v/13$. The covariance of the two signs obtained by subtracting $MN$ from their conditional product is

$$
F(u,v)=\tfrac{59}{338}\cos u\cos v+\tfrac{11}{26}\sin u\sin v .
$$

Use a shared index $i=0,1$ with probabilities $(p_0',p_1')=(.9,.1)$ and an independent fair shared sign $s$. Let $(c_0,c_1)=(.6,18)$ and $(b_0,b_1)=(\cos a,\sin a)$. Generate signs independently with means

$$
M+s c_i b_i,\qquad N+s\,F(\pi/3+i\pi/2,v)/(p_i' c_i).
$$

Averaging recovers the covariance by resolving the first angle along two perpendicular directions. For validity $|M|,|N|\le (9/13)(1/2+1/30)<.37$, and $|c_i b_i|\le.6$. For $i=0$, $|F(\pi/3,-\pi/3)|<.274$ and $|\partial_v F|\le11/26$ by its diagonal matrix. Thus the second perturbation has magnitude below $.289/.54$. For $i=1$ it is at most $(11/26)/1.8$. All conditional probabilities are valid. This completes the joint law.

## Regularity and information

The implementation uses $p_j=.05/((j+1)(j+2))$. Then $A_j\le\sqrt{.375}$ by geometric decay. For a general $\gamma>1/4$ use

$$
p_j=30r^2+\frac{.025 (j+1)^{-4\gamma}}{\sum_{k\ge0}(k+1)^{-4\gamma}} .
$$

The geometric terms sum to .025, so $A_j\le1/\sqrt2$. In either case $\sum p_j|\log p_j|$ is finite and splitting each into 12 labels adds finite entropy. Entropy of the shared label excludes local sampling and any cost of continuously calibrated functions.

For the general weights, $\sqrt{A_j}=O(\sqrt r(j+1)^\gamma)$. In the scaled variable $x/r$ or $y/r$ the square roots of the factors after removing $A_j$ are bounded and uniformly Lipschitz. Indeed square roots of the windows have bounded slopes, and $D_r$ turns on and off quadratically. The square root of the middle Bernstein term has an endpoint derivative of order inverse square root, canceled by the linearly vanishing root window at each endpoint. The coefficient side is bounded away from zero before applying its window and has bounded scaled derivatives by the polynomial formula. Denominators are smooth and at least one. Thus root changes are bounded by a constant times

$$
\sqrt r(j+1)^\gamma\min(1,\delta/r).
$$

Splitting at $r\approx\delta$ gives the asserted uniform modulus, since geometric growth or decay dominates the power of $j$. Complements are bounded away from zero on the scale instructions. The single-site repairs inherit the modulus by averaging and have both probabilities bounded away from zero. The plus branch is smooth with the same property. The implemented weights have $\gamma=1/2$. In particular uniform Hölder exponents strictly below $1/2$ are possible. The logarithmic cost at the endpoint is a property of one common law across scales, invisible in a separate fit for every angle.
