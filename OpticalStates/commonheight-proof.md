# The fluctuation bound without equal aligned amounts

[Reader](commonheight.md) · [Checks](commonheight-check.md) · [Literature and protocol](commonheight-protocol.md)

## 1. Setting and conclusion

In $\mathbb C^n$, $n\ge4$, let $P$ project onto $S$ of dimension $1\le d<n$. A mode is a ray represented by a unit vector. Each orthonormal basis has a joint distribution of readings $X_v$. Assume

* Each reading is nonnegative and the sum is the same positive $L$ almost surely on each trial.
* Every ray in $S$ has a deterministic reading, allowed to vary with the ray. Every ray in $S^\perp$ has reading zero.
* For any orthogonal list the joint distribution on it is independent of completion. All bases are available. No coupling of incompatible settings is assumed.

Write $p_v=\|Pv\|^2$, $m_v=E X_v$, $\mu=L/d$. Write $M(a)$ for the full reading at unit $a\in S$. Then for some $T=PTP\ge0$ of trace $L$ and a single $C\ge0$,

$$
m_v=v^\dagger T v,\qquad
\operatorname{Var}X_v=Cp_v(1-p_v),\qquad
\operatorname{Cov}(X_v,X_w)=-C|w^\dagger Pv|^2\quad(w\perp v).
$$

At fixed $T$ the sharp range is $0\le\sqrt C\le M_{\min}$, the least eigenvalue of $T$ restricted to $S$. In particular

$$
\boxed{2\,\operatorname{sd}(X_v)\le\sqrt C\le M_{\min}\le\mu.}
$$

$T$ has units of the reading and $C$ has its squared units. All overlaps are dimensionless. The conclusion uses only pair consistency up to this point. Saturation at one output of the bound by $\mu$ fixes even the higher joint probabilities under the full assumptions.

## 2. Local upper bound

