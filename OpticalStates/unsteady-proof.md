# A uniform error bound with fluctuating full modes

[Reader](unsteady.md) · [Checks](unsteady-check.md) · [Literature and protocol](unsteady-protocol.md)

## 1. Claim

As in [57X](commonheight-proof.md) take all orthonormal bases of $\mathbb C^n$, $n\ge4$, a full subspace $S$ of rank $1\le d<n$, projector $P$, and nonnegative joint readings $X_u$ summing almost surely to $L>0$ in every setting. Readings on $S^\perp$ vanish. Keep the distributions on fixed orthogonal lists invariant under completion. Replace exact aligned steadiness by

$$
V_a=\operatorname{Var}X_a\le\sigma^2\quad\text{for every unit }a\in S.
$$

We can take $0\le\sigma\le L/2$ since $0\le X\le L$. Symbols $m_u,V_u$ denote mean and variance. Put $M_a=m_a$ for full rays. For full $a$, empty $e$, and $0<p<1$ form the orthogonal outputs

$$
v=\sqrt p\,a+\sqrt{1-p}\,e,\quad
r_v=\sqrt{1-p}\,a-\sqrt p\,e,\quad
D_v=-\frac{\operatorname{Cov}(X_v,X_{r_v})}{p(1-p)} .
$$

The split score $D_v$ is in squared reading units and may be negative. Then

$$
V_v=p V_a+p(1-p)D_v,\qquad -V_a\le D_v\le M_a^2.
$$

For **one** balanced split $p=1/2$, put $\ell=\sqrt{\max(0,D_v-32L\sigma)}$. For every unit $u\in S$,

$$
\boxed{\ell\le M_u\le L-(d-1)\ell.}
$$

The constant is sufficient. Optimality is open. With only one full mode the total already fixes its amount. At fixed dimension and total an order-one disparity cannot persist as $\sigma\to0$ with $D_v\to(L/d)^2$. This includes $2\sqrt{V_v}\to L/d$ since $D_v=4V_v-2V_a$ at balance. At positive noise neither equality alone forces equal means. See §5.

## 2. An exact separation

The [positive frame theorem](unsteady-protocol.md) gives $m_u=u^\dagger T u$ with $T=PTP\ge0$ and trace $L$. For fixed $v$ the covariance with other outputs is a Hermitian form $H_v$ on $v^\perp$. Indeed for any bounded nonnegative $f$, the frame sum of $E[f(X_v)X_w]$ there is $E[f(X_v)(L-X_v)]$. The dimension is at least three. Subtracting the product of the means for $f(x)=x$ gives $H_v$. All these operators kill empty directions orthogonal to $v$ since the positive forms do so separately.

In particular if $b\in S$ is orthogonal to $a$, then

$$
\operatorname{Cov}(X_v,X_b)=v^\dagger H_b v=p\operatorname{Cov}(X_a,X_b).
$$

In a common setting complete $v,r_v$ by full rays $b_j$ perpendicular to $a$ inside $S$, and the remaining empty rays. Put $Y=X_v+X_{r_v}=L-\sum_jX_{b_j}$. Its law equals that of $X_a$ by completion consistency. Summing the last covariance identity gives $\operatorname{Cov}(X_v,Y)=p V_a$. Thus $V_v=pV_a+p(1-p)D_v$. The variance of $X_v-pY$ is $p(1-p)(D_v+V_a)$. Nonnegativity of $E[X_vX_{r_v}]=p(1-p)(M_a^2-D_v)$ gives the upper bound. A conventional binomial model in count units gives $D_v=M_a-V_a$ when the incident number is thinned independently. We have not assumed that model.

## 3. Off-diagonal estimate

For an arbitrary mixed ray $z$ put $\epsilon=1-\|Pz\|^2$. The score bounds give

$$
V_z\le\sigma^2+L^2\epsilon,\qquad
|r_z^\dagger H_z r_z|\le L^2\epsilon .
$$

For full unit $c\perp z$, $|c^\dagger H_z c|\le\sigma^2$ by §2. The needed estimate is

$$
|c^\dagger H_z r_z|\le L\sqrt{\epsilon V_z}.
$$

To see this, bin $X_z$ and let $K$ on $z^\perp$ represent the conditional means of the other readings in each positive-probability bin. This follows by applying the frame theorem with its indicator and dividing by the bin probability. Each $K$ is positive of trace at most $L$. Thus

$$
E|c^\dagger K r_z|^2\le L\,E[r_z^\dagger K r_z]=L m_{r_z}\le L^2\epsilon.
$$

Multiply by the centered bin mean of $X_z$ and use Cauchy–Schwarz. Shrink the largest bin width to zero. The bin mean approximates $X_z$ uniformly and all other readings are bounded, so the scalar forms converge, hence their matrix elements converge by polarization. This yields the stated estimate. Conditioning here uses the same trial and fixed output throughout.

