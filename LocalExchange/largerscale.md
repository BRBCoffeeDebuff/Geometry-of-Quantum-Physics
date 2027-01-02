# 72C · Which scale does a local meter respect?

[Index](README.md) · [Prior work and test design](largerscale-protocol.md) · [Program](largerscale.py) · [Data](largerscale-data.csv) · [Trials](largerscale-trials.csv) · [Replay](README.md#replay)

**There are two different promises a meter might make.** It may respect a consistent way to read a shared gain. A stronger promise says that after applying the meter, every field vector that could be approximated together with its gain by polynomials still admits that same kind of approximation. The first promise follows from the locality conditions below. The second can fail.

In the example a sequence of polynomials settles down to a vector of finite length. Multiply the same polynomials by the gain and their lengths shoot up. A bounded yes-or-no operation can select this limiting vector. Whether it is a physically useful detector is a separate question. Here it only flags a silent part.

![The projection converges in ordinary norm while multiplication grows. Two positive-weight preparations have identical flag probabilities.](largerscale.png)

## A common positive extension

Use the [70W model](onecenter.md). Let $\mathcal D$ be the invariant polynomial field domain, $V$ the central scale polynomial on it, $S=\overline V$, and $\mathcal A$ the unital star algebra of finite products and sums of the bounded local apparatus operators and their spatial translates. Keep [71A's product locality](onemeter.md), without its calibration assumptions. Every product weakly commutes on $\mathcal D$ with a field polynomial supported spacelike to all its factors. No preservation of $\mathcal D$ is assumed.

**Claim.** There is a nonnegative self-adjoint extension $Z\supset S$ on the original Hilbert space commuting spectrally with every member of $\mathcal A$ and with spatial translations. The result does not assert that $Z$ commutes spectrally with all field measurements. The latter may not even exist.

**Step 1. Enlarge the domain.** The same $V$ can be written as a nonzero normalized bracket in a remote bounded region by translation invariance of the central bracket. Thus every $B\in\mathcal A$ satisfies $\langle V u,Bw\rangle=\langle u,BVw\rangle$ for $u,w\in\mathcal D$. On the finite span $\mathcal E=\mathcal A\mathcal D$ set

$$
S_{\mathcal E}\sum_i B_i u_i=\sum_i B_i V u_i .
$$

Testing against $\mathcal D$ identifies the right side as $S^*\sum_i B_i u_i$. This proves well-definedness. Applying the same form relation to $B_i^*B_j$ proves symmetry. This is exactly where separate checks of each effect alone would be insufficient.

**Step 2. Prove positivity on the larger domain.** Take a unit-variance real compact smear X and a far spatial translate $X_a$. In norm on every fixed $u\in\mathcal D$,

$$
\frac{1}{|C_R|}\int_{C_R}X_a^2 u\,da\ \longrightarrow\ Vu,
$$

where $C_R$ are growing spatial cubes. To see this, square the norm of the average of $(X_a^2-V)u$. Each Wick pairing within a translated pair cancels against its $V$ term by [70W](onecenter.md). Every remaining pairing contains a cross contraction between the two translates or from a translate to a fixed smear. The compactly smeared two-point function decays under spatial translation by Fourier integrability. The contractions are uniformly bounded, and the fraction of pairs with either point or their difference in a fixed ball tends to zero. This proves the limit also on finite sums of words. No operator norm limit is asserted.

For all sufficiently distant $a$, product locality for $B_i^*B_j$ and $X_a$ gives

$$
\left\|\sum_i B_i X_a u_i\right\|^2
=\sum_{ij}\langle B_i u_i,B_j X_a^2 u_j\rangle .
$$

Average this identity. The exceptional bounded region has vanishing weight and both sides are bounded in $a$ by the same finite-moment estimates. The limit is $\langle \xi,S_{\mathcal E}\xi\rangle\ge0$ for $\xi=\sum_i B_i u_i$.

**Step 3. Close the positive form.** Every local apparatus unitary in its bounded region algebra preserves $\mathcal E$ in both directions and commutes there with $S_{\mathcal E}$. The same is true of spatial translations by covariance of the generated algebra and $V$. The closed quadratic form obtained from this positive symmetric operator retains the symmetries. Its representing operator is the Friedrichs extension of $S_{\mathcal E}$ by the [invariant-form theorem](largerscale-protocol.md). For apparatus algebras originally specified only by generators, one can use bounded spectral calculus of each self-adjoint local generator. Indeed the form identities for all finite products pass to the local von Neumann closures by successive weak limits with all other factors fixed. Enlarge $\mathcal A$ this way **before** constructing $\mathcal E$. Local unitaries span the bounded local algebras. This proves the claim.

## Why the minimal domain still fails

Return to [71B's lognormal control](onebit.md). Use $\log v$ normal with variance four and mean −2 so $\mathbb E v=1$. On the vacuum polynomial completion $H_0$, let $e$ represent evaluation at zero. It exists since the moment problem is indeterminate, or by the positive product below. Extend the projection $Q$ onto e by zero on all particle sectors above the vacuum.

Every linear field applied to a polynomial vector has vacuum component divisible by v. Consequently Q annihilates its range there and the adjoint form vanishes too. The same holds for every nonconstant word. Assign the algebra spanned by $I,Q$ to every region. Spatial covariance, spacelike commutation of the apparatus and the full weak product condition all hold.

But $Q\Omega$ is nonzero and $S^*Q\Omega=0$. If it belonged to $\operatorname{Dom}S$, it would be in $\ker S$. The latter is zero because minimal multiplication embeds in ordinary multiplication on a representing lognormal space with no mass at zero, separately on each weighted packet space. Thus **Q does not preserve the original closed domain**. In the extension just constructed $ZQ\Omega=0$. That zero eigenvector is possible on the same polynomial completion even though the initial continuous lognormal representation has no atom there. The representations agree on the polynomial moments.

## Checks and physical meaning

Normalize each monomial to length one. The Gram entries through degree n are $\exp[-2(i-j)^2]$. The squared distance of 1 to the span of strictly positive powers through n is the Gram determinant divided by the principal minor omitting index zero. Factoring $\exp(-2i^2)$ from rows and $\exp(-2j^2)$ from columns leaves a Vandermonde matrix with nodes $\exp(4i)$, where i here is an integer index. The ratio equals $\prod_{j=1}^n(1-e^{-4j})$. Its positive limit is $\|Q\Omega\|^2=.9813489$ to seven decimals. The omitted product changes this by at most $e^{-4(n+1)}/(1-e^{-4})$. Multiplication by v sends the jth normalized monomial to the next times $\exp[4(j+1/2)]$.

The program compares that product with linear solves in double and 100-digit precision. At degree 16 the projected vector multiplied by v already has norm $5.78\times10^{14}$. This sequence alone would not exclude a different graph approximation. The kernel proof does. The first simulation printed an underflowed probability as zero. The stored table gives natural logarithms of the risk bounds.

An engineered two-sector flag with symmetric .01 bit flips gives rates .97172 on the vacuum surrogate and .01 on either positive-weight surrogate. Seed 72003 gives .96 and .01 on the first two arms at 100 trials. Reject equal rates for a gap above .40. With per-arm absolute bias .02 and independent launches the Hoeffding bounds are $e^{-12.96}$ and $e^{-27.21}$ or smaller. Calibrate preparation weights and flipping independently and keep blanks. A classical flag reproduces the same counts. This tests an imitation only.

**Decision.** The stronger premise in [71C](quietalgebra.md) cannot be inserted for free. Its conclusion about blindness to ordinary excitations could still hold because this example only detects a zero component. The common extension now gives a route to analyze that remaining question.
