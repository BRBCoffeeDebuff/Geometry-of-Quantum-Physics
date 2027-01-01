# 76Y · Twelve exact pairs and a grid that fails

[Index](README.md) · [Prior work and test design](edgetests-protocol.md) · [Program](edgetests.py) · [Data](edgetests-data.csv) · [Solver](edgetests-solver.csv) · [Checks](edgetests-checks.csv) · [Trials](edgetests-trials.csv) · [Replay](README.md#replay)

**Twelve pairs of exact checks suffice for one common nonlinear model. Twelve evenly spaced checks can fail completely.** The difference is visible in the left panel. Every blue dot is a perfect exchange. The orange peaks between them reach the error of a device that leaves the two inputs where they started.

![An oscillating curve returns to zero at every regular check. Random settings reveal the rapid and slow errors but miss the analytic counterexample.](edgetests.png)

An exact check here means measuring an **amount**. Prepare the first mode exactly at the meter line, then repeat with the second at the line. In each preparation the opposite output must arrive exactly at that line. Two illuminated lamps cannot establish that equality.

The twelve-pair statement applies to one fixed polynomial interaction up to fourth degree in the wave components, with no external drive and no other modes. Draw the total action and phase of each pair from a continuous density over an open set. Almost every such design works in exact arithmetic. It is a sufficient count, with no claim of minimality. For noisy measurements there is a stability theorem when the size of the interaction is bounded, but its unknown constants give no laboratory tolerance. Below is a reason why such a restriction matters.

## Use existing analytic identifiability theory

Use [76X](onefixedcoupling.md) with threshold one and absorb the fixed duration into the Hamiltonian. For $N>1$ and relative phase $\phi$, take $a=\sqrt{x}$ and $b=\sqrt{N-x}\exp(i\phi)$. Write $z_H(x,N,\phi)$ for the final action in the second mode. The two preparations give the residuals
$$
 r_1=z_H(1,N,\phi)-1,\qquad
 r_2=z_H(N-1,N,\phi)-(N-1).
$$
Conservation converts the second residual to the negative of the return error at the other cut. Use $F(H;N,\phi)=r_1^2+r_2^2$.

* The flow is analytic in the coefficients and in these inputs on a connected open rectangle away from $N=1$. Conservation prevents blowup. If $F$ vanishes there, analytic continuation gives the two circle equalities for every phase. The [proof of 76X](onefixedcoupling.md#proof) uses exactly those equalities from step 2 onward. They imply exact exchange on all amplitudes.
* Invariant real polynomials of wave degree $2k$ are Hermitian forms on the $k+1$ monomials $a^j b^{k-j}$, as follows by matching numbers of barred and unbarred factors. The $(k+1)^2$ real coefficients are independent by monomial independence in the complexification. One dimension proportional to $N^k$ is invisible because it produces a common phase. Ignore the constant as well. Through degree $2d$ this leaves
$$
 D=\sum_{k=1}^d[(k+1)^2-1]=d(d+1)(2d+7)/6.
$$
* Apply [Amir et al., Theorem A.2](edgetests-protocol.md) to the common zero set, with parameters in $\mathbb R^D$ and an open connected design domain. The analytic functions on open domains are covered by countable restrictions to compact boxes. Each nontrivial residual has a zero set of dimension at most one in the two-dimensional design domain. Equivalently, for $m$ pairs the incidence set of bad parameters and passing designs has dimension at most $D+m$, smaller than the design dimension $2m$ if $m>D$. This accounts for all possible parameter choices simultaneously. At degree four, $D=3+8=11$, so 12 pairs suffice. The prior theorem does the sampling work. The [sphere argument](onefixedcoupling.md) specifies the physical consequence.

For one such design set $L(H)=\sum_j F(H;N_j,\phi_j)$. Its zeros are exactly the exchange models in this family. On any fixed compact coefficient set the [Łojasiewicz distance inequality](edgetests-protocol.md) gives $\operatorname{dist}(H,\{L=0\})\le C L(H)^\beta$ for some $C,\beta>0$. On a bounded set of launch actions the flow is uniformly Lipschitz in parameters on compact sets. Nearest zero parameters remain bounded by comparison with one known exchange. Taking a compact convex hull to apply the derivative bound gives
$$
 \sup_{\text{bounded launches}} |z_H-x|\le C' L(H)^\beta .
$$
This is an existence result. The constants can depend on the settings, degree, launch range and prior strength bound. It does not certify the particular finite precision random numbers in the data file. The next task is an explicit bound.

## Why bounding degree alone fails

Consider $H_q=\pi(1/2+qN)X$ with $X=2\operatorname{Re}(\bar a b)$, in unit duration and action units fixed by the threshold. Both $N$ and $X$ are conserved. The matrix exponential has a common phase $\exp(-i\pi q X)$ and a mixer of angle $\pi(1/2+qN)$. If $qN$ is an integer the actions exchange for every phase and split. Thus $q=20$ defeats the twelve totals $25/20,\ldots,36/20$. A single total 1.5 also hides $q=2$.

A stronger obstruction holds for **any** finite list of totals. The vectors $n(N_1,\ldots,N_m)$ modulo one have a convergent subsequence in the compact torus. Take differences of sufficiently far separated terms of that subsequence. This gives arbitrarily large integer $q$ with all $qN_j$ arbitrarily close to integers. All measured residuals then approach zero. On any fixed interval of positive length the relative error persists. At a uniform point on the state sphere,
$$
 E[(z-x)^2\mid N]/N^2=\sin^2(\pi q N)/3.
$$
Indeed the incident and stored readings are projections onto axes separated by twice the excess mixer angle. The uniform sphere has second moment $I/3$, and action is half the height plus a constant. The interval average of this expression tends to $1/6$ by integrating the cosine. This is a worst-case fit to known settings. A device fixed before fresh random tests need not be able to evade them. Exact generic results and unstable finite precision coexist.

## Checkable comparison

The [program](edgetests.py) integrates complex amplitudes, checks the analytic mixer against progressively tighter tolerances, and separately integrates the reduced sphere for $H=\pi X/2+.31(x-c)^2$ and the [analytic coordinate change](onefixedcoupling.md#attempts-to-break-the-theorem). The latter passes the exact circle tests but lies outside the polynomial family. The quartic twist fails them. These are diagnostic variants. The [refinement table](edgetests-solver.csv) shows why the fast control needs care. A solver tolerance of $10^{-7}$ left amplitude discrepancies near .000148. At $3\times10^{-13}$ the largest checked error fell below $1.1\times10^{-10}$. Run **python3 LocalExchange/edgetests.py** under [replay](README.md#replay), seed 76025.

For one independent physical check draw $N$ uniformly over $[1.2,1.8]$, $x$ uniformly on $[0,N]$ and the relative phase uniformly. Use the [two independent shifts](betweenlines.md#how-to-reveal-it) of width two on each analog input and stored pair. The probability of both flags is $E[(z-x)^2]/4$ since $|z-x|<2$. For $q=20$ direct integration gives .094995 and 131,072 simulated preparations give .094872, with sampling standard error about .00081. Ideal continuous exchange gives zero. So would perfect exchange of actual discrete levels on a preparation restricted to those levels.

Reject perfect transfer at **22 or more** double flags in 2,000 independent trials. Qualify input records, paired scales, timing, loss and shift independence on standards with total probability bias at most .005 and joint calibration risk .001. Count missing comparisons against the null. Sampling risk at .005 is .000676 and miss probability at the adverse .055 rate for an intrinsic .06 is below $4\times10^{-26}$. See [synthetic campaigns](edgetests-trials.csv). This checks transfer directly. No finite grid establishes the assumed model class, an elementary action or an irreversible outcome.
