# 72F · When a pair and a quartet suffice

[Index](README.md) · [Prior work and test design](twopackets-protocol.md) · [Program](twopackets.py) · [Data](twopackets-data.csv) · [Growth](twopackets-growth.csv) · [Trials](twopackets-trials.csv) · [Replay](README.md#replay)

**Either the field has an unambiguous family of sharp measurements, or an ordinary responsive meter has to lose part of a distant reference packet in a precise sense.** The reference tests need only use two packet orders, a pair and a quartet. They must work for all the specified initial scale weights and local products. Two observations alone could never establish this premise.

The earlier [blindness result](quietalgebra.md) assumed that every meter preserved a particular domain of an unbounded operator. [A zero flag](largerscale.md) broke that assumption. Here a condition on approximating output states replaces it. The zero flag is allowed. The new condition is **additional**. We have not deduced it from spacelike commutation.

![High moments make a constant transfer between different weights unbounded. A finite register illustrates the cost of using an incomplete recovery space.](twopackets.png)

## Statement

Keep [70W](onecenter.md) and [71A's bounded product locality](onemeter.md) on the polynomial-cyclic field space. For each member B of the localized apparatus star algebra (including products in bounded unions), each scalar polynomial p and both $n=1,2$ suppose
$$
R_n(B,p(V)\Omega)=0 .
$$
This is [72E's residual](spectator.md) with a fixed approximant chosen before taking the distance to infinity. Equivalently
$$
B V^n p(V)\Omega\in\mathcal L_n=\overline{V^n\mathcal D}.
$$

If **any** weighted Hamburger problem is indeterminate, each B has form $cI+dQ_0$, where $Q_0$ is the at-most-one-dimensional projection representing evaluation at zero on the invariant polynomial space, extended by zero on positive particle numbers. Put $Q_0=0$ if evaluation there is unbounded. In particular, distinct rates on two states both orthogonal to that possible flag imply [70Z's determinate criterion](sharpcriterion.md) and unique sharp field closures. This does not say the apparatus itself measures a sharp observable or that the shared scale is constant.

## Proof

### 1. Two inclusions force multiplication on high sectors

Use $H_j$ for the polynomial completion with weight $v^j\,d\mu(v)$, for any nonnegative representing measure. The j-particle space is $H_j$ tensored with the ordinary packet space. On that sector $\mathcal L_n$ consists of the range of the isometry $H_{j+2n}\to H_j$, $u\mapsto v^n u$, tensored with the identity. This follows by the [Wick packet decomposition](onebit.md). No density in the full measure space is assumed.

Recall [the weighted facts](quietalgebra.md). Indeterminacy in one weight implies it at all sufficiently high weights. For clarity, evaluation at a nonreal point is bounded there. Multiplying p by v transfers that bound to the weight two higher. At positive indeterminate weight j, bounded evaluations uniform on $[0,1]$ and absence of a zero atom in $v^j d\mu$ imply $\|p\|_j\le C\|p\|_{j+1}$. Indeed take a small interval around zero contributing at most half the squared norm and divide by the lower endpoint outside it. This transfers bounded nonreal evaluation to the next weight. In indeterminate spaces the elements are entire functions by [the Jacobi kernel theorem](twopackets-protocol.md). Whenever the higher weight is indeterminate, inclusion from it to a lower one is bounded by controlling $[0,1]$ by point evaluation in the higher space and the remainder by the weights themselves. When both are indeterminate that inclusion is identity on entire functions.

Fix a sufficiently large $j>0$ and a unit packet in that sector. Take the matrix block T of B from $H_0$ to $H_j$ obtained by testing that packet. Form commutation with V, realized by a distant bracket, says
$$
\langle q,T(vp)\rangle_j=\langle vq,Tp\rangle_j
$$
for polynomials. Pair recovery gives $T(vp)=v R p$ with a bounded map $R:H_2\to H_{j+2}$, since $\|v R p\|_j\le\|B\|\,\|vp\|_0$. Quartet recovery gives $T(v^2p)=v^2 w$ with $w\in H_{j+4}$ depending on p. Therefore
$$
\langle q,w\rangle_{j+2}
=\langle q,T(v^2p)\rangle_j
=\langle vq,T(vp)\rangle_j
=\langle q,Rp\rangle_{j+2}.
$$
The first equality uses the bounded inclusion $H_{j+4}\to H_{j+2}$ and polynomial approximation. Thus $w=Rp$ as entire functions. Comparing $vR(vp)=v^2w$ in $H_j$ yields
$$
R(vp)(z)=z(Rp)(z).
$$
In particular $R p=p f$ for the entire function $f=R1$. This step needs both orders. It has not moved the minimal closed operator past B.

If $H_2$ is determinate, a nonzero f would give a bounded evaluation on $H_2$ at some nonreal z by division by $f(z)$. This contradicts density of $(v-z)\mathbb C[v]$ there. If $H_2$ is indeterminate, compose R with bounded inclusion back to $H_2$. Every reproducing kernel is an eigenvector of the adjoint multiplier, with eigenvalue $\overline{f(z)}$. Hence f is bounded throughout the plane, so constant. A nonzero constant cannot work either since
$$
\frac{\|v^l\|_{j+2}^2}{\|v^l\|_{2}^2}
=\frac{m_{2l+j+2}}{m_{2l+2}}\longrightarrow\infty .
$$
The support is unbounded, and weighting by higher powers puts asymptotically all normalized mass beyond each fixed positive threshold. Hence R vanishes in either case.

As B and the test packet were arbitrary, **all** $BV\Omega$ have the same finite upper particle cutoff. Its value depends on the weights alone.

### 2. Copying removes the finite cutoff

If some self-adjoint B had a positive k-particle component in $BV\Omega$, choose a remote Hermitian Wick witness A of that order as in [72D](doubleprobe.md). Then $\langle A\Omega,BV\Omega\rangle=\langle VA\Omega,B\Omega\rangle\ne0$. Perform the doubling argument starting with $VA$ in place of A. At every doubling the central factors multiply. Removing cross contractions retains at least one explicit V. Thus one can move a V back to the input by form locality. This gives bounded products C with arbitrarily high particle components of $CV\Omega$, contrary to step 1. Real and imaginary parts cover general B. Every $BV\Omega$ is therefore spatially invariant.

### 3. Eliminate a possible zero ambiguity in translating the meter

Fix a spatial translate and write $C=B_a-B$. Then $CV\Omega=0$. Take a weak limit T of large spatial averages of $C^\dagger C$. By the [averaging argument of 71A](onemeter.md), T is positive, spatially invariant, central in the bounded apparatus algebra, and form commutes with every field polynomial. It satisfies $TV\Omega=0$ because every translated difference kills $V\Omega$. Hence $T\Omega$ is orthogonal to every positive power of V by form commutation. It is in $H_0$ and therefore belongs to the at-most-one-dimensional span of the evaluation vector at zero.

Thus $T=cQ_0$ for a nonnegative c, allowing zero. Indeed the two operators agree on the vacuum after choosing c. The projection form commutes with every field polynomial because the vacuum component of a field applied to a polynomial vector is divisible by v. Two such bounded operators agreeing on the vacuum agree on the dense polynomial orbit.

If $T=0$, then $\|C\Omega\|^2=0$ by translation invariance of the vacuum. Otherwise $Q_0$ is central in the apparatus algebra. The vector $(I-Q_0)\Omega$ is invariant. Averaging the squared norm of C on it shows $C(I-Q_0)\Omega=0$. Therefore $C\Omega=Q_0 C\Omega$ is invariant. But the difference of a vector and its translate is orthogonal to every invariant vector. Again $C\Omega=0$.

The remote polynomial orbit is dense, so locality now gives $C=0$. Thus every B is translation invariant. The [projection splitting argument of 71B](onebit.md) finishes the proof as in [72D](doubleprobe.md). More explicitly, a spectral projection of a bounded self-adjoint B remains weakly local by polynomial approximation and weak limits. Its two complementary moment sequences cannot both charge positive v when any weighted problem is indeterminate. The zero-only part vanishes off the possible $Q_0$ line. Spectral synthesis then gives the asserted form.

## Controls, costs and limits

* **A false shortcut.** For the lognormal completion, let $e_{2,a}$ represent evaluation at a in $H_2$. The map $T p=p(a)e_{2,a}$ from $H_0$ to $H_2$ is bounded and passes the form identity at every real a. At $a=1$ its pair image need not be divisible by v. In fact $e_{2,1}(0)\ne0$. To see this, normalized monomials have Gram matrix $G_{ij}=e^{-2(i-j)^2}$, so $\|G-I\|\le2\sum_{m\ge1}e^{-2m^2}<.28$. The evaluation column at 1 has first entry $e^{-2}$ and remaining norm below $10^{-5}$. Its product with $G^{-1}$ has positive first coordinate by $\|G^{-1}-I\|<.39$. All higher monomials vanish at zero. The case $a=0$ kills every positive power instead. These are controls for individual blocks, not full local apparatus constructions.
* Normalized Gram solves and orthogonal projections agree at degrees 3, 6 and 12. For the same lognormal law, a constant multiplier from weight two to four costs $\exp(8l+10)$ on the lth monomial. The divergent ratio in step 1 is essential.
* A finite comparator uses five equally weighted positive gains and an alternating sign phase on their amplitudes. Test a pair or quartet against a one-direction fit and against the full five-dimensional space. The pair loses .95973 in the restricted comparison and zero in the complete one. The quartet gives .90729 and zero. The code compares an orthogonal projection with the amplitude sum, then simulates two sample sizes with seed 72006. The predeclared binary test above .20 at 500 trials has risks at most $e^{-32.4}$ and $e^{-78.4}$ for true loss zero versus at least .50, allowing .02 bias. Even summing the bounds for both orders keeps them below .001. Independently calibrate the gain amplitudes, phase switches and fitted projection and budget every missed record. The finite example only tests a restricted comparison.
* In a field experiment the residual involves norms, overlaps, arbitrarily large separation and an infimum over a dense family. No finite demonstration of small residuals on a few inputs proves this theorem's hypothesis. No lower bound on a measurable departure from quantum physics follows.

**Decision.** We have replaced the original domain assumption by a different, explicit asymptotic condition. It tolerates the [72C zero flag](largerscale.md) and leaves no other responsive meter in an ambiguous model under that condition. Whether mere product locality supplies recovery is open. The more basic goal of explaining the scale itself or individual irreversible records remains open as well.
