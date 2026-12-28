# 29N · The least disturbance for two reports

[Examples and instrument](witness.md) · [Prior work](witness-protocol.md) · [Numerical checks](witness.py)

The first bound below uses every entry of the measured report table. The second keeps just how often the observers disagree and their average success. The same square-root geometry suffices.

## 1. Full tables, including nonuniform errors

Let n orthogonal time slots form a cycle, $n\ge2$. An instrument returns a wave and sends reports to separate observers. For named input i, let $J_i(a,b)$ be the probability of the two guesses. Missing results receive a predetermined completion to a guess, using independent coins where specified. Observe the same channel using the four-phase neighboring probe of [29M](arrival-proof.md). Its unconditional error e counts the wrong port as one and any out-of-pair mode as half. Assume a fixed channel irrespective of the preparation, no signal to the registers from the analyzer, and arbitrary unobserved auxiliary systems. The observers receive no identifying input tag.

Define the unit vectors $h_i(a,b)=\sqrt{J_i(a,b)}$. Then

$$
e\ge e_{\min}(J)
=\frac{1}{4n}\sum_i\|h_i-h_{i+1}\|^2
=\frac12\left(1-\frac1n\sum_i h_i\cdot h_{i+1}\right).
$$

**Proof.** Purify the instrument. Let $u_{ki}$ be the vector left in the rest of the apparatus on retained output k for input i and $v_i=u_{ii}$. As in 29M, $1-2e$ is the mean real part of $\langle v_i,v_{i+1}\rangle$. A joint report has effects $M_{ab}\ge0$ summing to I on the rest, with $J_i(a,b)=\sum_k\|M_{ab}^{1/2}u_{ki}\|^2$. Insert the sum of effects in the inner product and apply Cauchy–Schwarz termwise. The result is at most $\sum_{ab}\sqrt{J_i(a,b)J_{i+1}(a,b)}$. This is the classical fidelity argument of [Uffink and Hilgevoord, Eq. (8)](witness-protocol.md) applied to the two compatible readouts.

**Attainment.** The isometry $|i\rangle\mapsto|i\rangle\sum_{ab} h_i(a,b)|a\rangle|b\rangle$ preserves orthogonality because the retained slots are orthogonal. Read the two registers in the named basis. Their joint table is J and all overlap inequalities are equalities. Thus an arbitrarily specified table is compatible with an error **budget** e exactly when this inequality holds. Extra unread couplings can increase the error. This argument is about allowed observed tables. It does not compute their sampling uncertainty from finite counts.

**Independent registrations.** Conditional independence means $J_i(a,b)=A_i(a)B_i(b)$ for each i. This follows from a tensor product of the two marker states conditional on i with local measurements. The table condition alone does not prove that stronger microscopic factorization. Define the adjacent affinities $r_i=\sum_a\sqrt{A_i(a)A_{i+1}(a)}$ and $s_i$ analogously for B. The maximum returning contrast is $\langle r_i s_i\rangle_i$, attained by product amplitudes. If all $r_i=r$ and $s_i=s$, this is $rs$. Multiplying the two means can fail in either direction. For eight slots let each observer report the input perfectly except that slot 1 is also called 0. Only one edge has affinity one, so the true contrast can reach $1/8$ whereas the product of means is $1/64$. Rotate one observer's table by one input position and the contrast ceiling becomes zero with those same means. See [controls](witness-controls.csv).

## 2. Exact envelope at a specified disagreement rate

Let $P=(P_A+P_B)/2$, where success means a correct time guess under the uniform prior. Let $D=\Pr(A\ne B)$, also under the uniform prior. Use $S$ for a one-step cyclic shift and $L=(2I-S-S^\dagger)/4$. Write $E_i$ for the coordinate projector onto i. For $\lambda\ge0$ define

$$
h(\lambda)=\lambda_{\max}(E_0-\lambda L),\qquad
g(\lambda)=\lambda_{\max}((E_0+E_1)/2-\lambda L).
$$