By [Gleason's theorem](commonheight-protocol.md), the mean, a positive frame function of weight $L$, is represented by $T$. Positivity and the empty-ray condition give $T=PTP$. Therefore $M(a)=a^\dagger Ta$ and its extrema exist. If $p_v>0$, set $a_v=Pv/\sqrt{p_v}$. Then $m_v=p_v M(a_v)$. Complete $v$ by an orthonormal basis of $S\cap a_v^\perp$ and further rays. The former rays consume exactly $L-M(a_v)$. Nonnegativity and consistency imply

$$
0\le X_v\le M(a_v),\qquad
\operatorname{Var}X_v\le M(a_v)^2 p_v(1-p_v).
$$

The second inequality follows by averaging $X_v(M(a_v)-X_v)\ge0$. Its right side can depend on the chosen direction. Something else is needed to compare different directions.

## 3. An operator bound rules out cross terms

Fix a mixed ray $0<p_v<1$. On $v^\perp$, $w\mapsto E[X_v X_w]$ is a nonnegative frame function of weight $L m_v-E X_v^2$. Since $n-1\ge3$, it has a positive representing operator. Subtract $m_v$ times the compression of $T$. The resulting Hermitian operator $H_v$ represents the covariance and has trace $-\operatorname{Var}X_v$.

Both positive terms annihilate $S^\perp\cap v^\perp$, by vanishing there in quadratic form. For $w\in S\cap v^\perp$ the covariance also vanishes, but the difference of two positive operators need not be positive. A zero quadratic value alone would leave off-diagonal terms undetermined.

For every unit $w\in v^\perp$ with $p_w>0$, positivity of $X_v$ and the local upper bound give

$$
w^\dagger H_v w \le m_v\left[M(a_w)-m_w\right]
\le m_v M_{\max}\,w^\dagger(I-P)w.
$$

This last inequality also holds on empty rays. Thus the compression to $v^\perp$ of $m_v M_{\max}(I-P)$ minus $H_v$ is positive. Its quadratic form vanishes on $S\cap v^\perp$, so the operator annihilates that space. The first term annihilates it separately, hence so does $H_v$.

The two annihilated subspaces have combined dimension $n-2$. Their one remaining orthogonal direction in $v^\perp$ is

$$
r_v=\frac{Pv-p_vv}{\sqrt{p_v(1-p_v)}} .
$$

Taking the trace gives $H_v=-(\operatorname{Var}X_v)r_vr_v^\dagger$. Accordingly the covariance has the claimed form with $C_v=\operatorname{Var}X_v/[p_v(1-p_v)]$. Summing it over companions gives minus the variance as required by conservation.

## 4. Why this coefficient is common

Connect two mixed rays if they are orthogonal with $w^\dagger Pv\ne0$. Covariance symmetry gives $C_v=C_w$ on each edge. If $\dim S^\perp\ge2$, any two rays with linearly independent empty projections have a common neighbor. Choose a vector in $S$ whose inner products with both full projections are nonzero, avoiding two hyperplanes. Add an empty component solving the two independent linear equations for orthogonality and normalize. That component must be nonzero. For dependent empty projections, insert an intermediate mixed ray with an independent empty component and apply the construction twice.

If $\dim S^\perp=1$, use $I-P$ in the graph construction. The mixed vertices and edges are identical since $w^\dagger(I-P)v=-w^\dagger Pv$ for orthogonal rays. This swaps the graph description only. No complementary calibration of readings is necessary. This proves connectivity. Mix any $a\in S$ with an empty ray. Section 2 then gives $C\le M(a)^2$.

For attainability choose any $\tau\in[0,M_{\min}]$. Let $B_v$ be the binary occupations of the standard rank-$d$ projection determinant law for $P$ as [constructed by squared minors](onecalibration-proof.md). Set

$$
X_v=v^\dagger(T-\tau P)v+\tau B_v.
$$

The first term is nonnegative, and the sum of readings is $L-d\tau+d\tau=L$. Aligned and empty readings are correct, consistency holds, and $C=\tau^2$ follows from the one- and two-ray minors. This realizes the moment range without classifying every possible intermediate distribution. The choice $\tau=0$ gives ordinary deterministic powers.

## 5. Equality and finite deviations

If $2\operatorname{sd}(X_v)=\mu$ at one output, all inequalities in §1 are equalities. Then $p_v=1/2$, $T=\mu P$ and $C=\mu^2$. For every output $u$ we have $E[X_u(\mu-X_u)]=0$ with nonnegative integrand. Thus readings lie in $\{0,\mu\}$. By [57U §3](onecalibration-proof.md), conditioning on earlier simultaneous full readings leaves a frame function on the remaining space. Its representing contraction has trace equal to the dimension still to fill and is one on the residual full directions. It is their projector. Multiplication of the conditional squared lengths gives the Gram determinant. With just one empty mode the position of the single zero already fixes the law. Consequently

$$
\Pr(X_u=\mu\ \text{for all }u\in B)=\det[u^\dagger P w]_{u,w\in B}
$$

for every orthonormal list $B$. The same conclusion holds if one mixed ray gives only $0,M(a_v)$ with $M(a_v)\ge\mu$, since that forces $\sqrt C=M(a_v)$. A dimmer calibration has the counterexample in §4 with spectrum $1,1.6$ and $\tau=1$.

For $b=2\operatorname{sd}(X_v)$, trace conservation gives

$$
 b\le M(a)\le L-(d-1)b,\qquad
 |p_v-1/2|\le\tfrac12\sqrt{1-(b/\mu)^2}.
$$

The upper amount is attainable by the spectrum $(b,\ldots,b,L-(d-1)b)$ on $S$ with $\tau=b$ and a balanced output. For $d=1$ the full amount is already $L$. If $b\ge(1-\delta)\mu$ the upper excess is at most $(d-1)\delta\mu$. For any $u$ with $M=M(a_u)>0$ and $0<\eta\le1/2$,

$$
\Pr(\eta M\le X_u\le(1-\eta)M)
\le \frac{p_u(1-p_u)(M^2-C)}{\eta(1-\eta)M^2}
\le \frac{p_u(1-p_u)}{\eta(1-\eta)}
\left(1-\frac{b^2}{[L-(d-1)b]^2}\right).
$$

Apply Markov's inequality to $X_u(M-X_u)$. This controls interior readings. Arbitrarily small shifts can remove exact atoms. This calculation still requires exact consistency, conservation and deterministic full readings. A finite noisy calibration of those premises needs a separate argument.
