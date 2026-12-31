# 43U · Winding, a joint harmonic minimum and dimension

[Guide](turnclass.md) · [Screen](turnclass-protocol.md) · [Checks](turnclass-check.md)

## 1. Data and topology

Let $F:S^{2m-1}\to S^{2D-1}$, $m,D\ge2$, be a $C^1$ controlled vector map between complex unit spheres, globally defined including at zero coordinates. Assume that $F(e^{-is}g)$ stays in the line of $F(g)$ for every $s$. This induces a ray map $f:\mathbb CP^{m-1}\to\mathbb CP^{D-1}$. Distinguish it from a physical phase calibration of $F$. Assume $f$ is nonconstant throughout the rigidity statements.

Write $F(e^{-is}g)=e^{-i\chi_g(s)}F(g)$ with continuous argument starting at zero. Its winding $d=\chi_g(2\pi)/(2\pi)$ is constant by homotopy on the connected input sphere. It is unchanged by multiplying $F$ by any continuous scalar phase on the sphere, since each fiber circle contracts in the full input sphere. Equivalently $d$ is the integer by which $f$ acts on $\pi_2$ with the usual Hopf generators. Indeed for each Hopf fibration the connecting homomorphism $\pi_2(\mathbb CP^{n-1})\to\pi_1(S^1)$ is an isomorphism since both $\pi_2(S^{2n-1})$ and $\pi_1(S^{2n-1})$ vanish. Naturality for the fiber-preserving map $F$ gives the asserted multiplication. This uses no equivariance beyond mapping fibers to fibers. See the [circle-bundle literature](turnclass-protocol.md).

If $D=m$ and $f$ is injective, its image is open by invariance of domain and closed by compactness. It is therefore a homeomorphism onto the connected target, and $d=\pm1$. This statement is topological and does not imply any cost equality. Conjugation reverses the sign. A continuous nonconstant $f$ can also have degree zero if injectivity is lost, for instance the line of $(1,|g_1|^2)$.

## 2. The common lower bound

Use $\Psi_{U,a}(t)=F(U\,\mathrm{diag}(e^{-it_j})a)$ and the joint signed Fourier label $K$ of [43R](oneport-proof.md). For every fixed input and mixer, Parseval and the common circle integral give
$$
 \sum_k \Big(\sum_j k_j\Big)p_k
 =\int_{\mathbb T^m} i\langle\Psi,\sum_j\partial_{t_j}\Psi\rangle\,dt=d,\qquad
 C(U,a)=\mathbb E\sum_j|K_j|\ \ge |d|. \tag{1}
$$
Measures are normalized. To obtain the first identity one can first average the integrand along the simultaneous shift $t\mapsto t+s\mathbf 1$. Its mean there is the winding for that starting vector. The cost is the sum of the disk energies in [43P §3](phasebill-proof.md) averaged over other angles. It is dimensionless. This calculation gives a **mean** rather than a fixed total in each trial.

Reverse the orientation by conjugating the target when necessary, and take $d\ge0$. Write $\mathcal C$ for the mean over uniform sphere inputs and a chosen distribution of bases. Then
$$
 \epsilon=(\mathcal C-d)/2=\mathbb E\sum_j(-K_j)_+ .
$$
At equality every selected basis has only nonnegative labels almost surely. Even for continuous groups, the integral conclusions below suffice. Full support and continuity extend any resulting identity of maps to all inputs. With $d=0$ and $\mathcal C=0$ every measured harmonic is zero except the constant. For all bases this forces a constant map, also proved in §4.

## 3. One winding, including stability

Take $d=1$. Use either all Haar bases as in [43R](oneport-proof.md) or the two equal-probability bases $I,H$ for $m=2$ as in [43S](twomix-proof.md). Define
$$
 Z(g)=\int_0^{2\pi}F(e^{-is}g)\frac{ds}{2\pi},\qquad
 R=\int F(g)F(g)^\dagger dg,\qquad \sigma=1-\lambda_{\max}(R).
