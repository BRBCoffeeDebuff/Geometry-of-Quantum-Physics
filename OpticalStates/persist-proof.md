# 40K · Persistent contrast and the sharp continuum bound

[Reader](persist.md) · [Screen](persist-protocol.md) · [Numerical and measurement details](persist-check.md)

## 1. Keep the source fixed

Use [40J](wait-proof.md) with independent uniform waits on $[0,S]$, fixed channel $\Phi$, self-adjoint frequency generator $H$, reference $\Omega>0$ and $2n$ copies. Define

$$
A=\Phi(|1\rangle\langle0|),\quad
B_S=\frac1S\int_0^S e^{i\Omega s}U_s A U_s^\dagger\,ds,\quad
W_n(S)=2P(+)-1=\|B_S^n\|_2^2,
\qquad U_s=e^{-isH}.
$$

Subscripts on norms indicate Schatten classes. Write $P_x$ for the eigenspace projection at frequency $x$ (zero if absent). Then
$$
B_S\longrightarrow C=\sum_x P_{x+\Omega} A P_x
\quad\text{in Hilbert–Schmidt norm},\qquad
W_n(S)\longrightarrow\|C^n\|_2^2.
$$

This is the mean ergodic projection. In the spectral kernel the factor is the average of $e^{-is(x-y-\Omega)}$, bounded by one and converging to the indicator of $x-y=\Omega$. Integrate against the squared kernel norm and apply dominated convergence. The product control measure of this line outside pairs of atoms vanishes by Fubini, including for singular continuous measures. Only countably many atoms can enter on a separable space. Products converge by telescoping and uniform operator-norm bounds.

The limit is positive **exactly when** at least one product
$$
P_{x+n\Omega}A P_{x+(n-1)\Omega} A\cdots A P_x
$$
is nonzero. Distinct starting frequencies give orthogonal blocks. Thus a nonzero limiting signal forces point levels, including a working connection through every intermediate space. A ladder may be present with zero response, even with individually nonzero links into mutually orthogonal parts of a degenerate intermediate space.

