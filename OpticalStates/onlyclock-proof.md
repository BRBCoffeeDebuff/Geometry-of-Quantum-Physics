# Equality fixes the orbit law and the phase observable on its span

[Reader](onlyclock.md) · [Checks](onlyclock-check.md) · [Literature and protocol](onlyclock-protocol.md)

Fix $m\ge2$ and $0<B<\infty$ in [51P](clockarc-proof.md). Let $t>0$ be the penalty at this mean. Write $f(z)=\sum a_nz^n$ for the unique normalized ground wave of $H_t=N+tT_W$ with constant coefficient positive. We justify that choice below. At exact optimality the occupied probabilities are $|a_n|^2$. Moreover the saved record determines an angle $\phi$ with conditional law
$$
|f(e^{i(\theta-\phi)})|^2\,d\mu(\phi).
$$
The rest of the record conditional on $\phi$ is independent of the true angle $\theta$. This is equivalence on the prepared orbit. In the cyclic span of a purification the compressed readout of that angle is canonical after rephasing the occupied basis. It does not identify the detector on other inputs.

## 1. A complete record as a family of waves

Use the sign convention $\theta=-\omega u$ for physical time $u$. Purify the input, and write $\psi_\theta=\sum e^{in\theta}b_n$ with mutually orthogonal occupied components $b_n$. Let $\nu$ be the outcome marginal under uniform angle. There are vectors $v_n(y)$ with
$$
\int_A\langle v_j(y),v_k(y)\rangle\,d\nu(y)=\langle b_j,M(A)b_k\rangle,\qquad
\sum_n\|v_n(y)\|^2=1\quad\text{a.e.}
$$
Indeed the matrix of Radon–Nikodym derivatives is positive by checking finite rational combinations and has trace one by the marginal definition. Use its positive square root to realize the columns, measurably by polynomial approximation. Thus $F_y(z)=\sum v_n(y)z^n$ is a vector Hardy wave with posterior density $p_y=\|F_y\|^2$ on the boundary. This follows first in integrated form by truncating the orbit in mean square. The averaged order of these waves is the input mean.

**No invisible inner phase at equality.** For a normalized vector Hardy wave $F$, form the scalar outer $O$ of the same modulus as in [51N](edgeclock-proof.md). The log modulus is integrable by comparison with one nonzero scalar projection and the finite norm. Every scalar projection on a unit vector is bounded inside the disk by $|O|$, by the subharmonic log estimate for Hardy functions. For example apply Poisson majorization on radius $r$ and let $r\uparrow1$, using convergence of the positive log parts in $L^1$ and Fatou for the negative parts. Hence $F=VO$ with analytic vector $V$ of norm at most one inside. Multiplication by $V$ contracts Hardy norm. The squared coefficient mass through any order $k$ for $F$ is at most that for $O$, since only the first $k+1$ coefficients of $O$ can contribute. Mean order is the sum of complementary tail masses. Equality at finite mean requires equality even at $k=0$. Since $O(0)>0$, $\|V(0)\|=1$, which forces $V$ constant by the maximum principle. This proves strict minimality up to a fixed unit vector.

## 2. Why rotations are the only freedom in the brightness

In [51P](clockarc-proof.md) each normalized record wave satisfies a chain
$$
\text{mean order}+t\,\text{conditional error}
\ \ge\ \mathcal C[p_y]+t\,\text{conditional error}
\ \ge\ \mathcal C[p_y^*]+t\int_{I^c}p_y^*d\mu
\ \ge\ \lambda(t).
$$
Here $I=(-\alpha,\alpha)$, $\alpha=\pi/m$. At the optimum all inequalities are equalities almost everywhere, since their average is exact. The sorted outer wave must be the simple ground wave. This also applies to the ground wave used as a scalar candidate itself. Hence $f$ is outer with $a_0>0$, has symmetric decreasing modulus, and has real coefficients by conjugation symmetry and simplicity. Its modulus is nonconstant since the constant is not a ground vector.

