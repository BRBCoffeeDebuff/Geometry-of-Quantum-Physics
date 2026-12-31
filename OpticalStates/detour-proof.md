# 41O · A sharp time bound from a forbidden matrix element

[Physical picture](detour.md) · [Prior work](detour-protocol.md) · [Tests](detour-check.md)

## Statement

Use the 20-dimensional three-particle sector of six complex orthogonal fermion orbitals, no ancilla. The lower triple is full in $R$. Write $E_i=p_i^\dagger h_i$ for the three matched promotions to the upper triple and $W=(E_1+E_2+E_3)R/\sqrt3$. Start at any normalized Slater determinant $D$. Permit arbitrary integrable time-dependent number-preserving one- and two-body Hamiltonians, including excursions outside the one-particle-per-pair encoding. The cost is

$$
 T=\int\frac{\lambda_{\max}(H(t))-\lambda_{\min}(H(t))}{2\hbar}\,dt
$$

on the full sector. Then the minimum cost to reach the ray of $W$ is

$$
 U=\arccos(1/\sqrt3)=0.9553166181\ldots
$$

Starting with the familiar closest determinant with equal partial rotations instead requires at least $1.16357$. The latter lower bound is not claimed optimal. Integrated energy uncertainty is a different constraint. Only the initial choice and an irrelevant scalar phase are free here.

## 1. Extra overlap has a price

Let $\bar D$ denote the determinant of the orthogonal complement of the occupied three-plane, defined up to phase. For $A=|\langle D|W\rangle|$ and $B=|\langle\bar D|W\rangle|$ we have

$$
 A^2-B^2\le1/3.
$$

For a dense open set of starts choose occupied columns in graph form $\binom I Z$ in lower then upper order. The squared norm of their exterior product is

$$
 L=\det(I+Z^\dagger Z)=1+\|Z\|_F^2+\|\wedge^2 Z\|_F^2+|\det Z|^2.
$$

This is the sum of squared minors. Expanding with one upper gives $3LA^2=|\mathrm{tr}Z|^2$. The complementary columns $\binom{-Z^\dagger} I$ have the same squared norm. Keeping two lowers gives $3LB^2=|e_2(Z)|^2$ where $e_2$ is the sum of principal two-row minors. Each matched promotion replaces the lower in its original determinant slot, so the signs of those three principal minors agree. Newton's identity and elementary inequalities give

$$
 |\mathrm{tr}Z|^2=|\mathrm{tr}(Z^2)+2e_2(Z)|
 \le \|Z\|_F^2+2|e_2(Z)|
 \le \|Z\|_F^2+1+|e_2(Z)|^2
 \le L+|e_2(Z)|^2 .
$$

The first inequality uses $|\sum Z_{ij}Z_{ji}|\le\sum |Z_{ij}|^2$. Continuity gives the missing starts, including the exact one-swap case. The argument allows complex orbitals and arbitrary rotations between pairs.

## 2. The cost of reaching the complement

Subtract the spectral midpoint and use accumulated cost $s$ as the clock. Intervals of zero width give just a phase. Then $i\psi'=K(s)\psi$ with $\|K\|\le1$. Write

$$
 a=|\langle D|\psi\rangle|,\qquad b=|\langle\bar D|\psi\rangle|,\qquad d=\arccos a .
$$

The [Slater–Condon rule](detour-protocol.md) gives $\langle D|K|\bar D\rangle=0$ at every instant in this **fixed** basis. Indeed each monomial can remove at most two of the three occupied orbitals. The two diagonal matrix elements change only phases. Both modulus derivatives therefore come from projecting $K$ applied to the remaining component of norm $\sqrt{1-a^2-b^2}$ onto these two directions. Consequently

$$
 (a')^2+(b')^2\le1-a^2-b^2 .
$$

This is the elementary speed constraint behind the [three-level control geometry](detour-protocol.md). It is a relaxation, so extra restrictions on intermediate states cannot invalidate the lower bound. The ray angle $d$ is Lipschitz with speed at most one by the ordinary projective speed bound, or by integrating $|a'|\le\sqrt{1-a^2}$. Thus $d(s)\le s$. For $0<T<\pi/2$,

