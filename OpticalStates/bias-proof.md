# 44L · The minimum information in a classical record of a direction

[Reader version](bias.md) · [Prior work and scope](bias-protocol.md) · [Numerical and logical checks](bias-check.md)

## Statement

Let $\sigma$ be uniform probability measure on $S^{d-1}$ for $d=2,3$. A source receives a uniformly random direction $X$. It makes an arbitrary classical record $M$ by a measurable probability kernel. Include in $M$ all side information used downstream, including shared randomness. A later, independently chosen direction $y$ and the record give a binary answer. Allow any jointly measurable response $r(m,y)\in[0,1]$ and standard Borel records. The only causal restriction here is that the record is made without knowing the later question, and the receiver has no other information about the preparation. Require
$$
 q(x,y)=E[r(M,y)\mid X=x]=(1+x\cdot y)/2
$$
for all directions. In fact equality for $\sigma\times\sigma$ almost every pair suffices.

**Proposition.** The exact infimum of $I(X;M)$, achieved by the cosine hemisphere model, is

| Directions | Nats | Bits |
|---|---:|---:|
| Circle | $\ln(2\pi)-1$ | 1.208801… |
| Two-sphere | $\ln 4-1/2$ | 1.278652… |

These are the [previously reported values](bias-protocol.md). We give a lower-bound argument that allows randomized responses and arbitrary record spaces. It is a mathematical claim for independent scrutiny. This quantity is neither the information recoverable from a single qubit measurement nor the number of bits a photon physically contains. We make no inference here of equality to a one-shot message length. Logs in the proof are natural.

## 1. The attainable value

Set $z_+=\max(z,0)$ and let $c$ be $\pi$ or 4 respectively. The record is a unit normal $v$ with conditional density $c(v\cdot x)_+$ relative to $\sigma$. Say yes on $v\cdot y>0$. Put $\beta=\int (v\cdot x)_+d\sigma(v)=1/c$. The integral of $|v\cdot x|$ over any hemisphere is $\beta$ by reflection, and $\int_{v\cdot y>0} v\,d\sigma(v)=\beta y$. Expanding the positive part therefore gives $q$. The marginal of $v$ is uniform by rotation invariance.

The posterior density given the north pole is $f_0(x)=c z_+$, $z=x_d$. Its entropy relative to $\sigma$ equals $I(X;M)$ by symmetry. On the circle the conditional angle density is $\cos(t)/2$ on $(-\pi/2,\pi/2)$ and $E\ln z=\ln 2-1$ by the substitution $u=\sin t$. On the sphere the conditional density of $z$ is $2z$ on $[0,1]$, giving $E\ln z=-1/2$. These give the table.

## 2. A finite inequality for any record

If mutual information is infinite the lower bound is automatic. Otherwise almost every posterior admits a density $f_m$ relative to $\sigma$ and
$$
 I(X;M)=E_M\int f_m\ln f_m\,d\sigma .
$$
This follows by disintegrating the density of the joint law relative to the product law.

Fix any bounded, odd, nondecreasing function $K$ on $[-1,1]$. Consider the observable score
$$
 S_K=\iint K(x\cdot y)q(x,y)\,d\sigma(x)d\sigma(y).
$$
Replacing $r(m,y)$ by $(r(m,y)+1-r(m,-y))/2$ leaves this score unchanged by oddness. The new rule has complementary probabilities at opposite directions. Realize it deterministically by adjoining to the record an independent uniform number. On a measurable half of the antipodal pairs compare the number with the corresponding probability and on the opposite half take the complementary decision. For example select representatives by the first nonzero coordinate. This changes neither the posterior nor the score. Every extended record now has a measurable yes set $E_m$ of measure $1/2$. The original response need not have had this property.

Let $H=\{x:x_d>0\}$ and write $f_m^*$ for the nonnegative rearrangement of $f_m$ with the same distribution of values but with all its superlevel sets concentric caps about the north pole. By [the spherical rearrangement inequality](bias-protocol.md), applied to $f_m$, $1_{E_m}$ and $K+\|K\|_\infty$ as a nonnegative nonincreasing function of angular distance,
$$
 \iint f_m(x)K(x\cdot y)1_{E_m}(y)\,d\sigma(x)d\sigma(y)
 \le \int f_m^*(x)V_K(x)\,d\sigma(x),\quad
 V_K(x)=\int_H K(x\cdot y)d\sigma(y).
