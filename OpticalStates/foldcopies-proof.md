# 43K · When changing a pulse copies the whole experiment

[Guide](foldcopies.md) · [Prior theorems](foldcopies-protocol.md) · [Numerics and test](foldcopies-check.md)

## 1. Ring and comparison

In the [filled spin ring](twodrives-proof.md) write $z=e^{-it}$, removing the common half-step factor. Modes $z^n$ with $n<0$ are occupied. Nonnegative modes form the Hardy space $H^2$ and are empty. Use smooth matrix multiplication loops $U(z)\in SU(2)$ and their normal-ordered current generators. Compare the following preparations with the same physical level spacing $\hbar\omega_0$.

* In the first, use $d$ independent identical copies with the same $U$ in each.
* In the second, use one copy with drive $U(B(z))$, where $B$ is a given smooth unit-modulus map of degree $d>0$. The same $B$ is used for all operations.

The common template $U$ may include a known reduction of the drive amplitude by $1/\sqrt d$ for blank calibration. That factor affects both sides alike. Rescaling the Lie algebra itself would change the bracket normalization.

## 2. Exact criterion from two variance measurements

Let $B=\sum B_n z^n$. For the spin current along a fixed unit internal direction the variance of a real profile $h$ is $V(h)=\tfrac12\sum_{n>0}n|h_n|^2$. Consequently
$$
 4[V(\Re B)+V(\Im B)]=\sum_n |n||B_n|^2
 =d+2\sum_{n<0}|n||B_n|^2 . \tag{1}
$$
The degree is $\sum n|B_n|^2$ by integrating the phase derivative, with positive degree for $B=z^d$. Two calibrated quadratures in the copy model give $d$ on the left. **Equality holds exactly when $B$ is a finite Blaschke product of degree $d$.** Indeed the negative coefficients must vanish. The analytic extension is smooth up to the boundary. Remove its finitely many zeros by the factors $(z-a)/(1-\bar a z)$, $|a|<1$. The nonvanishing quotient and its inverse have boundary modulus one and hence are constant by the maximum principle. The converse is immediate.

This is also a harmonic minimum criterion. With the same normalization as (1), the Dirichlet integral of the harmonic disk filling divided by $2\pi$ equals the middle sum. Its minimum at fixed degree is $d$. These are standard Hardy-space and degree facts. Here they certify when a restricted set of controls admits an exact copy description. They require the degree, current calibration and form of the clock map to be known. Two observations on an arbitrary black box do not certify its dynamics.

## 3. Why this suffices for the whole allowed family

Let $B$ be such a product. Set $K_B=H^2\ominus BH^2$. Multiplication by $B$ is isometric on $H^2$ and $\dim K_B=d$. For a single factor the range comprises functions vanishing at its zero and has codimension one. Induct using $K_{AC}=K_A\oplus A K_C$. Pick an orthonormal basis $e_1,\ldots,e_d$ of $K_B$. By the [two-sided Wold decomposition](foldcopies-protocol.md)
$$
 L^2(S^1)=\bigoplus_{n\in\mathbb Z} B^n K_B,\qquad H^2=\bigoplus_{n\ge0} B^n K_B.
$$
For the second formula iterate the orthogonal splitting. The intersection of the ranges $B^n H^2$ is zero since the order of vanishing at a zero grows without bound. To check the first formula, a vector orthogonal to all the summands is orthogonal to $B^{-m}H^2$ for all $m\ge0$. Its product with $B^m$ belongs to the negative Hardy space for every $m$. Conjugating and removing the common first positive power gives a vector of $H^2$ divisible by every $B^m$, hence zero.

The unitary $z^n\otimes e_j^{\rm copy}\mapsto B^n e_j$ carries the occupied and empty spaces separately into their one-ring counterparts and intertwines multiplication by $z$ with multiplication by $B$. Tensor with the spin space. It therefore intertwines **every** matrix multiplication template with its composition by $B$. In the particle and hole Fock spaces take the ordinary second quantization of the empty-space change of basis and the conjugate of the occupied-space one. This preserves the reference. Centering by that reference matches the normal-ordered generators without a scalar ambiguity. Exponentials of specified generators and their products match, including protocols that keep a consistent phase convention. A loop specified only by its final one-particle matrix can have an undetermined implementer phase. Phase-insensitive overlaps and occupation probabilities are unaffected.