For strictness split the kernel as $K(u)=\tfrac14(1+\cos u)+K_0(u)$. The remainder is nonnegative decreasing with circular distance, as follows by differentiating $2/(1-\cos u)$ as a function of $\cos u$. The rearrangement proof applies to each part separately. For the first, the only varying cross term is proportional to
$$
-\Re\big(\widehat p(1)\,\overline{\widehat{\log p}(1)}\big).
$$
All products are integrable since $p^*$ equals the continuous bounded ground intensity and $\log p$ is integrable. Among all rearrangements the magnitude of the first coefficient is largest for the symmetric decreasing one. Rotate the coefficient to the positive axis and integrate against cosine. Each upper level set has greatest integral only for the centered arc of the same size because cosine strictly decreases on $[0,\pi]$. Use the layer representation, or clipping for signed integrable functions. Both sorted coefficients are strictly positive for the nonconstant functions here. Equality for the product forces equality for $p$ itself. Thus $p$ is a translate of $p^*$ almost everywhere. Its center $\phi(y)$ is measurable from the first coefficient.

Outer uniqueness and step 1 now imply
$$
v_n(y)=a_n e^{-in\phi(y)}v(y),\qquad \|v(y)\|=1.
$$
Integrating squared norms proves the claim about level probabilities. Integrating cross products shows the marginal distribution of $\phi$ has vanishing Fourier coefficients at **every nonzero difference of occupied orders**. A proof that this includes every nonzero integer is still required.

## 3. Both edges leave enough frequencies

The eigenvector belongs to the domain of $N$, so its boundary function is in the first Sobolev space, continuous and absolutely continuous on arcs. It cannot vanish at $\alpha$ since monotone modulus would give a zero arc and violate Hardy uniqueness. Write $F=f(e^{i\alpha})\ne0$. Integrating the eigenvector equation $(n-\lambda)a_n=-t\widehat{Wf}(n)$ by parts across the two jumps gives
$$
n^2 a_n=-\frac{t}{\pi}\Im(F e^{-in\alpha})+o(1).
$$
The derivative on the open arcs is integrable, so its Fourier coefficients tend to zero. At most one residue class modulo $m$ has vanishing leading term. All sufficiently large orders in the other classes are occupied. For $m\ge3$ this includes more than half the classes. They intersect each of their translates and supply every difference.

For $m=2$ the only potential failure is that just one parity has a nonzero leading term. That parity is eventually full. If the other has infinitely many nonzero coefficients, pairing any sufficiently high one with a neighbor of the full parity supplies any prescribed odd difference. Even differences are automatic.

Suppose instead that the other parity is a polynomial $h$, so $f=g+h$ with $g$ of the full parity. Write $\sigma=\operatorname{sign}(\cos\theta)$, so $W=(1-\sigma)/2$. Multiplying by $\sigma$ switches parity. The high-order equations on the polynomial parity force $\sigma g$ to have no Fourier coefficients at sufficiently high positive orders. Then $(\sigma g)^2=g^2$ also has an upper cutoff, by convolution of square-summable coefficients. Since $g$ is analytic, $g^2$ is a polynomial.

But along the radius to $i$, the leading formula on the full parity gives $n^2 a_n i^n\to C\ne0$ there. Thus $\frac{d}{dr}g(ri)$ grows as $(C/2)\log(1/(1-r))$ as $r\uparrow1$. The little-oh remainder follows by bounding the tail by an arbitrary multiple of the harmonic sum. A square root of a polynomial at $i$ either has bounded derivative there or a power singularity from a simple zero. Neither permits that logarithm. This excludes the exceptional case.

## 4. What is identified

All nonzero Fourier coefficients of the center distribution vanish, so it is uniform. The vector identity in step 2 fixes the full conditional probability measure and the compression of the angle observable to the normalized nonzero $b_n$ after absorbing coefficient phases. Conditional on the center, extra record labels have just their marginal conditional law. Equalities obtained for almost every angle extend as measure equalities to all angles by continuity against each fixed event. Thus no finite or countable record attains the exact optimum, although arbitrarily precise finite approximations are possible.

At zero mean the argument fails because the posterior is constant. For a fixed general clock reaching the asymptotic optimum in [51Q](foldclock-proof.md), its occupied orders must already be integers. For a fixed readout one can choose the Bayes decoder for the finite list, so the periodic result applies. No assertion is made for apparatus sequences that vary with the observation window.