$$
The line condition gives $Z(g)\in\mathbb C F(g)$. The ray spread $\sigma$ is positive because the map of rays is continuous and nonconstant. Let $\gamma=m/(m+1)$ for Haar bases and $\gamma=1/4$ for the two fixed bases. Then
$$
 \mathbb E\|Z\|^2\le\frac{\epsilon}{\gamma\sigma},
 \qquad B=\Pr(K\notin\{e_j\})\le \epsilon(3+2/(\gamma\sigma)). \tag{2}
$$

Here is the argument. $Z$ contains exactly the harmonics with total label zero. Any of these except $k=0$ has at least one negative index. Hence the mean squared distance from $Z$ to its projection onto the functions invariant under all dials in the selected basis is at most $\epsilon$. At zero excess $Z$ is invariant under the two tori for two inputs, or all tori in general, so it is constant. A constant vector lying in all the different output lines must vanish.

For the quantitative version the averaged projection on the nonconstant part of $Z$ has success fraction at most $1-\gamma$. For Haar bases only the sphere harmonics $\mathcal H_{q,q}$ occur. With $D_j=\binom{m+j-1}{j}$ the zero weight in this space has multiplicity $D_q-D_{q-1}$ from the equal-exponent monomials, and total dimension $D_q^2-D_{q-1}^2$ by [43R §3](oneport-proof.md). Averaging projections on each irreducible sector gives their dimension ratio $1/(D_q+D_{q-1})\le1/(m+1)$ for $q\ge1$. For two fixed bases the spin polynomial has degree $2q$, with only the central monomial $x^qy^q$ retained. Its central coefficient after the balanced mixer is zero for odd $q$ and has magnitude $2^{-q}\binom{q}{q/2}\le1/2$ for even $q\ge2$. The two-projection argument of 43S gives mean success at most $3/4$.

Consequently $\gamma(\int\|Z\|^2-\|\int Z\|^2)\le\epsilon$. By Cauchy–Schwarz applied along any constant unit vector and $Z(g)\in\mathbb C F(g)$ one has $\|\int Z\|^2\le(1-\sigma)\int\|Z\|^2$. This proves the first estimate. For the second, simply counting excess absolute cost and zero labels fails at $-e_j$. Both single signs have the same absolute cost. The valid pointwise bound is
$$
 1_{\{k\notin\{e_j\}\}}\le\sum_j|k_j|-1+2\,1_{\{k=0\}}+1_{\{k\in\{-e_j\}\}} .
$$
The zero-label probability is at most $\int\|Z\|^2$ and negative single shifts have probability at most $\epsilon$. Taking expectations proves (2).
The squared distance $\eta$ from complex linearity is thus at most $(1+2/m)B$ for random bases or $4B$ for the two fixed ones by 43R and 43S. The bound can be loose or vacuous, especially for rays close to a single line. At equality $\epsilon=0$ the map is exactly a linear isometry, so the global phase advances at the input rate. If the original winding was negative we obtain a conjugate-linear isometry with negative label convention instead.

## 4. Any winding at exact equality in all bases

**Claim.** For a nonconstant ray map and finite output dimension, $\mathcal C=|d|$ averaged over Haar bases and inputs is possible exactly for
$$
 F(g)=Vg^{\otimes d}\quad(d>0)
$$
with $V$ a complex linear isometry on the symmetric tensor space, or the conjugate version with $|d|$ in place of $d$ for negative winding. Therefore
$$
 D\ge\binom{m+|d|-1}{|d|}.
$$
In particular $m\le D<m(m+1)/2$ forces $|d|=1$ at equality. The orientation is still undetermined by the unsigned cost. This is an equality classification. It does not assert attainment of the lower bound in every fixed winding class.

