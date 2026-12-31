# 42L · Information needed for a relative sign

[Guide](polarity.md) · [Protocol and sources](polarity-protocol.md) · [Numerics](polarity-check.md)

## 1. A lower bound for every endpoint measurement

Consider the additive chiral current algebras of $(-1,1)$ and $(D-1,D+1)$ for $D>2$, with the vacuum, normalization and test spaces of [42J](twowindows-proof.md). The split property gives the normal product state $\gamma$ of the two vacuum marginals. Reflection of the **field value** $j\mapsto-j$ preserves both the symplectic form and the one-window state. The split isomorphism permits the identity on one factor and this automorphism on the second. No physical operation supported in the gap is asserted. The two models $\omega_+,\omega_-$ are the same blank described in the two possible relative conventions. Each has relative entropy to $\gamma$ equal to the vacuum mutual information $I_D$.

The same unknown sign applies to $n$ independent copies. Allow arbitrary collective measurements specified in the recorded coordinates, with the same ancillary state and processing under either sign. Thus the hypotheses differ only in their input states. An extra calibrated reference, coupling that reveals a sign or a mode outside the windows changes this problem.

With a fair prior on the label $B$, let $P_\pm$ be the output laws of the decision, $Q$ its law under $\gamma^{\otimes n}$ and $\bar P$ the equal mixture. Additivity and data processing give, in nats,
$$
 n I_D\ \ge\ \tfrac12\sum_{\pm}D_{\rm KL}(P_\pm\Vert Q)
 = I(B;\widehat B)+D_{\rm KL}(\bar P\Vert Q)
 \ \ge\ \ln2-h(\alpha)
$$
if both conditional errors are at most $\alpha<1/2$. Here $h$ is the binary entropy with natural logs. Given the decision, reporting just the error bit recovers $B$, so conditional entropy is at most $h(\alpha)$. This proof never assumes that independently flipping the label on every trial describes the experiment.

