# 29E · Exact continuation and a sharp finite alternative

[Reader's guide](reach.md) · [Prior work and predictions](reach-protocol.md) · [Earlier loop theorem](order-proof.md)

A small continuous interval can determine a whole curve in an analytic model. That statement has no accuracy guarantee at an arbitrarily distant point. For a finite experiment it helps to ask a smaller question. How much of the latest shifted wave lies outside the span of the earlier ones? Only that part can acquire a completely unexpected phase on the next step.

## 1. Exact continuation requires little information about the input, but infinite precision

Keep the two strongly continuous one-parameter unitary groups X and Y, pure reference $\psi$, identical operations in each arm and the sign and overlap convention of 29D. Suppose perfect order contrast on a box about zero. Add a premise on two independently observable quantities,

$$
f_X(t)=\langle\psi,X(t)\psi\rangle,\qquad
f_Y(t)=\langle\psi,Y(t)\psi\rangle.
$$

Suppose each is real analytic near zero, meaning its complex value equals a convergent real-variable power series there. Neither its coefficients nor its form need be prescribed. **Then the area law on the accessible span is global.**

By the local proof of 29D there is a single slope $\kappa$ on the box. For each fixed small y the two curves

$$
F(x)=Y(y)X(x)\psi,\qquad H(x)=e^{i\kappa xy}X(x)Y(y)\psi
$$

coincide on an open x interval containing zero. Both are unitary orbits of the same vector $Y(y)\psi$. Their groups are respectively $Y(y)X(x)Y(-y)$ and $e^{i\kappa xy}X(x)$. Thus both return amplitudes agree with $f_X$ near zero. By [Neeb, Theorem 5.2](reach-protocol.md) both orbits are real analytic everywhere. Equality extends to all x by the identity theorem, applied for example after taking inner products with arbitrary test vectors.

Now hold **any** x fixed and use y as variable. The common initial vector is $X(x)\psi$. The groups $Y(y)$ and $e^{i\kappa xy}X(x)Y(y)X(-x)$ have equal orbits on the small y interval, so both return amplitudes there equal $f_Y(y)$. The same theorem extends equality to every y. Apply 29D to pass to the generated space. No analyticity of a mixed product of unbounded generators was assumed.

* The extra premise concerns each axis individually. Even two commuting groups with Gaussian spectral measures can satisfy it. It does not assume a nonzero slope. A known finite exponential moment of the absolute generator in the reference suffices by termwise integration of its spectral exponential.
* Smoothness alone fails. Replace the 29D compact beam by a normalized smooth bump positive inside $(-1/2,1/2)$ and zero outside. Its translation overlap is smooth and compactly supported. Were it analytic near zero it would be analytic everywhere by the same theorem, impossible since it equals one at zero and vanishes on a half-line. Take $h(q)=\kappa q$ on $|q|\le A+1/2$ and add $b(|q|-A-1/2)$ with $b(s)=0$ for $s\le0$ and $\exp(-1/s)$ otherwise. The phase plate is smooth and the vertical return amplitude entire because the illuminated h is bounded. The local order test still passes, while a large horizontal shift gives a varying phase. Thus even one analytic axis and one infinitely differentiable axis do not suffice. Exchanging the axis names gives the other failure.
* A finite unitary system has analytic orbits. If its exact open-box scan implied a nonzero slope, the determinant of the global relation in dimension d would require $\exp(id\kappa xy)=1$ for every pair, impossible. A finite system can still match an entire **finite list** with nonzero slope. See section 4.

## 2. No uniform extrapolation from almost perfect data

Take the translation and plate of 29D, a positive real wave with standard normal intensity $\rho(q)$, and the following plate with $S>1$,

$$
h_S(q)=
\begin{cases}
\kappa q & |q|\le S,\\
-\kappa q & |q|>S .
\end{cases}
$$

The jump is permitted for a multiplication group strongly continuous in its **strength**. A symmetric normal variable remains normal when its sign is reversed only in symmetric tails. Consequently the exact return amplitudes for every S are the same as for the linear plate, $f_X(x)=e^{-x^2/8}$ and $f_Y(y)=e^{-\kappa^2y^2/2}$. Both are entire. At a fixed slope the compensated dark probability is

$$
p(x,y)=\int\rho(q)\sin^2\!\left(\frac y2 [h_S(q+x)-h_S(q)-\kappa x]\right)dq .
$$

Writing $\Phi$ for the standard normal cumulative distribution, at all $|x|\le1$ and **all y** this is at most $2\Phi(1-S)$, since the integrand vanishes for $|q|\le S-1$. The complex fringe differs from ideal by at most twice that bound. At $x=2S,\ y=\pi/(2\kappa x)$ for nonzero slope, all $|q|<S$ contribute $\cos^2(\pi q/(2x))$. Integrate that expression on the whole line and subtract the possible lost tails to obtain

$$
p(2S,\pi/(4\kappa S))\ge\frac{1+\exp[-\pi^2/(8S^2)]}{2}-2\Phi(-S).
$$

The bound tends to one while the local error tends to zero. The missed test **moves farther away** as S grows. This does not rule out stability at one fixed finite distance. The proof holds at fixed beam width, slope, small scan window and both exact single-axis functions. It varies the device and the remote test. Equality at zero error in section 1 is consistent.

## 3. From finitely many measurements to one further prediction

This is a separate experiment with **no analytic continuation**. Assume a fixed horizontal step $h>0$ and one vertical setting $y=1$. Let $X=X(h)$ and $Y=Y(1)$ in this section. These are lossless, repeatable transformations. The only composition premise needed is that j horizontal steps apply $X^j$. Fix a phase increment $\theta$ independently, for instance $\kappa h$. Measure

$$
p_j=\frac14\|YX^j\psi-e^{ij\theta}X^jY\psi\|^2,\qquad
g_j=\langle\psi,X^j\psi\rangle,\qquad 0\le j\le n .
$$

The zero point is automatic. The complex $g_j$ require a phase reference. Define $v_j=X^j\psi$ and $G_{ij}=g_{j-i}$ with $g_{-j}=\bar g_j$. Write

$$
r_n^2=\min_{c\in\mathbb C^n}
\left\|v_n-\sum_{j=0}^{n-1}c_jv_j\right\|^2
=\min_c a^\dagger G a,\qquad a=(-c_0,\ldots,-c_{n-1},1)^{\mathsf T}.
$$

**Sharp finite theorem.** Given just the stated overlaps and $p_0=\ldots=p_n=0$, the set of possible probabilities at the next step is the **whole interval** $[0,r_n^2]$. This holds for every feasible Gram matrix, with no dimension or generator bounds beyond the group premise.

**Proof of the upper bound with errors.** Put $\chi=Y\psi,\ U=YXY^\dagger,\ V=e^{i\theta}X$. Then $p_j=\|U^j\chi-V^j\chi\|^2/4$. Write $d_j=\sqrt{p_j}$. We have $\|(U-V)U^j\chi\|\le2(d_{j+1}+d_j)$ by adding and subtracting $V^{j+1}\chi$. To estimate $d_{n+1}$ first replace $V^n\chi$ by $U^n\chi$ inside V at cost $d_n$ after dividing by two. In the remaining difference apply $U-V$ to the linear combination and residual separately. Its norm is at most 2. The Gram matrix of $U^j\chi=Yv_j$ is exactly G. Thus for **any** coefficients,

$$
\sqrt{p_{n+1}}\le \sqrt{a^\dagger G a}+d_n+
\sum_{j=0}^{n-1}|c_j|(d_j+d_{j+1}).
$$

At perfect calibration, minimize. This is the ordinary finite prediction residual from [stationary process theory](reach-protocol.md). The experimental content comes from interpreting it as a worst possible order discrepancy.

**Errors in the Gram measurements.** If each off-diagonal element is known within $\eta$ in modulus, replace the squared residual at fixed a by its nominal value plus $\eta(\|a\|_1^2-\|a\|_2^2)$ by the triangle inequality. For real coefficients only errors in real parts matter. Clamp the final upper probability at one. No inverse of an uncertain Gram matrix is required. The [ridge comparisons](reach-bias.csv) trade precision at exact data against sensitivity to calibration. No claim that this noisy bound is optimal.

## 4. Two devices attaining the extremes

Realize $G$ by vectors $v_0,\ldots,v_n$ spanning a space K. The map $v_j\mapsto v_{j+1}$ for $j<n$ is an isometry between the two spans because the matrix is constant on diagonals. Hence it respects all linear dependencies. Extend to a unitary S on K. Let P project onto the first span and set $T=S[P+e^{i\alpha}(I-P)]$. They agree on every input to the shifts through step n. On the remaining piece of $v_n$ they differ by a freely chosen phase.

Use two copies of K. One horizontal step and one vertical step are the matrices

$$
X=\begin{pmatrix}S&0\\0&e^{-i\theta}T\end{pmatrix},
\qquad Y=\begin{pmatrix}0&I\\I&0\end{pmatrix},\qquad
\psi=(v_0,0).
$$

For every j the two compensated vectors are $(0,S^jv_0)$ and $(0,T^jv_0)$. Hence through n both reproduce the required data. At $n+1$ their squared distance divided by four is $r_n^2\sin^2(\alpha/2)$. This fills the interval. Every finite unitary has a self-adjoint logarithmic generator by choosing real eigenphases, so these devices belong to two continuous one-parameter groups with step sizes h and 1. No claim is made about matching unmeasured intermediate settings. If the latest vector is dependent, the residual is zero. A spectator of zero input weight changes nothing. A commuting spectator at weight w in an otherwise perfect device adds $w\sin^2(j\theta/2)$ to the zero dark probability and can fail the training test.

**Gaussian example.** Given only $g_j=e^{-j^2h^2/2}$ through n, set $q=e^{-h^2}$. The Gram determinant for indices zero through n is

$$
\det[q^{(i-j)^2/2}]_{0\le i,j\le n}
=\prod_{k=1}^n(1-q^k)^{n+1-k}.
$$

Factor $q^{i^2/2}$ from each row and $q^{j^2/2}$ from each column. The remaining Vandermonde matrix has nodes $q^{-i}$. In its determinant each pair $i<j$ contributes $q^{-j}(1-q^{j-i})$, cancelling all the prefactors. The successive determinant ratio gives $r_n^2=\prod_{k=1}^n(1-e^{-kh^2})$. This also follows from the classical wrapped-Gaussian prediction formula. For fixed spacing the product has a positive infinite limit since $\sum q^k$ converges. The statement concerns a sequence of different finite experiments, each asking about its next point. No single device can pass every grid point and then fail at another point of that same grid.

All these arguments concern amplitudes. Interpreting squared norms as single-trial probabilities still uses the usual probability rule. In classical optics the same fractions are power ratios.
