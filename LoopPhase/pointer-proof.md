# 29V · A joint price for the prescribed wave and a terminal instrument

[Physical question](pointer.md) · [Sources and comparison](pointer-protocol.md) · [Notation for the wave](speed-proof.md)

## 1. Fixed experiment

Prescribe the cyclic Schur channel K of 29U on n orthogonal arrival states, either just at $S>0$ or at every $0\le s\le S$. Use the same joint cost $A=\int b\,ds$, with no common peak constraint. Allow arbitrary auxiliary dimension, a fixed product initialization (purified if necessary), and no intermediate observations. Count all controls. The pointer is a **fixed** projective decomposition of auxiliary space into blank and reports $j=0,\ldots,n-1$. Arbitrary unread degrees of freedom are allowed. Initially the auxiliary state lies in the blank subspace. There is no free change of readout basis.

On uniformly sampled named inputs define R as report probability, C as correct probability and $W=R-C$ as wrong probability per launch. Separately, on the coherent uniform input measure the Fourier output l together with the pointer. Define

$$
p_l=p_l(S),\qquad b_l=\Pr(l,\text{any report}),\qquad B=b_0.
$$

The indexed probabilities $b_l$ differ from the scalar instantaneous cost $b(s)$. We derive the **best C at fixed R and rotation budget**. The result for an allowed W and required C follows by checking feasible R and the maximum C at each R.

## 2. The information part

Each named output is pure on the wave, so an isometry takes $|j\rangle$ to $|j\rangle|v_j\rangle$. Let $P_j$ be report projectors and $P=\sum P_j$. The unnormalized Fourier blocks on the uniform input are

$$
z_l=\frac1n\sum_j e^{-2\pi i jl/n}v_j,\quad
\|z_l\|^2=p_l,\quad\|P z_l\|^2=b_l.
$$

Parseval gives $\sum b_l=R$. Invert the Fourier transform and use the triangle inequality on the direct sum over j of $P_j v_j$. Then

$$
0\le b_l\le p_l,\qquad
\sqrt{n C}\le\sum_l\sqrt{b_l}.
$$

Equality is feasible for every allocation. Introduce orthonormal blank vectors $f_l$, orthonormal label states $e_j$ orthogonal to them, and $\tilde e_l=n^{-1/2}\sum_j e^{-2\pi i jl/n}e_j$. Choose

$$
z_l=\sqrt{p_l-b_l} f_l+\sqrt{b_l}\tilde e_l,\qquad
v_j=\sum_l e^{2\pi i jl/n}z_l.
$$

The z blocks are orthogonal, so the resulting Gram matrix is exactly K. Each label j has equal report rate R and correct amplitude $\sum_l\sqrt{b_l/n}$ on its named input. The constructions below start with $f_0$. They attain the least cost for this allocation.

Given a ceiling $B_{\max}$ on B, set $u_0=\min(p_0,B_{\max})$ and $u_l=p_l$ elsewhere. Feasibility requires $R\le\sum u_l$. The sharp maximum C is
$$
\boxed{C_{\max}=\frac1n\left(\sum_l\sqrt{\min(u_l,t)}\right)^2,\qquad
\sum_l\min(u_l,t)=R.}
$$
Moving mass from a larger to a smaller unsaturated entry increases the root sum until the entries agree or the smaller saturates. This proves the formula with no covariance assumption on competitors. Without the B constraint this is the [known discrimination problem](pointer-protocol.md). The physical restriction below adds one ceiling.

