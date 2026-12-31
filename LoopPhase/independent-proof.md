# 29O · A sharp two-reader inequality with unequal neighboring errors

[Explanation](independent.md) · [Prior art](independent-protocol.md) · [Numerics](independent.py)

The spatially uniform solution of [29N](witness-proof.md) is optimal even against devices with variable resolution and two different observers. The key point is a stronger one-observer inequality. The proof uses a ring of adjustable links as a mathematical comparison. It does not postulate Gaussian light or a physical network inside the detector.

## 1. From two reports to one quadratic question

Use the fixed channel, named-slot inputs and four-phase score of [29N](witness-proof.md). The n slots are uniform, $n\ge2$. For observer A put $X_{ia}=\sqrt{\Pr(A=a\mid i)}$. Its rows $X_i$ are nonnegative unit vectors. Define

$$
P_A=\frac1n\sum_i X_{ii}^2,\qquad
u_i=X_i\cdot X_{i+1},\qquad
R_A=\sqrt{\frac1n\sum_i u_i^2}.
$$

Indices are periodic. Use Y, v and $R_B$ for observer B. Let $e$ denote the unconditional neighboring error and $C=1-2e$. Under conditional independence the classical affinity between joint report tables on neighboring named inputs is $u_iv_i$. The overlap bound, valid also with loss, implies

$$
C\le \langle u_i v_i\rangle\le R_A R_B .
$$

Unequal overlaps can invalidate $C\le\langle u\rangle\langle v\rangle$. Nor can one directly invoke joint concavity of squared classical fidelity. Equal mixing of the pairs $(\delta_0,\delta_0)$ and $(\delta_1,\delta_2)$ gives squared affinity $1/4$, below the average $1/2$.

The single-reader bound of [29M](arrival-proof.md) uses the mean u. We will prove it remains true with the larger root mean square:

$$
P_A\le f_n(R_A),\qquad
f_n(r)=B_n((1-r)/2)
=\inf_{x>0}\left(x+\frac{1-r}{2}\right)
\frac1n\sum_{m=0}^{n-1}\frac1{x+\sin^2(\pi m/n)}.
$$

The sum of the original one-observer mean errors alone does not give the squared version.

## 2. An adjustable positive matrix

For any nonnegative weights $w_i$ on the directed cyclic edges, choose $K\ge1$ and $0\le b_i<1$ satisfying

$$
w_i=K\frac{b_i}{1-b_i^2},\qquad
K=\frac{1+\rho}{1-\rho},\qquad \rho=\prod_i b_i .
$$

For fixed K, $b_i=2w_i/(K+\sqrt{K^2+4w_i^2})$. The right side defining K decreases weakly with K, is finite at one and approaches one. Hence there is one solution. A cut edge gives $K=1$.

Define the real symmetric matrix H by the quadratic form

$$
z^THz=K\sum_i\frac{(z_{i+1}-b_i z_i)^2}{1-b_i^2}
=\sum_i H_{ii}z_i^2-2\sum_i w_i z_i z_{i+1}.
$$

Count both directed edges for $n=2$. The form is positive definite since a vector making it zero would reproduce itself multiplied by $\rho<1$ after a turn. The average diagonal is

$$
\bar d=\frac1n\operatorname{Tr}H
=K\left\langle\frac{1+b_i^2}{1-b_i^2}\right\rangle
=\left\langle\sqrt{K^2+4w_i^2}\right\rangle.
$$

**Why the inverse has diagonal one.** Solve $z_{i+1}=b_i z_i+\sqrt{1-b_i^2}\,\xi_i$ around the ring, where the $\xi_i$ are independent centered variables of unit variance. This is a simultaneous linear equation with a periodic closure. Its covariance is $K H^{-1}$ by the quadratic form. Iterating once, $(1-\rho)z_i$ is a sum of n independent terms with squared coefficients adding to $1-\rho^2$ by telescoping. Thus $\operatorname{Var}z_i=K$ and $(H^{-1})_{ii}=1$. This is the single-loop variance factor of [Mori, Eq. (42)](independent-protocol.md) obtained directly. It works for a cut edge as well.

For every column z and every position i, Cauchy–Schwarz in the H inner product gives

$$
z_i^2\le (H^{-1})_{ii}\ z^THz=z^THz.
$$

Apply this at i to column i of X. Sum over columns, using unit row norms:

$$
P_A\le\frac1n\operatorname{Tr}(X^THX)
=\bar d-2\langle w_i u_i\rangle .
$$

## 3. Why uniform weights bound the trace

Set $t^2=\langle w_i^2\rangle$. At fixed K the function of $y=w^2>0$ given by $\log b=-\operatorname{arsinh}(K/(2\sqrt y))$ has positive decreasing derivative $K/(2y\sqrt{K^2+4y})$. Jensen's inequality gives $\prod_i b_i\le b(t,K)^n$. Zero weights satisfy this by continuity of the product. Consequently the fixed point K is no larger than the fixed point $K_0$ for weights all t. The comparison follows by evaluating the decreasing right side of the uniform equation at the nonuniform fixed point. A second use of concavity gives

$$
\bar d\le\sqrt{K^2+4t^2}\le d_0=\sqrt{K_0^2+4t^2}.
$$

Choose $w_i=t u_i/R_A$ when $R_A>0$. Then $\langle w_i u_i\rangle=t R_A$ and