Thus the full singular spectrum of the occupied-to-empty block on the folded ring repeats the template spectrum $d$ times, and the probability of returning to the blank is its $d$th power. All ordered current moments, restricted echo experiments and ray geometries match. Any further operations and measurements must also be intertwined. In particular physical time delays, independent access to a selected copy and fixed-frequency readouts are not part of this assertion.

For $B=z^d$ this is the familiar regrouping into residue classes modulo $d$. It explains the equality in [43J](pulsecurve-check.md) for the entire normalized pulse family, including noncommuting finite rotations.

## 4. A clock that can distinguish the alternatives

Use dimensionless energy $H$ in units of the level spacing, with the sea subtracted. For $B=z^d$, a mode $n$ in copy $j=0,\ldots,d-1$ becomes $dn+j$. Its energy changes from $n+1/2$ to $d(n+1/2)+j+(1-d)/2$. Each copy has zero relative charge, conserved by the specified spin controls. On this sector the last constant cancels and the entire folded energy distribution is obtained by multiplying the copy energy by $d$. This step fixes the external clock. The unitary of §3 does not intertwine these two translation generators at that clock rate.

For general $B(e^{-it})=e^{-i\phi(t)}$, the mean folded energy is instead
$$
 E_B=\frac1{4\pi}\int \|\partial_\theta U(e^{-i\phi(t)})\|_F^2\,\phi'(t)^2dt
 =\frac1{4\pi}\int_0^{2\pi}\|\partial_\theta U(e^{-i\theta})\|_F^2
 \sum_{\phi(t)=\theta\ \mathrm{mod}\ 2\pi}\phi'(t)\,d\theta . \tag{2}
$$
Use [40Y](chargecost-proof.md) and $\phi'>0$ for a finite Blaschke product (a sum of Poisson kernels). Copy energy is $d E_U$. If $B(0)=0$, the pushforward of uniform boundary measure is uniform by the mean-value property applied to the powers of $B$. Hence $\sum 1/\phi'(t)=1$ over each fiber, giving $\sum\phi'(t)\ge d^2$. Then $E_B\ge d^2E_U$. For a nonconstant smooth template equality requires all speeds equal to $d$ on an open set and therefore everywhere by analyticity. Thus only a phase times $z^d$ attains equality. Constant templates give zero energy throughout. Without $B(0)=0$ the argument for the lower bound fails. For $B=A(z^d)$ with a disk automorphism $A$, the speed is $d$ times its nonuniform angular derivative. By concentrating the template derivative near a slow point, even $E_B<dE_U$ is possible if that derivative is below $1/d$ there.

For any degree-$d$ map, a separate uniform-speed nonconstant template yields $E_B\ge d^2 E_U$ by Cauchy–Schwarz on the phase derivative, so a calibrated mean energy can break the family equivalence for $d>1$. High-frequency detail matters physically. A single constant operation or a rescaled clock can hide the distinction.

## 5. A line and a ring

Under a Cayley change of variables the filled Hardy polarization on the line corresponds to the circle polarization with the usual wavefunction Jacobian. The same unitary splitting works for smooth templates extended across the missing point, provided one uses **all** the corresponding folded windows. To retain a compactly supported line pulse it suffices that $B$ sends the missing point to the chosen missing point and the template is identity near that image. The preimage of the template support can split into several intervals. A one-to-one increasing clock change on the compactified line has degree one. Multiple winding needs extra traversals or multiple windows. The line translation generator has no discrete level spacing, so the ring's integer energy test does not transfer directly. The folding equivalence shows how a change of boundary description can hide multiplicity, without any deduction of an extra physical direction.