For any unit $x\perp z$, decompose it into a full component, $r_z$ and an empty component. The latter is killed. Twice the product of the first two lengths is at most one, hence

$$
|x^\dagger H_z x|\le\max(\sigma^2,L^2\epsilon)+L\sqrt{\epsilon(\sigma^2+L^2\epsilon)}.
$$

Now fix $v$ with $1/2\le p\le2/3$ and full unit $b\perp a$. Turn $b$ toward $r_v$ in opposite senses,

$$
z_\pm=(b\pm s\,r_v)/\sqrt{1+s^2},\qquad \epsilon=ps^2/(1+s^2).
$$

The difference of their covariances with $v$ equals $4s\operatorname{Re}(b^\dagger H_v r_v)/(1+s^2)$. The same two covariances can be evaluated with $z_\pm$ fixed and $x=v$ in the last estimate. At $s=\sigma/L>0$, either has magnitude at most $(1+\sqrt{10}/3)\sigma^2$. Choosing the phase of $b$ to expose the absolute value gives

$$
|b^\dagger H_v r_v|\le\tfrac58(1+\sqrt{10}/3)L\sigma<1.30 L\sigma.
$$

At $\sigma=0$ send $s$ to zero in the preceding bound to get zero. This estimate uses the extra factor $\sqrt\epsilon$ from positivity of the conditional means. Simply bounding the variance of the almost aligned output would lose that factor.

## 4. Two comparisons across the full space

Suppose mixed $v,w$ are orthogonal, with full fractions $p,q\in[1/2,2/3]$. Let $a,c$ be their normalized full directions and $t=|a^\dagger c|\ge1/\sqrt2$. The lengths of the components of $w$ along the full part of $v^\perp$ and along $r_v$ are $\sqrt{q(1-t^2)}$ and $\sqrt q\,t/\sqrt{1-p}$ respectively. The remaining empty component contributes zero. By §§2–3,

$$
\left|\frac{\operatorname{Cov}(X_v,X_w)}{pqt^2}+D_v\right|
\le \frac{1-t^2}{t^2}\sigma^2+
\frac{2\sqrt{1-t^2}}{pt\sqrt{1-p}}\,1.30L\sigma
\le \sigma^2+4\sqrt2\,1.30L\sigma.
$$

Use $p\sqrt{1-p}\ge1/(2\sqrt2)$ in the indicated interval. Interchange $v,w$. The same covariance occurs, so $|D_v-D_w|\le16L\sigma$, using $2\sigma^2\le L\sigma$.

For arbitrary full $u$, choose its phase so that $a^\dagger u\in[0,1]$. Let $c=(a+u)/\|a+u\|$, $t=a^\dagger c=u^\dagger c$ and $q=1/(1+t^2)$. Both balanced rays $(a+e)/\sqrt2$ and $(u+e)/\sqrt2$ are orthogonal to $w=\sqrt q\,c-\sqrt{1-q}\,e$. The previous estimate applies twice. The second balanced score is at most $M_u^2$. This proves $D_v\le M_u^2+32L\sigma$, even with just one empty mode. Complete $u$ to a basis of $S$ to obtain the upper bound. The proof never joins incompatible output records into a single trial.

## 5. Two exact implications that fail under noise

For $d=2$, $L=2$, choose a distinguished direction $a$ inside $S$. With probability $1-r$ draw the rank-two projection occupations for $S$. With probability $r$ send both units together to a single output sampled using the rank-one projection onto $a$. Both laws obey all completion and total rules. Mix each record linearly with its deterministic mean using fraction $f$ of the fluctuating record. For a full direction of squared overlap $y$ with $a$,

$$
M=1-r+2ry,\quad V=f^2[4ry(1-y)+r(1-r)(2y-1)^2],\quad \sigma=f\sqrt r.
$$

Splitting the distinguished direction with a blank before dilution never puts positive readings on both split outputs, so $D=f^2(1+r)^2$. At balance $4V_v=f^2(1+4r-r^2)$. Thus $f=1/\sqrt{1+4r-r^2}$ exactly fakes the raw target and $f=1/(1+r)$ exactly fakes the covariance target in a separate experiment. To fake the score obtained by subtracting just $p^2 V_a$ from $V_v$ and dividing by $p(1-p)$, take $f=1/\sqrt{1+3r}$. All have extreme means $1\pm r$. Even as $r$ tends to zero the equalities fail for each positive $r$, while the discrepancy also tends to zero. These examples leave a gap between a necessary correction of order $\sigma^2$ and the sufficient order $L\sigma$.

The model allows diluting a record by a known continuous power distribution. It is an admissible mathematical counterexample, with no claim that such a mechanism describes a particle source.
