# 37G · Testing joint occupation with two input mixtures

[What the readings mean](ports.md) · [Screen and protocol](ports-protocol.md) · [Instrument](ports-check.md) · [Total energy case](finite-proof.md)

## Physical and mathematical domain

Use the [optical premises of 37E](steps-proof.md#premises), or ordinary quantum optics directly. There are $d$ named input ports with one characterized mode per port and independently known angular frequencies $\omega_j>0$. Model one fixed joint instrument by its probability measure $E$ of positive operators on the represented input space. This permits correlated errors and coherent mixing. Add one flag for any missing, negative, invalid or unassigned record. A valid record is a vector of nonnegative real energies $Y_j$ above blank. For a candidate action $b>0$ in joule seconds fixed externally, use dimensionless coordinates $y_j=Y_j/(b\omega_j)$. Which port the display names is part of the observation.

Independently randomize the phases of calibrated coherent waves, with strictly positive mean occupations $\lambda_j$ before effective measurement loss. Compare two input mixtures with means $\lambda_j$ and $t_j\lambda_j$ for known power fractions $0<t_j<1$. The second preparation can be made by separate harmonic attenuations of depths $h_j=-\log(t_j)/(2\omega_j)$ in seconds. A single equal depth cannot distinguish equal frequencies. The separate filters add physical controls. The instrument cannot receive the setting by any other path.

## A sum of observable averages

Write $p_0,p_t$ for the two product Poisson laws over occupations $n\in\mathbb N_0^d$. Set

$$
C_n=\prod_j t_j^{n_j},\qquad
Z=\exp\sum_j\lambda_j(t_j-1),\qquad
V=\exp\sum_j\lambda_j(t_j^2-1).
$$

Then $Zp_t(n)=p_0(n)C_n$ and $V=\sum_n p_0(n)C_n^2$. For any bounded real score $U$ and bounded additional check $R$ on the reports,

$$
D=\mathbb E_0[U^2+R^2]-2Z\mathbb E_t U+V
=\sum_n p_0(n)\int[(U-C_n)^2+R^2]\,d\nu_n,\qquad
\nu_n(A)=\langle n|E(A)|n\rangle .
$$

This follows by expansion as in [37F](finite-proof.md#test-and-proof). Only the left side is measured. There is no hidden occupation assigned to an individual run. Use $U=-1,R=0$ on a flag.

* **Raw comparison.** Use $U=C_y$ with real exponents and $R=\operatorname{dist}_\infty(y,\mathbb N_0^d)\le 1/2$. The meter may display continuous values. We explicitly test the proposed spacing.
* **Window comparison.** Use $U=C_k$ if $\max_j |y_j-k_j|\le .2$ for some integer vector $k\ge0$ and $U=-1$ otherwise. Use $R=0$. The windows are disjoint. This comparison discards precision within each window while retaining all launches.

**Claim.** Suppose $C_n=C_m$ for nonnegative integer vectors implies $n=m$. Exact zero gives the joint occupation measurement on every input in the represented space, for raw or window labels respectively. Conversely that measurement gives zero.

Each $p_0(n)$ is positive. Vanishing forces $U=C_n$ and $R=0$ almost surely on each row. This excludes flags and forces the appropriate label uniquely. For any event of these labels, $0\le E(A)\le I$, and each number vector has expectation zero or one. The corresponding positive square root of $E(A)$ or $I-E(A)$ annihilates that vector. Thus $E(A)$ equals the diagonal projection onto precisely the rows in the event, even on superpositions. The converse is direct. No information about the final state of the field or the detector follows from this step.

## Why two settings can work and when they fail

The injectivity condition is equivalent to no nonzero integer relation among the $\log t_j$, by moving negative terms to the other side. Distinct reciprocal primes work by unique factorization. With $(1/2,3/8)$ the exponent of 3 fixes the second index, and the exponent of 2 then fixes the first. Equal filters hide an entire swap. At $(1/2,1/4)$ the rows $(2,0)$ and $(0,1)$ coincide in score. A device may exchange those labels without penalty.

For the main filters, even two distinct transmissions fail if we use only the raw scalar $C_y$. On $(1,0)$ return $(0,\log(1/2)/\log(3/8))$. This fractional reading has exactly the required score. The extra check catches it. Conversely $(.9,.1)$ passes the first window even though the raw report is wrong. With only scalar exponentials and no spacing check, $d$ independent rows of log transmissions plus one shared base setting suffice for exact real vectors by linear inversion. Fewer rows in that construction leave a null direction along which a strictly positive occupation can be moved slightly.

One fixed input law alone cannot certify an arbitrary joint meter, even given its entire measured output distribution. A constant random response with that distribution fits it. Thus two input settings are minimal in this unrestricted, untagged comparison with the stated spacing test. This counts settings, not samples. If the actual global marginal measurements are already known sharp, positivity forces the unique joint by the [sharp marginal theorem](ports-protocol.md). Testing each meter in isolation does not establish those marginals in a coupled apparatus. The [projected energy laws in 35O](../OutcomeGeometry/paths-proof.md) had a different domain.

## Precision on the one-excitation subspace

Consider the window rule and $d\ge2$. Choose $1>q=t_1>t_2>\cdots>t_d>q^2$. The blank scores 1, all multiple occupations score at most $q^2$, and each single excitation $e_j$ is separated from every wrong label or flag by at least

$$
\gamma=\min(1-q,t_d-q^2,\min_{j<d}(t_j-t_{j+1})).
$$

Write $p_j=p_0(e_j)=e^{-\sum_k\lambda_k}\lambda_j$ and $p_*=\min p_j$. For row error probabilities $r_j$ the identity gives $\gamma^2\sum_j p_j r_j\le D$. For any union of report bins, the difference of the actual effect and ideal projection has squared column norm on $e_j$ at most $r_j$, by $E^2\le E$. The operator norm restricted at input to the single excitations is bounded by the square root of the sum of these squared norms. Taking expectations and then the supremum over events gives

$$
\operatorname{TV}(\text{actual},\text{ideal})\le
\min(1,\sqrt{D/p_*}/\gamma)
$$

for every state supported in this subspace. This protects coherence across ports. It bounds the error of the **whole distribution**, including the failure bin.

Within the displayed ordering the $d$ gaps from $q$ down to $q^2$ sum to $q-q^2$, so $\gamma\le 1/(4d)$. Equality is attained at $t_j=1/2-(j-1)/(4d)$. Also $p_*\le1/(ed)$ by maximizing $s e^{-s}/d$ for $s=\sum\lambda_j$, attained with $\lambda_j=1/d$. Thus $D\le\epsilon^2/(16 e d^3)$ suffices at these settings for error at most $\epsilon$. Higher occupation scores can collide for this spacing design. No global optimality for all levels or other tests is claimed. Even with fully distinct codes a wrong row at very high occupation costs arbitrarily little. Nothing bounds an unmonitored port outside the assumed modes.