The sharp ceiling for P at error at most e and fixed D is

$$
\boxed{P_{\max}=\inf_{\lambda\ge0}
[\lambda e+(1-D)h(\lambda)+Dg(\lambda)].}
$$

It is also the greatest common success rate achievable by both observers.

**Bound.** For each possible reported pair let $z_{ab}$ be the length-n vector with entries $h_i(a,b)$. Then

$$
nP=\sum_{ab} z_{ab}^T\frac{E_a+E_b}{2}z_{ab},\qquad
ne_{\min}=\sum_{ab} z_{ab}^TLz_{ab}.
$$

The sums of squared norms of the vectors with equal and unequal labels are $n(1-D)$ and $nD$. Subtract $\lambda ne_{\min}$, then apply the largest eigenvalue bound to each pair. Among unequal labels the largest such eigenvalue is attained at adjacent positions.

To verify that last assertion, take $\lambda>0$. For two distinct positions at cyclic distance d the top eigenvalue t is positive by the uniform trial vector. A largest eigenvector is strictly positive and unique up to scale by adding a scalar identity and applying Perron–Frobenius to the connected nonnegative matrix. Put $G=(tI+\lambda L)^{-1}$. Solving the eigenvector equation at the two marked sites gives $G_{00}+G_{0d}=2$ for the positive symmetric vector. This sum decreases strictly in t by the spectral expansion on $(|0\rangle+|d\rangle)/\sqrt2$. At fixed t it decreases with d up to half a turn since the [circle resolvent](arrival-proof.md) is proportional to $r^d+r^{n-d}$ with $0<r<1$. Thus the largest t occurs at $d=1$. For one position the equation is $G_{00}=1$, so $h>g$ for finite positive $\lambda$. At $\lambda=0$ the answers are 1 and $1/2$.

**Attainment.** For given $\lambda>0$ take positive normalized maximizing vectors x for h and y for g. Set

$$
J_i(a,a)=(1-D)x_{i-a}^2.
$$

For each edge $(a,a+1)$ assign $Dy_{i-a}^2/2$ to each ordering of that pair, adding the contributions if n = 2. Each row sums to one by translation. Both successes are equal and the two Rayleigh bounds saturate. For n = 2, y is uniform, so combining the duplicate pairs does not change their energy. The attained error is $(1-D)x^TLx+Dy^TLy$.

This error is continuous for positive $\lambda$ by simplicity. It tends to zero as $\lambda$ grows by comparison with the uniform vector. As $\lambda$ tends down to zero, x tends to the coordinate vector at zero and y to the positive balanced pair. This follows from the maximizing subspace at zero and reflection symmetry at positive $\lambda$. The limiting error is $(1-D)/2+D/4$ for $n>2$ and $(1-D)/2$ for $n=2$. Intermediate budgets follow by continuity. Above that value take the limiting construction, which attains $1-D/2$. At zero error use uniform x and y and let $\lambda$ tend to infinity in the bound. Both maximal eigenvalues then tend to $1/n$, by the uniform lower bound and convergence of the eigenvectors. This also deals with $D=1,n=2$. No assumption of homogeneous experimental errors entered the upper bound.

## 3. Why saturation forces agreement