For $\eta=4/D^2$, [Arias et al., Eq. (5.79)](https://arxiv.org/pdf/1809.00026#page=25) found $I_D=\eta^2/60+\eta^3/70+O(\eta^4)$. Consequently
$$
 \liminf_{D\to\infty} n(D)/D^4 \ \ge\ \tfrac{15}4 [\ln 2-h(\alpha)].
$$
The lower bound survives any sign-independent loss channel. Its leading constant need not be attainable. Restriction to a finite mode space gives a **lower** bound on $I_D$ and cannot be substituted for an upper bound in this argument.

## 2. Separate derivation of the leading vacuum term

Use nested finite symplectic test spaces in each arm as in [42J §1](twowindows-proof.md#1-a-positive-resolvent-representation). For a symplectic eigenvalue $\nu\ge1$ in vacuum units the entropy is
$$
 g(\nu)=\tfrac{\nu+1}2\log\tfrac{\nu+1}2-\tfrac{\nu-1}2\log\tfrac{\nu-1}2
 =1-\log2+\tfrac12\int_0^1\log(\nu^2-s^2)\,ds.
$$
Differentiate and match the constant at large $\nu$. In canonical coordinates with unit skew blocks the determinant of the covariance plus $i s$ times the skew matrix is the product of the factors $\nu^2-s^2$ by symplectic diagonalization. The skew form has no cross terms. Changes of basis within the two arms cancel between joint and separate determinants. Thus the Schur complement gives
$$
 I_D=-\tfrac12\int_0^1\log\det(1-L_s^*L_s)\,ds,
 \qquad L_s=A_s^{-1/2} C_D A_s^{-1/2}. \tag{1}
$$
Here each arm has the same orientation, $A_s=\tau+i s\sigma$ is the one-arm form and $C_D$ is the cross covariance. In finite dimensions use the restricted forms.

To justify the continuum formula for sufficiently large $D$, put $s=\tanh y$. The rank-one series in [42J §3](twowindows-proof.md#3-the-separated-windows-and-an-endpoint-issue) converges also in Hilbert–Schmidt norm. Each summand's norm in that class is the same product of vector norms used there. With $w=dx/du$ for $x=\tanh(u/2)$, $a_s=A_s^{-1/2} w$ in these coordinates, fix $0<\epsilon<1$. Then
$$
 \|L_s\|_{\rm HS}\le K D^{-2}e^{\epsilon y},\qquad
 D^2 L_s\ \longrightarrow\ -a_s a_s^*/\pi
$$
in that norm at each fixed $s<1$. The normalized finite matrices are compressions to the images of the test subspaces in the $A_s$ norm, up to orthonormal changes of coordinates. The projections converge strongly to identity since $(1-s)\tau\le A_s\le 2\tau$. Compression thus converges in Hilbert–Schmidt norm at fixed $s$.

There is a second bound needed near $s=1$. The joint form dominates $(1-s)$ times the joint covariance by the Fourier estimate. At $s=0$ the previous estimate bounds the joint covariance below by $(1-KD^{-2})$ times the sum of the separate covariances. After normalization the joint block matrix therefore dominates $c(1-s)$ times identity for some fixed $c>0$. Thus $1-\|L_s\|\ge c(1-s)$, also for compressions. For each singular value $\ell$,
$$
 -\log(1-\ell^2)\le C(1+y)\ell^2.
$$
Indeed the quotient by $\ell^2$ increases with $\ell$ and is bounded at zero. At fixed $s$, trace norm convergence of the squares and this spectral gap give convergence of the log determinant by its power series. After multiplication by $D^4$ the sum is dominated by $C'(1+y)e^{2\epsilon y}$, integrable against $ds=\operatorname{sech}^2y\,dy$. Relative entropy under increasing algebras converges by [Hiai, Theorem 4.1(v)](https://arxiv.org/pdf/1805.02050#page=12). This proves (1) for large $D$ and permits passage to the leading limit. By [42J §§2,4](twowindows-proof.md),
$$
 \lim D^4 I_D=\frac{1}{2\pi^2}\int_0^1\|a_s\|^4\,ds
 =\frac{1}{2\pi^2}\int_0^\infty
  (\pi/2+2y^2/\pi)^2\operatorname{sech}^2y\,dy=\frac4{15}.
$$
This recovers a known coefficient and handles the singular endpoint without a uniform expansion of the inverse.

## 3. Achievable costs

In [42K](twoprobes-proof.md) the standardized semicircle probes on a blank have correlation $-r$ in a matched convention, where $r=-e\rho_D=e/(2D^2)+O(D^{-4})$ at equal independent vacuum efficiency $e>0$. Reversing one sign gives $+r$. Unit variances and zero means are fixed.

* The log likelihood ratio for positive versus negative correlation is $2r\sum X_iY_i/(1-r^2)$. By symmetry the optimum equal-prior test has equal conditional errors. Under positive correlation the sums of squared sums and differences divided by $2(1\pm r)$ are independent $\chi^2_n$. Their normalized fraction has a beta law. The decision error is the regularized incomplete beta $I_{(1-r)/2}(n/2,n/2)$.
* For signs the agreement probabilities are $1/2\pm b$, $b=\arcsin(r)/\pi$, by the angular fraction for an isotropic Gaussian pair after linear transformation. The optimal sign test is majority agreement. For odd $n$ its error is $\Pr[\mathrm{Bin}(n,1/2+b)\le\lfloor n/2\rfloor]\le\exp(-2nb^2)$. Hence $O(D^4)$ copies suffice. By the normal limit for centered sample products or sign products with bounded third moments the analogue and sign counts approach $z_{1-\alpha}^2/r^2$ and $\pi^2 z_{1-\alpha}^2/(4r^2)$ respectively, in ratio to their leading terms. Here $z_p$ is a standard normal quantile.
* An unknown shift up to $\delta$ in either agreement rate replaces $b$ by $b-\delta$ for the worst case when positive. If $\delta\ge b$, both sign records can be independent fair bits. For analogue data a Gaussian nuisance permitting correlation shifts of magnitude $r$ while keeping variances fixed can likewise make the two observed covariance matrices identical. This is a receiver-level counterexample. It does not apply to arbitrary measurements of a clean vacuum.

## 4. More receivers

At $m+1$ disjoint windows of spacing four, a sign convention at each window is stable across all trials. The product of the $m$ successive relative signs is the desired endpoint sign. For independent batches with edge error $u$, the parity mistake probability is $[1-(1-2u)^m]/2$ by multiplying the expectations of the signed mistakes. When every window is read simultaneously, spatial errors can be dependent. Every local marginal is still the pair considered above, so the union bound $m u$ suffices. With no systematic uncertainty, $O(\log(m/\alpha))$ independent arrays of readings suffice at fixed spacing, using $O(m\log(m/\alpha))$ bits. A fixed per-edge bias strictly below $b$ also permits this scaling for independent repetitions. Clock alignment, extra access and stability through the array are resources. No optimality for arrays follows from the two-window bound.