No universal decay rate holds without further control. In the [continuous replacement](wait-proof.md#4-how-a-continuum-passes) any chosen finite window is fooled by sufficiently narrow bands. Even a single continuous model can decay as slowly along a subsequence as needed relative to any proposed positive rate tending to zero. Mix disjoint labeled copies with weights $2^{-j}$ for $j\ge1$. Choose increasing $S_j$ so the rate is below $2^{-4nj}$ there. Choose each width so copy $j$ retains at least half the fixed positive target contrast at $S_j$. Its contribution alone is at least a positive constant times $2^{-2nj}$. This fixed direct sum has no eigenvalues and still converges to zero.

## 2. A finite bound from two ordinary inputs

Let $\rho_i=\Phi(|i\rangle\langle i|)$ and $R_i=S^{-1}\int_0^S U_s\rho_i U_s^\dagger\,ds$. If $\|R_i\|\le r_i$ then

$$
\boxed{\quad W_n(S)\le(r_0r_1)^{n-1/2}.\quad}
$$

Indeed the averaged two-by-two block with diagonal $R_0,R_1$ and lower off-diagonal $B_S$ is positive by complete positivity followed by unitary conjugation and averaging. Compressing onto any pair of unit vectors gives $\|B_S\|\le\sqrt{r_0r_1}$. Also $\|B_S\|_1\le1$ by averaging and trace-norm contractivity. Consequently
$$
\|B_S^n\|_2^2\le\|B_S\|^{2n-2}\|B_S\|_2^2
\le\|B_S\|^{2n-1}\|B_S\|_1 .
$$

**Density.** Suppose each scalar spectral probability $\operatorname{Tr}\rho_i P(dx)$ has a Lebesgue density bounded by $D_i$. Then $r_i=\min(1,2\pi D_i/S)$ suffices. For a pure component $f$ and any unit $v$, the integral of $|\langle v,U_s f\rangle|^2$ over the whole time axis equals $2\pi\int |\langle v(x),f(x)\rangle|^2 dx$ by Plancherel. Each positive-weight pure component is absolutely continuous since the mixture is. Sum with mixture weights and apply fiberwise Cauchy–Schwarz to obtain at most $2\pi D_i$. Restrict to the interval and divide by $S$. Here $D_i$ has units of time for angular frequency, so $L=2\pi D$ is a time scale. A histogram over finitely many bins alone cannot certify this density cap.

**A translating gate.** Let an effect $0\le E\le I$ satisfy
$$
\frac1S\int_0^S U_s E U_s^\dagger ds\ \le pI .
$$
For a gate over a time interval of length $L$ from a translation-covariant time observable, $p=\min(1,L/S)$ works by integrating the translated indicators. A normalized translation observable is an extra premise on the traveling sector. A stationary bound mode need not admit one. Only the displayed operator bound on the tested space is needed.

If $\operatorname{Tr}(\rho_i E)=1-e_i$, take
$$
r_i=\left(\sqrt{(1-e_i)p}+\sqrt{e_i(1-p)}\right)^2
\quad\text{when }p\le1-e_i,
$$
and one otherwise. For a unit vector $v$ put $u=U_s^\dagger v$, $y=\langle u,E u\rangle$. Resolve $u=Eu+(I-E)u$. The norm $\|\sqrt{\rho_i}Eu\|$ is at most $\|\sqrt{\rho_i}\sqrt E\|_2\|\sqrt E u\|=\sqrt{(1-e_i)y}$, with the complementary term bounded similarly. Apply the triangle inequality in the space of square-integrable vector functions of $s$ with normalized measure. This gives the sum of square roots with $y$ replaced by its mean, which is at most $p$. The expression increases up to $1-e_i$. Geometrically it is the dot product of two unit vectors of square-root probabilities. An upper bound on leakage suffices on this increasing-error branch.

For perfect support the two arguments give the same power. A strictly compact time envelope is a useful two-sided model. A literal one-photon wavefunction with positive frequency cannot also have compact time support, since its Fourier transform would be entire and vanish on an open half-line. The gate with leakage avoids that restriction.

## 3. Sharpness even with orthogonal input images

Fix $D>0$, $\Omega>0$ and $n$. Over channels and output generators with both basis densities bounded by $D$,
$$
\lim_{S\to\infty}\ \sup\frac{W_n(S)}{(2\pi D/S)^{2n-1}}=1 .
$$
No fixed overall bandwidth or bound on the number of bands is imposed. This is a statement about the density bound, with no sharpness claim for the imperfect gate.

Choose $m>n$ large enough that $b=1/(mD)<\Omega$. Take $m$ frequency bands of width $b$ spaced by $\Omega$, with a common offset to keep frequencies positive. In each band use the same flat normalized vector. Map the input states isometrically to their equal superpositions with respective phases $1$ and $e^{2\pi i j/m}$ on band $0\le j<m$. Their overlap vanishes and both densities equal $D$ on the union. The transformation is a physical isometry in the channel model, with no imposed energy constraint on preparation.

The exactly aligned blocks $j\to j+1$ of $B_S$ form a shift with phase factors, each block $R/m$ up to phase. Here $R$ is the time-averaged state of one flat band. All other blocks have detuning at least $\Omega-b$, hence their combined Hilbert–Schmidt norm is $O_m(S^{-1})$ by the uniform window transform. The full and aligned parts each have operator norm $O_m(S^{-1})$ by the density bound. Their $n$th powers therefore differ by $O_m(S^{-n})$ in Hilbert–Schmidt norm.

Let $q=bS/(2\pi)$. The positive contraction $P=qR$ has trace $q$. Its squared trace moment satisfies
$$
\operatorname{Tr}P^2/q
=\int_{-q}^{q}(1-|u|/q)\left(\frac{\sin\pi u}{\pi u}\right)^2 du\ \longrightarrow 1 .
$$
This follows by integrating the squared kernel, then using the normalized sinc integral. As $0\le z-z^{2n}\le(2n-1)(z-z^2)$ on $[0,1]$, $\operatorname{Tr}R^{2n}\sim q^{1-2n}$. The aligned contribution is $(m-n)m^{-2n}\operatorname{Tr}R^{2n}$. Its square root has order $S^{1/2-n}$, larger than the discarded error. Dividing the full contrast by the bound thus gives $1-n/m$ in the limit at fixed $m$. Taking $m$ arbitrarily large proves sharpness. This order of limits matters.

## 4. What would a permanent reading establish?

A positive limit forces a point component in the generator of the **measured outgoing system** under isolated evolution. It need not be a component of the incoming light. A stationary memory can supply the whole response. In particular the tensor product of an ideal frequency ladder with an unobserved traveling coordinate can lose contrast when that coordinate is included in the permutation. Tracing it out before comparison changes the tested generator and can preserve the contrast. The result alone fixes neither a physical energy scale nor the amount of an individual detector deposit.
