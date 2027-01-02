# 72O · Two wave components in each laboratory

[Index](README.md) · [Prior work and test design](commonvector-protocol.md) · [Program](commonvector.py) · [Data](commonvector-data.csv) · [Brackets](commonvector-bracket.csv) · [Rare events](commonvector-spikes.csv) · [Trials](commonvector-trials.csv) · [Replay](README.md#replay)

**Two small laboratories can constrain the gain without ever reading it directly.** Each needs a calibrated response to two wave components whose order matters. If both can represent the same change of amplitude in the vacuum, then their algebras must share a bounded observable unless that change is just a constant times the vacuum itself.

This gives a shorter route to a **constant relative scale** in the [shared-gain field model](onecenter.md). We no longer need a normal product preparation or ever finer arrays of simultaneous readings for that route. The new cost is an exact calibration of the meter on wave amplitudes. Equal average pointer readings alone do not establish it.

There is also a route using only measured moments. It needs large packet arrays. One must compare *different* array sizes in the two laboratories. If we only compare equal sizes, rare events can imitate perfect agreement while the quantity being estimated keeps changing.

![Rare-event agreement fails when the index changes. The calibrated bracket simulation approaches a constant or a nonzero distance according to the gain law.](commonvector.png)

## The geometric fact behind both arguments

Let $\mathcal A,\mathcal B$ be commuting von Neumann algebras with a unit vector $\Omega$ separating for the join. This follows in [72N's local field setup](tworegions.md) from a remote cyclic polynomial domain and the corresponding weak locality. Define the real closed space
$$
 K_A=\overline{\{A\Omega:A=A^\dagger\in\mathcal A\}}
$$
and similarly for the others. Then
$$
 K_A\cap K_B=K_{\mathcal A\cap\mathcal B}.
$$
In particular, when the algebras share only scalar operators, their real spaces meet only along the real vacuum line. Either of a normal product of the vacuum marginals or a trivial center in one laboratory suffices for this scalar intersection. For the product case a shared projection would have vacuum probability p equal to $p^2$, and faithfulness excludes any intermediate projection.

**Proof.** Take bounded Hermitian $A_n,B_m$ with $A_n\Omega,B_m\Omega\to\xi$. Their norms need not be uniformly bounded. Clip a real number to $[-R,R]$ by $f_R$. Operators on opposite sides commute. Their joint spectral theorem and the Lipschitz bound give
$$
 \|(f_R(A_n)-f_R(B_m))\Omega\|\le\|(A_n-B_m)\Omega\|.
$$
Thus the clipped sequences have a common limit on $\Omega$ for each fixed R. Uniform boundedness by R and density of the joint commutant orbit of $\Omega$ give a common strong operator limit $C_R$ in both algebras, Hermitian. Fix n and send m to infinity in the inequality. For R above $\|A_n\|$ this gives $\|A_n\Omega-C_R\Omega\|\le\|A_n\Omega-\xi\|$. Hence $C_R\Omega\to\xi$. The reverse inclusion is immediate. There is no step requiring simultaneous measurements **within** either algebra.

## Route 1. A single field bracket in each laboratory

Work in [70W](onecenter.md). In each lab take two real local smears X and Y with
$$
 [X,Y]=i\gamma V,\qquad \gamma\ne0,\qquad \langle\Omega,V\Omega\rangle=1.
$$
The smears and the known real factor $\gamma$ may differ between regions. V is the same central polynomial. Units are fixed by the chosen smears so V is dimensionless. Assume the following in each lab.

* Two real pointer measures with effects in its local algebra. Every such bounded effect weakly commutes with field polynomials in a distant cyclic region, as in [71A](onemeter.md). X and Y themselves commute on the polynomial domain with those remote polynomials.
* For the first pointer the truncated first moment $X_R=\int_{|t|\le R}t\,dE_X(t)$ satisfies $X_R\Omega\to X\Omega$. Its second moment is finite on $\Omega$ and $Y\Omega$. Interchange X and Y for the other pointer.

These are separate readings, with no sharp joint measurement of X and Y. A centered independent additive error with finite variance on a conventional sharp measurement satisfies the mean condition. The equation on $\Omega$ fixes all transition matrix elements from the vacuum, including their phases. It is much stronger than a scalar mean. No fourth moment of a pointer is assumed for this route.

**Claim.** $V\Omega\in K_A\cap K_B$. If the bounded intersection is scalar, $V\Omega=\Omega$. Since the central polynomial commutes with every field word, V then acts as identity on the dense polynomial domain. All the polynomial correlations reduce to the single-scale Gaussian contractions. The absolute scale in the original two-point law has not been determined.

**Step 1. Recover the crossed input.** The finite second moment on $Y\Omega$ makes $X_R Y\Omega$ norm Cauchy, by the inequality $\|\int f\,dE\,u\|^2\le\int |f|^2d\langle u,E u\rangle$ from measurement dilation. For any remote polynomial D,
$$
 \langle D\Omega,X_R Y\Omega\rangle
 =\langle X_R\Omega,D^\dagger Y\Omega\rangle
 \longrightarrow\langle D\Omega,XY\Omega\rangle .
$$
The last equality uses polynomial locality and symmetry of X. Remote cyclicity identifies the norm limit as $XY\Omega$. Similarly $Y_R X\Omega\to YX\Omega$. We have not multiplied two converging sequences of unbounded norm.

**Step 2. Identify a real local vector.** For any bounded Hermitian C in the commutant $\mathcal A'$,
$$
 \langle C\Omega,XY\Omega\rangle=\langle C X\Omega,Y\Omega\rangle,\qquad
 \langle C\Omega,YX\Omega\rangle=\langle C Y\Omega,X\Omega\rangle.
$$
Indeed $X_R$ commutes with C and we may use step 1 on the left and the vacuum calibration on the right. These expressions are conjugate. Therefore $\langle C\Omega,V\Omega\rangle$ is real. The same holds for the second laboratory with its own commutant.

For completeness, suppose $\langle C\Omega,\xi\rangle$ is real for all Hermitian $C\in\mathcal A'$. On the dense set $\mathcal A'\Omega$ form $S(C\Omega)=C\xi$. Reality implies $\langle C\Omega,D\xi\rangle=\langle C\xi,D\Omega\rangle$ by applying the resulting Hermitian functional to $C^\dagger D$. This proves well-definedness and symmetry by density. Its closure S commutes with each commutant unitary including domain invariance. Hence
$$
 T_n=S(I+S^*S/n)^{-1}
$$
is bounded and belongs to $\mathcal A$ by spectral calculus and the bicommutant theorem. On $\Omega\in\operatorname{Dom}S$, $T_n\Omega\to S\Omega=\xi$ by graph convergence. Also $T_n^*\Omega=(I+S^*S/n)^{-1} S^*\Omega\to\xi$ since S is symmetric. The Hermitian parts prove $\xi\in K_A$. This argument uses no self-adjoint extension of S. Apply it to both regions and use the geometric fact above.

## Route 2. Only reported second and fourth moments

For each region take a real score, the mean of n squared readings with a known noise variance subtracted. Let the two scores be $R_n,S_m$. Assume their measures belong to their respective algebras and the records across regions use the commuting product measurement. Suppose for every sufficiently large n and m
$$
 \mathbb E R_n=\mathbb E S_m=1,\quad
 \operatorname{Var}R_n=s+o(1),\quad
 \operatorname{Var}S_m=s+o(1),\quad
 \operatorname{Cov}(R_n,S_m)=s+o(1),
$$
where the last limit is joint as $\min(n,m)\to\infty$. These equations involve at most fourth moments of the original readings. They do not require a common classical distribution across different settings of a single lab.

Write $a_n,b_m$ for the centered first moment vectors of the two **scores** on the vacuum, defined by truncation. They lie in the corresponding closed real spaces. Their squared lengths are bounded by the reported variances. Their inner product is the reported covariance by product measurement and truncation in the two marginal square norms. Thus $\|a_n-b_m\|^2\to0$ jointly. Both sequences are Cauchy by the triangle inequality through a member of the other sequence. Their common vector is orthogonal to $\Omega$ and has squared length s. The geometric fact forces $s=0$ for a scalar intersection.

In the conditional Gaussian comparison with normalized orthogonal packets and independent readout noise of variance b,
$$
 s=m_2-1,\quad
 \operatorname{Var} R_n=s+2(m_2+2b+b^2)/n,\quad
 \operatorname{Cov}(R_n,S_m)=s .
$$
Indeed each squared Gaussian of variance $v+b$ has conditional variance $2(v+b)^2$ and mean $v+b$. The same formulas follow from the corresponding fourth-order Wick moments alone. Identifying s with the field variance requires this calibration. Unmodeled common electronics can produce a residual for entirely classical reasons.

### A counterexample when only equal indices agree

Let $p_i=2^{-i}$ for integers $i\ge1$. On two classical integer registers take joint law
$$
 P_{ij}=(p_i-p_i^2)\mathbf1_{i=j}+3p_i^2p_j^2 .
$$
All entries are positive and the marginals are p, so the state is faithful on the diagonal joint algebra. Its independent product is normal. Multiplication by each register on the square-integrable space gives commuting algebras with scalar intersection, with the constant vector separating. At index n report $1+(\mathbf1_{i=n}-p_n)/\sqrt{p_n}$ and similarly on the other side. These are nonnegative, hence also representable as squares. Their variances tend to one. At equal indices the squared disagreement has mean $2(p_n-3p_n^3)\to0$. At indices n and $n+1$ it tends to two. The large values move to rarer events. There is no common limiting vector. Bounded variance alone does not repair this failed argument.

## Numerical checks and scope

* The bracket illustration uses $X=\sqrt v(a+a^\dagger)$, $Y=-i\sqrt v(a-a^\dagger)$ with $\gamma=2$. Integrate a centered Gaussian pointer with standard deviation .2 only over $[-R,R]$, setting the remaining contribution to zero. Apply these scores by matrix spectral calculus and compare their commutator on the vacuum to $V\Omega$. At dimension 32 and $R=20$ the vector error is below $10^{-12}$. For v equally likely .05 and 1.95 its distance from the vacuum line tends to .95. It vanishes at constant v. The full finite oscillator matrices **cannot** satisfy the canonical bracket, as the trace and the top number state show. The simulation checks a vector only. Identical quadratures give a zero bracket and no test.
* At 32 and 64 packets, the predicted centered cross moment for those shared gains is .9025. Independent gains give zero. Direct amplitude sampling at 20,000 batches produced .902506 and .002585 with seed 72015. The program checks one-packet moments by integration. For a conditional gain v the centered score has conditional second moment $(v-1)^2+2(v+.04)^2/n$. Multiplying these conditional moments and averaging over the relevant gain labels gives the second moment of the product in this **specific** sampling model. This power estimate uses more distributional information than the theorem.
* At the registered larger size reject the independent-label model for a cross moment above .40. With absolute bias at most .05, Chebyshev bounds false rejection by .000405 and a miss by .000045 under the simulated alternatives. Check cross-talk, missing packets, blank noise and clipping on independent inputs. Heavy tails can invalidate this precision budget. A finite correlated sample cannot reject a statement about intersections of algebras.

**Decision.** In the bracket argument only two noncommuting field responses per region suffice. In the moment argument the price of avoiding vector calibration is agreement across arbitrarily many measurements. Neither argument eliminates the choice of what a local apparatus can access. They give two conditional ways to reduce the gain to its mean and leave the absolute unit of action and the fate of individual records open.