At $D=0$ the formula is [29M's single-observer bound](arrival-proof.md). It is attained by making two copies of the same **basis** label, which can be read by either observer. Arbitrarily many copies are possible. There is no duplication of unknown nonorthogonal states.

For $0<e<1/2$, choose a finite positive multiplier from the one-coordinate optimum. If $D>0$, evaluating the two-observer bound at that same multiplier lowers the ceiling strictly by at least $D(h-g)$. Thus two observers attaining the individual ceiling must agree with probability one. Under conditional independence a joint distribution supported on the diagonal is a point mass for each input. Such a deterministic rule cannot attain this interior ceiling. Equality in the one-site Rayleigh bound would require every nonzero answer column to be a positive multiple of a strictly positive translated eigenvector. A deterministic rule with that property gives the same answer for all inputs, whose success is only $1/n$. At $e=0$ a constant guess does attain chance, and at $e=1/2$ a perfect copy of the true bin is possible.

For identical, cyclically translated registrations with constant edge affinity r, the joint contrast is bounded by $r^2$. The optimal individual rate under this restriction and $e<1/2$ is

$$
B_n\left(\frac{1-\sqrt{1-2e}}2\right).
$$

Apply 29M to each square-root table with $r\ge\sqrt{1-2e}$ and take two copies of the optimal marker independently. At this checkpoint the corresponding unrestricted independence optimum has not been established.

## 4. An experiment distinguishing joint records

Use translated 29M amplitudes $X_{ia}\ge0$ for a single pointer. Write $r_{ij}=\sum_a X_{ia}X_{ja}$. For named input i prepare independent markers with amplitudes $X_{ia}X_{ib}$. Dephase their label registers, leaving the returned signal accessible. Either distribute a and b separately, or distribute a twice and hide b. In both devices the effect on the signal matrix element $|i\rangle\langle j|$ is multiplication by $r_{ij}^2$. In both, retaining the signal together with just one recorded answer a gives coefficient $X_{ia}X_{ja}r_{ij}$ on its a block. The equality holds for all inputs by linearity, including an entangled reference. The two-observer tables differ. A joint conditional product yields agreement $\sum_a X_{ia}^4$. A duplicate agrees with certainty. [Calculations](witness-modes.csv) check these coefficients. No such equivalence is claimed for access to the hidden marker or to undephased quantum registers.

Let C be the within-trial agreement probability, and $C_\times$ the agreement probability with B taken from another independent trial at the same i, averaged over i. The randomized scoring rule in the [reader's note](witness.md) gives a Bernoulli success probability $(1+C-C_\times)/2$. Under conditional independence $C=C_\times$ even for a nonuniform prior if matched correctly. The primary alternative copies with probability .2 and distributes the independent labels otherwise. At n = 8 the common single-observer accuracy is .25693075 and $C_\times=.15257052$. Thus $C=.32205642$ and the score probability is .58474295. [Exact design](witness-cost.csv) uses binomial upper tails at .502 and .58274295. The simulated rejection fractions have standard errors .00089 and .00196 in 10,000 batches. On actual trials use independent reset, calibration and the prespecified missing-record coding. No observed effect has been reported.

**Failures.** In the [biased-prior control](witness-bias.csv) half the named launches use slot 0 and the rest are uniform over the other seven. Unrestricted trial shuffling would change independent agreement from .15257 to .13006. A hidden offset of one slot on both reports with probability one half generates a score .503438 even with matched repeats. In a different table every row starts uniform on the 64 answer pairs. Add $1/64$ to entries $(0,2),(1,3)$ and subtract it from $(0,3),(1,2)$. The marginals and agreement do not change but conditional total variation from independence is .03125. The chosen test measures only one contrast.

## 5. Checks and interpretation

[Code](witness.py) solves the two small eigenvalue problems, reconstructs the joint table, and independently optimizes all nonnegative square-root amplitudes for 16 cases without imposing translations. [Primal values](witness-opt.csv) agree within $10^{-8}$. [Random complex tests](witness-random.csv) propagate through 120 isometries with an extra mode, preserving all outcomes. The register optimization is deterministic, and grid rows are diagnostic cases. Seeds 2912141–2912143 apply to the numerical optimizer, synthetic batches and random gates respectively. [Replay](README.md) compares all generated files.

The conventional alternative for the matched example is simply to compute two marker overlaps and then wire their classical labels differently. No geometric necessity identifies the instant at which information becomes a fact. The sharp envelope is useful for quantitative calibration. The repeated-launch comparison adds a shared preparation with independent resets, two accessible reports and an assumption about sources of correlation. Neither agreement nor its absence establishes a physical direction of time.