**Proof.** Assume $d\ge0$ after conjugation. Equality forbids every negative coordinate in any Fourier index with positive averaged weight. In each irreducible sphere space $\mathcal H_{p,q}$ with $q>0$, the harmonic polynomial $g_1^p\bar g_2^q$ has a negative label. By Schur averaging the projector onto weights with a negative coordinate has strictly positive scalar average on that space. The only surviving sectors have $q=0$. In particular $F$ has homogeneous holomorphic components $P_l(g)$ of degree $l\ge0$ and no negative common frequencies. For each $l$ the fiber Fourier coefficient equals the polynomial everywhere by continuity, even though the harmonic expansion was first in $L^2$. These polynomial vectors are all collinear at each $g$ by the ray assumption. If $d=0$, (1) leaves only the constant sector, which was excluded.

For clarity, the remaining argument shows why a nonuniform analytic circle map cannot supply an extra winding. Take the first nonzero polynomial vector $P_s$. Divide its components by their greatest common homogeneous polynomial factor to obtain a primitive homogeneous vector $A$ of degree $r$, with no nonconstant common divisor. For every $l$, $P_l\wedge A=0$ as a polynomial identity. Indeed the corresponding identity with $P_s$ holds on the sphere, hence everywhere by homogeneity, and the common scalar factor can be canceled. Thus $P_l=A h_l$ with a scalar polynomial $h_l$ of degree $l-r$ whenever $P_l\ne0$. To justify this, the ratio is first rational by comparing a nonzero component. A denominator in reduced form would divide every component of $A$ in the unique factorization domain of polynomials. This proves polynomial divisibility.

At no point of the sphere can $A$ vanish. Otherwise every Fourier coefficient on that fiber would vanish, contradicting the unit norm. Thus
$$
 h(g)=\langle A(g),F(g)\rangle/\|A(g)\|^2
$$
is continuous and nowhere zero, with $F=Ah$ by fiber Fourier uniqueness. Along every circle its frequencies are nonnegative since each nonzero $P_l$ has $l\ge r$. Its modulus $1/\|A(g)\|$ is constant along that circle. Its winding is zero because the scalar function extends without zeros over the whole sphere, whose fundamental group is trivial. With the same Parseval identity as (1) on the circle after normalizing by its modulus, the only remaining harmonic is zero. It follows that $P_r=F$ everywhere, and $d=r$.

Finally write $P_r(g)=V g^{\otimes r}$ as in the [homogeneous polynomial convention](turnclass-protocol.md). Its squared norm equals $\|g\|^{2r}$ by homogeneity. Comparing the independent monomials $g^\alpha\bar g^\beta$ in normalized symmetric coordinates gives $V^\dagger V=I$. Conversely every such isometry has unit norm on the sphere and nonnegative labels summing to $d$ in every basis, hence equality. This proof needs no regularity theorem about holomorphic maps between balls.

At degree $d>0$ the ideal labels have probabilities
$$
 \Pr(K=k)=\frac{d!}{\prod_j k_j!}\prod_j |a_j|^{2k_j},
 \qquad k_j\ge0,\quad \sum_j k_j=d
$$
by expansion into orthogonal symmetric monomials. This is the standard fixed-total multinomial law for a coherently prepared tensor power. The map acts on known controls. It is not a physical instruction for cloning unknown input states.

## 5. What the alternatives remove

The phase-equivalence hypothesis matters. For example $(1,g_1,g_2)/\sqrt2$ has nonnegative harmonics and no cancellation between signed labels. The common phase changes the ray, the mean total is $1/2$ and a blank occurs with probability $1/2$. Conversely, if one allows any constant ray map the least cost is zero. Requiring distinct physical preparations prevents this collapse. The number $D$ counts all coherent output modes in the vector description, including those unobserved by the apparatus. Limiting the number of visible outcomes cannot justify a bound on $D$.

In this result $d$ is a topological integer of a **prescribed family of preparations**. No equation for relaxation to the minimum, dimensionful action spacing, individual irreversible record or independent origin of the quantum probability rule is supplied.