$$
P_A\le d_0-2tR_A .
$$

At $R_A=0$ the trivial bound $P_A\le1=f_n(0)$ suffices. For the uniform comparison matrix, define $L=(2I-S-S^\dagger)/4$ with S the one-step shift. Its matrix is $H_0=4t(xI+L)$ with $x=(d_0-2t)/(4t)>0$. The unit inverse diagonal condition is

$$
4t=\frac1n\sum_m\frac1{x+\sin^2(\pi m/n)}.
$$

The sum decreases continuously from infinity to zero, covering every $t>0$. Substituting and minimizing therefore proves exactly the claimed bound $P_A\le f_n(R_A)$. At an interior optimum equality requires uniform $u_i$ by strict concavity of the trace estimate. The translated marker of 29M with input budget $(1-R_A)/2$ has constant link overlap $R_A$ and attains equality. Its amplitude rows have nonnegative real entries in the optimal readout basis.

## 4. Exact two-reader region

Take $0\le e\le1/2$. For a required contrast of at least C, the attainable upper boundary is given by

$$
(P_A,P_B)=\big(f_n(r),f_n(C/r)\big),\qquad C\le r\le1,\quad C>0 .
$$

Indeed $R_A R_B\ge C$, and f is decreasing. Conversely the translated markers with overlaps r and $C/r$, independently registered, give those two successes and joint contrast C. The region below the curve down to chance follows by independent random degradation of each answer after registration. At $C=0$ both may be perfect. These claims concern upper bounds, without imposing any optimality on actual experimenters.

The function f is concave as an infimum of affine functions. Thus

$$
\frac{P_A+P_B}{2}\le f_n((R_A+R_B)/2)
\le f_n(\sqrt{R_A R_B})\le f_n(\sqrt C).
$$

Equality is attainable at $r=\sqrt C$. This also maximizes the lower individual success. At $C=1$ the answer is chance. For $n=2$ it is $1/2+\sqrt{e/2}$. Unlike an average-overlap replacement this proof covers arbitrary input variations. The RMS lemma and the product bound are both needed.

A hidden shared random choice of the two detector responses changes the assumption. Independence must hold given the named slot, without conditioning further on a latent variable. For example a common random shift of both displays produces the same report distribution as two copies of the blurred mark, but starting from a perfectly distinguishing registration destroys all contrast. The coherent realization in 29N preserves contrast .98. This illustrates how the same classical table can allow different amounts of interference.

## 5. An exact, conservative design

Let P denote the mean success and score $(P+4(1-e))/5$ as a randomized binary trial. For $n=8$, the inequality $P-4e\le .179$ follows from a finite rational certificate. For $r=\sqrt{1-2e}$ and any fixed rational $x>0$ an upper bound is

$$
\left(x+\frac{1-r}{2}\right)\frac18\left[
\frac1x+\frac1{x+1}+\frac2{x+1/2}
+\frac{2(2x+1)}{x^2+x+1/8}\right]-2(1-r^2).
$$

The two irrational Fourier values have been paired before arithmetic. The expression is convex in r, hence bounded above on each closed subinterval by its endpoint maximum. The [certificate](independent-cover.csv) covers $[0,1]$ by nine intervals, with the rational x and both-endpoint maximum for each. Every upper value is strictly below .179. The [checking function](independent.py) uses exact fractions and searches trial x values until it finds a valid one on each interval. For $e>1/2$ the trivial bound suffices. This avoids assuming global concavity of a function of the error budget. The score weights were a design choice explored by calculation before simulating the one selected comparison. No measurements were used to select the rule.

The score ceiling is .8358. At the shared marker with e = .01 the score probability is .84338615. The [binomial calculation](independent-cost.csv) uses .8363 versus .84288615 after systematic allowances. With 49,119 independent launches the upper-tail probability at 41,269 is .00999675 or less under the null and .95046 or more under the alternative. The [simulated frequencies](independent-trials.csv) at those worst-case probabilities are .01085 and .95090 in 20,000 batches, with Monte Carlo standard errors .00073 and .00153. The decision uses the tails. Bias and statistical uncertainty enter separately. No discovery test was run across different weights or clock sizes.

## 6. Numerical and assumption checks

[Matrix data](independent-matrix.csv) use eight sizes, five weights, and five profiles including complete cuts. The full inverse agrees with the sum of forward and reverse products along the two arcs divided by $1+\rho$ within $10^{-12}$. [320 random trials](independent-random.csv) check the quadratic form, the RMS inequality and the product result on nonnegative amplitude matrices. The [684 optimization runs](independent-search.csv) include the exploratory identical-marker search from 29N and added unequal pairs. They optimize accuracy plus a multiple of contrast, using normalized rows without a cyclic constraint. No run exceeds the bound at its actual contrast. These checks do not replace the proof. [Prior and offset controls](independent-controls.csv) include a clock whose first slot has probability one half. Two observers can independently answer zero every time with no disruption, obtaining .5 instead of the uniform-prior ceiling .125. Uniform preparation is substantive. Seeds 2912151–2912153 and 305, deterministic tolerance $10^{-8}$. [Replay](README.md).

The extension to three or more observers is open at this checkpoint. A bound on the second moment does not reproduce the effect of concentrating a product of many overlaps on the same edges.