$$
 |b'|\le\sin d\,\sqrt{1-(d')^2}\le\sin s\,\sqrt{1-(d')^2}.
$$

These inequalities hold almost everywhere, including zero sets by absolute continuity. Cauchy–Schwarz twice, using $d(0)=b(0)=0$, now gives

$$
 b(T)^2\le I(T)\left(T-\frac{d(T)^2}{T}\right),\qquad
 I(T)=\int_0^T\sin^2s\,ds=\frac T2-\frac{\sin(2T)}4 .
$$

In particular $T^2\ge d(T)^2+K_T b(T)^2$ where $K_T=T/I(T)$. For $T\le U<1$ this coefficient is greater than three since $I(T)<T^3/3$.

## 3. Combine the two inequalities

Suppose an exact preparation costs $T\le U$. Set $f(x)=(\arccos\sqrt x)^2$. For $x\ge1/3$ the magnitude of its derivative is at most $3U/\sqrt2<3$. Indeed $|f'(x)|=2d/\sin(2d)$ with $d=\arccos\sqrt x$, increasing with $d$ by the sine-over-argument inequality. For $x<1/3$ the value of $f$ is already larger than $U^2$. Part 1 therefore gives

$$
 d(T)^2=f(A^2)\ge U^2-(3U/\sqrt2) B^2.
$$

Part 2 gives $T^2\ge U^2+(K_T-3U/\sqrt2)B^2$. Hence $T\ge U$ with equality possible only for $B=0$ and $A^2=1/3$. The zero-cost case is excluded by the overlap bound or the known maximum $4/9$.

## 4. Attainment

Start at $D=E_1R$ and put $V=(E_2+E_3)R/\sqrt2$. Use the dimensionless Hermitian generator

$$
 K=\frac i{\sqrt2}\big[(E_2+E_3)E_1^\dagger-E_1(E_2^\dagger+E_3^\dagger)\big].
$$

These are two-body terms. On one promotion it couples $D$ to $V$ with $KD=iV$ and $KV=-iD$. On two promotions it gives the reversed star with the same eigenvalues $0,\pm1$. On zero or three promotions it vanishes. Any three-particle sector with an empty pair has a double and only one single, so all the exchange terms vanish there too. The spectral half-width is exactly one. Evolution is $D\cos s+V\sin s$ and reaches $W$ at $U$.

## 5. What breaks the closest route?

Take the equal partial rotation of [Zhang and Mauser](detour-protocol.md), occupied columns $\sqrt{2/3}\,h_i+\sqrt{1/3}\,p_i$ in orbital notation. Direct expansion gives $A=2/3$ and $B=\sqrt2/3$. The same moduli hold for any closest determinant by the equality conditions for the three equal singular angles and aligned phases in the prior overlap bound. Equivalently, equality in $|\mathrm{tr}K|\le\sum u_i$ of [41M](six-proof.md) at the interior optimum requires the two singular frames to agree up to a common phase. The scalar maximum of $\sum u_i$ is attained only when all three tangents equal $1/\sqrt2$. On the boundary the sum is at most one. In the interior stationarity in $x_i=\tan\theta_i$ requires $x_i+1/x_i=\sum_jx_j$ for every $i$. A mixture of two reciprocal roots cannot satisfy this for three positive terms.

By Part 2, $T^2\ge(\arccos(2/3))^2+2K_T/9$, giving the stated lower bound by the unique root below $\pi/2$. Here $K_T$ decreases because $I(T)/T$ averages an increasing function. An unrestricted direct rotation to the normalized orthogonal component of $W$ attains $\arccos(2/3)=.84106867\ldots$ but has a nonzero matrix element to $\bar D$. It violates the pairwise premise.

The result concerns a controlled sector with a chosen input and a specified Hamiltonian budget. It does not assert a universal delay for an electron source, quantum collapse, a derivation of $\hbar$ or a geometric path in physical time.