* If $C=R>0$, Cauchy–Schwarz forces all $b_l=R/n$. Thus $R\le n\min p_l$, the [29T](when-proof.md) value, and $B=R/n$ is necessary. This works also for nonuniform rates on individual labels when the prior remains uniform.
* If $B=0$ then $C/R\le(n-1)/n$ when $R>0$. Saturation is possible up to $(n-1)\min_{l\ne0}p_l$. Even an individual report j cannot be infallible at positive rate, since $\sum_i P_jv_i=0$. Cauchy–Schwarz on the other $n-1$ terms gives the same upper confidence per report. This recovers the dimension bound in [Jiménez et al., Eq. (10)](https://arxiv.org/abs/1112.5322) in the symmetric construction.
* With mistakes, the reverse triangle inequality on the same projected sums gives $B\ge [\sqrt C-\sqrt{(n-1)W}]_+^2/n$. It follows by splitting $nP_jz_0$ into the correct term and the sum of the incorrect ones, then summing squared norms over j. The full allocation formula uses all the measured p values.

## 3. One endpoint

Initially the combined uniform probe lies in the matched blank block. Finally the squared norm in this block is $p_0-B$. Its angle away from the initial state is at least

$$
A_{\rm end}(B)=\arccos\sqrt{p_0-B}.
$$

This follows also by grouping the two measured outcomes in the [block speed bound](speed-proof.md). For equality rotate the real unit vector of the $2n$ coefficients $\sqrt{p_l-b_l},\sqrt{b_l}$ from its initial basis vector along the shorter great circle. For each arrival j conjugate the entire orthogonal evolution by the constant diagonal phases $e^{2\pi i jl/n}$ on both sets of coordinates, written in the $f_l,\tilde e_l$ basis. This is one controlled joint unitary starting at identity. Its generator half width is the speed of the vector, by the rank-two construction of 29U. Its terminal output is exactly the one above. This construction prices the whole dilation including the writing step. An uncharged reader that rotates the bath to decide what to report can evade the bound.

## 4. A whole prescribed trajectory

Write
$$
v(s)=\|(\sqrt{p(s)})'\|,\quad L=\int_0^S v\,ds,\quad
\rho(s)=\sqrt{p_0(s)},\quad
\Theta=\arcsin\sqrt{B/p_0(S)}.
$$
The following one-dimensional maximization gives the sharp total cost at fixed B, for **any** feasible choice of the other $b_l$,
$$
\boxed{A_{\rm path}(B)=
\max_{0\le k\le\rho(S)}
\left\{ k\Theta+\int_0^S v(s)\sqrt{1-k^2/\rho(s)^2}\,ds\right\}.}
$$

**Lower bound.** Track all Fourier block norms on the coherent uniform probe. Split only the matched block into blank and report norms $\rho\cos\theta,\rho\sin\theta$. As $\rho$ stays positive, $\theta$ can be taken absolutely continuous from 0 to $\Theta$ in the first quadrant. The block norm bound gives
$$
A\ge\int_0^S\sqrt{v^2+\rho^2(\theta')^2}\,ds.
$$
Project the integrand vector onto the unit vector $(\sqrt{1-k^2/\rho^2},k/\rho)$. The result integrates to the expression in braces. This projection is real because $p_0$ strictly decreases. A simpler, slightly weaker bound by the triangle inequality is
$$
A^2\ge L^2+\rho(S)^2\Theta^2\ge L^2+B.
$$
It immediately forces $B=0$ at zero extra cost and is sufficient for the proposed instrument test.

**Attainment.** Equality in the projection requires
$$
\theta'=\frac{k v}{\rho\sqrt{\rho^2-k^2}}.
$$
Choose k so that the integral is $\Theta$. The integral increases continuously from zero to a value at least $\pi/2$ as k reaches $\rho(S)$. To verify this last point, set $u=\arccos\rho$ and $U=u(S)$. Grouping all unmatched outcomes shows $v\ge u'$. At $k=\cos U$ the angle integral is bounded below by
$$
\int_0^U\frac{k\,du}{\cos u\sqrt{\cos^2 u-k^2}}
=\int_0^{\tan U}\frac{dy}{\sqrt{\tan^2 U-y^2}}=\pi/2
$$
using $y=\tan u$. The integrable square-root singularities at the ends follow from $v\sim1/\sqrt{8s}$ at launch and strictly negative $p'_0(S)$ at any finite positive S. Dominated convergence yields continuity up to the endpoint. This supplies the maximizing k, since equality in a valid lower bound gives a certificate.

Use this $\theta(s)$ for the matched component and constant angles $\arcsin\sqrt{b_l/p_l(S)}$ for every other component. Those components start with zero amplitude, so their directions cost nothing extra. At each s the $2n$ real coordinates split each $\sqrt{p_l(s)}$ by its angle. The controlled rotation in §3 realizes exactly that path with speed $\sqrt{v^2+\rho^2(\theta')^2}$. Thus no hidden dilation or ancillary degeneracy improves the bound. For n = 2, 3 only one off-center direction is needed. The entire trajectory cost equals the endpoint value by the shorter arc with monotone unmatched amplitude (or integrate the formula with $v=u'$). For larger n, independent changes of off-center ratios can force extra length.

Both costs increase continuously in B, strictly above the zero-B value for $B>0$ by the maximizing projection. Invert the chosen cost up to $B=p_0(S)$ to obtain the ceiling of §2, rejecting budgets below the zero-B cost. No clock was fitted. An increasing reparameterization preserves the length. For example $s=S\sin^2(\pi t/(2T))$ makes the initial and possible final square-root singularities integrable with bounded physical speed at fixed finite S. It changes the law in laboratory time.

## 5. Two failures and a test

**Reading twice.** For n = 2 rotate the blank state toward a separate correct label j for each input j. Use $\alpha(s)=\arccos(e^{-s/2})$. The overlap of the two markers is $\cos^2\alpha=e^{-s}$, as required. At $s=\log2$ and $\log4$ the angles are $\pi/4$ and $\pi/3$. Without an intervening read, the later report probability is $3/4$. Measure at the earlier time first. The two branches have equal weights, so the later report probability is $1/2$. An earlier report becomes blank with probability $\sin^2(\pi/12)$ conditional on that report. Terminal readability is weaker than persistence. The construction of [29T §3](when-proof.md) uses fresh storage and absorbing branches.

**Rotated reader.** On the unread bath, split mode l with reported fraction $\min p/p_l$ and take a Fourier readout. This attains the perfect probability $n\min p$ if the split is free. But the same measurement reports on the initially blank $f_0$ with probability $\min p/p_0$, 58.0% in the four-time example. It changes the physical premise. Both failures are in [the controls](pointer-controls.csv).

**Test.** For $n=4,S=4$ the null $A\le L+.01$ gives $B\le .02L+.0001=.0203946$ using §4. Perfect reports on .6 of named inputs require $B=.15$. Add .002 to the first and subtract .002 from the second for worst-case probabilities. [Exact binomial tails and simulation](pointer-cost.csv) use one predeclared statistic. Under calibration uncertainty the null must use an upper bound on $A^2-L^2$, with a lower bound on L available from the sum of measured snapshot arcs in [29U §2](speed-proof.md). Calibrate finite preparation and phase errors in the two experiments as well as the measurement bias. Any unbudgeted error invalidates the numeric design. The test is conditional, with no empirical result.

## 6. Independent checks

Use the [standard environment](README.md) and run from the repository root in a disposable copy.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/pointer.py
python3 -B LoopPhase/pointer_plot.py
python3 -B LoopPhase/verify.py
~~~

* [Main table](pointer-data.csv) reconstructs the actual complex pointer states, their Gram matrix, all named reports and the joint Fourier fractions. Maximum discrepancy below $4\times10^{-15}$. Signed residues of order $10^{-16}$ in zero error rates are roundoff. Allocating the same report rate proportionally to the noncentral probabilities can reduce correctness. The six sizes include 5 and 12 as checks outside the design cases.
* [Direct minimization](pointer-check.csv) propagates probabilities by conditioning on Poisson counts. It minimizes the sum of great-circle distances between adjacent split amplitude vectors with unconstrained angular increments projected to have the required sum. It does not supply the optimal angle profile to L-BFGS-B. At 32 segments some costs miss $10^{-4}$ radians. At 512 the worst discrepancy is below $5\times10^{-7}$. Independently refine continuous quadrature from 48 to 128 Gauss nodes. The analytic lower bound certifies global minimality, independent of optimizer convergence.
* [Full rotation check](pointer-ode.csv) evolves the angle, accumulated generator cost and the real orthogonal completion with DOP853 in $\sqrt s$ for all sizes. Relative tolerances $10^{-6}$ and $10^{-12}$, absolute ten times smaller. Only the refined calculation is required to pass $10^{-9}$. Statistical simulations use seed 2912401 and 50,000 independent replications per row. The mesh points are deterministic.
* [Optional positive matrix check](pointer_sdp.py) optimizes separate success Gram matrices $G_j\succeq0$ in the **arrival** basis, with $T=\sum G_j\preceq K$, $\operatorname{tr}T=nR$ and $\sum_{ij}T_{ij}\le n^2 B_{\max}$. Maximize $\sum_j (G_j)_{jj}/n$. Real matrices suffice by conjugate averaging. At zero cap positivity forces each matrix to kill the uniform vector. No cyclic symmetry is imposed. [24 cases](pointer-sdp.tsv) had maximum objective discrepancy below $2\times10^{-9}$ and constraint violation below $6\times10^{-9}$. SCS tolerance $2\times10^{-9}$, limit 250,000 iterations. This optional table is outside the CSV and PNG replay.

~~~sh
python3 -m pip install cvxpy==1.7.5 scs==3.4.0
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/pointer_sdp.py
~~~