$$
The constant added to the kernel cancels. Truncation and monotone convergence handle unbounded densities. The rearranged density can be chosen jointly measurable using the quantiles of $f_m$ under $\sigma$. No shape is assumed for the response or posterior.

Write $Z_K=\int\exp V_K\,d\sigma$. Rearrangement preserves $\int f\ln f$. Apply nonnegativity of relative entropy to the density $g_K=\exp V_K/Z_K$ to obtain
$$
 \boxed{ I(X;M)\ \ge\ S_K-\ln Z_K . } \tag{1}
$$
The gap is exactly the average of two nonnegative quantities, the rearrangement loss and $D(f_m^*\Vert g_K)$. The normalization here is over the **whole** sphere. If equal inputs are separately guaranteed to match perfectly and opposite inputs never match, the symmetrized response preserves that fact. Each posterior is then supported on its yes set almost surely and one may restrict the normalization to $H$. The main proof never needs this stronger premise.

For the target probabilities, evaluating the score with the model in §1 gives $S_K=\int f_0 V_K\,d\sigma$. It remains to approximate $\ln f_0$ up to an additive constant by hemisphere potentials. This is the step that selects the bound.

## 3. A sequence that attains the bound in the limit

Let $a$ denote the density at zero of the last coordinate of a uniform direction. It is $1/\pi$ on the circle and $1/2$ on the two-sphere. Let $W$ be uniform on the equatorial $S^{d-2}$, thus on two points for the circle. Define
$$
 b_j=4^{-j}{2j\choose j},\qquad
 B_j=E W_1^{2j+2}=
 \begin{cases}1&d=2,\\ b_{j+1}&d=3,\end{cases}
 \qquad K_N(u)=\sum_{j=0}^{N-1}\frac{b_j}{a B_j}u^{2j+1}.
$$
Each polynomial is bounded on the interval, odd and increasing. No rearrangement of a divergent kernel is needed.

Write $V_N(z)=V_{K_N}(x)$ for $x_d=z$. To differentiate, keep $x=e_d$ fixed and move the hemisphere normal $v$ by angle $\alpha$ from $e_d$, so $z=\cos\alpha$. At its boundary a uniform point has dot product $W_1$ with $v'(\alpha)$ and $-\sin\alpha\,W_1$ with $e_d$. The normal motion at that point has signed speed $W_1$. Thus
$$
 \frac{d}{d\alpha}V_N(\cos\alpha)
 =a E[W_1 K_N(-\sin\alpha\,W_1)]
 =-\sum_{j=0}^{N-1} b_j\sin^{2j+1}\alpha .
$$
To see the boundary factor directly, use coordinates $y=t v+\sqrt{1-t^2}\,w$ with $w$ uniform on the equator. After a turn $\delta$ the cutoff $t=0$ changes to $t=-\delta W_1+O(\delta^2)$ uniformly, and the density of $t$ at zero is $a$. Boundedness and continuity of each polynomial justify the derivative, including the two-point equator.

In the coordinate $z$ this gives
$$
 U_N(z)=V_N(z)-V_N(1)=-\int_z^1\sum_{j=0}^{N-1}b_j(1-t^2)^j\,dt.
$$
All summands are nonnegative inside the integral. The binomial series sums to $1/|t|$ away from zero. Consequently $U_N(z)$ decreases to $\ln z$ on $0<z\le1$ and to $-\infty$ on $-1\le z\le0$. By domination of $\exp U_N$ by one and monotone convergence of $-U_N$ against $f_0$,
$$
 \int e^{U_N}d\sigma\longrightarrow 1/c,\qquad
 \int f_0 U_N\,d\sigma\longrightarrow\int f_0\ln z\,d\sigma .
$$
Subtracting the same constant from the score and log normalization in (1) has no effect. Passing to the limit gives exactly $\int f_0\ln f_0\,d\sigma$. This proves the lower bound and attainment.

## 4. What assumptions the calculation tests

For any measured table, (1) remains a lower bound at each finite $N$. It uses neither the exact response at isolated points nor a convergence rate of measured data. A uniform probability error $\epsilon$ changes the score by at most $\epsilon E|K_N(X\cdot Y)|$ for independent uniform $X,Y$. This factor grows with $N$. Sending $N$ to infinity at fixed error would be unjustified.

The conclusion is about hypothetical pre-existing classical records and the given table. A record supplied with the later direction can simply report one result. A direct quantum state is outside the factorization into a classical conditional law and stochastic response. The proof does not force the probability table from geometry or derive any physical cost for erasing information.
