# 42Z · A single short-distance condition for one chiral field

[Guide](shortcomm.md) · [Prior theorems and scope](shortcomm-protocol.md) · [Checks](shortcomm-check.md)

## 1. Statement

Let $J$ be a Hermitian bosonic field on a real line. Assume a positive Hilbert space, a common invariant Wightman polynomial domain, tempered vacuum distributions of all orders, and translation covariance $U(a)J(t)U(a)^*=J(t+a)$ with $U(a)=e^{iaP}$ and $P\ge0$. Restrict to the cyclic space generated from the invariant unit vector $\Omega$. Assume $\ker P=\mathbb C\Omega$ there. Subtract the constant mean of $J$. Require **operator locality on the line** for every pair of smooth disjoint compact tests on this domain. These are substantial field-theoretic premises. Spacelike commutation alone in a general time-dependent apparatus does not give them.

For some nonzero real $f\in C_c^\infty$ and some sequence $r\downarrow0$ require
$$
 r\big\|[J(D_r f),J(D_r f')]\Omega\big\|\ \longrightarrow0,
 \qquad D_r f(t)=f(t/r).
 \tag{1}
$$
The derivative is taken **before** shrinking. Fix a time unit so $r$ is a dimensionless ratio. This is a bound on a vector norm given by four-point distributions. An ordinary commutator expectation bound cannot be substituted in the proof.

**Conclusion.** For a constant $\gamma\ge0$, on the polynomial domain,
$$
 [J(g),J(h)]=2i\gamma\int g h'\,I,\qquad
 \langle J(g)J(h)\rangle
 =\gamma\int_0^\infty\widehat g(p)\widehat h(-p)\,\frac{p\,dp}{\pi}
 \tag{2}
$$
for real tests, with $\widehat g(p)=\int e^{-ipt}g(t)\,dt$. Every ordered vacuum correlation is given by Wick pairings of (2). In particular a real smeared reading has variance $\gamma A(g)$ for the [harmonic minimum](../ActionScale/boundary-proof.md), and its vacuum law is Gaussian. The identically zero centered field is allowed.

A unitary implementing $J(h)\mapsto J(D_bh)$ for one $b>1$ while preserving the vacuum suffices for (1) by iteration of its inverse. Even invariance of this one squared norm under iterative shrinking suffices. No conformal covariance, field expansion in primary operators, passive filtering law, auxiliary stochastic law or initial commutator formula is used. Compare the stronger setting of [Kukhtina and Rehren](shortcomm-protocol.md). The conclusion for a conformal current is familiar.

## 2. Shrinking one pair sees every possible odd derivative

Put $u=(x+y)/2$, $s=x-y$. The Hilbert-valued tempered distribution
$$
 C(u,s)=\frac1i [J(u+s/2),J(u-s/2)]\Omega
$$
is well defined by the four-point continuity estimate on tensor test functions and the Schwartz kernel theorem. Equivalently the norm squared of a product smeared in both variables is a pairing of its tensor square with a tempered four-point distribution, which gives the extension by completion. Locality confines $C$ to $s=0$ and exchange makes it odd in $s$. Hence
$$
 C(u,s)=\sum_{j\ {\rm odd},\,1\le j\le N} A_j(u)\delta^{(j)}(s)
 \tag{3}
$$
with finitely many Hilbert-valued tempered coefficients. For clarity, a fixed finite-order tempered bound on $C$ works for all scalar projections. Subtract the Taylor jet of a test in $s$ at zero, multiplied by a cutoff equal to one near zero. The remainder paired with $C$ vanishes by inserting a shrinking cutoff, since it vanishes through the order in that bound. Applying $C$ to each retained power times the cutoff defines the coefficients, independently of the cutoff. Translation acts on each $A_j$ by $U$.

For the tests in (1), the vector in (3) gives
$$
 \sum_j r^{-j} A_j(D_r B_j),\quad
 B_j(u)=(-1)^j\partial_s^j[f(u+s/2)f'(u-s/2)]_{s=0}.
$$
Crucially $\int B_j=(-1)^j\int f^{(j)} f'\ne0$ for every odd $j$. Change variables in the integral before differentiation so the shifted product is $f(v+s)f'(v)$. Integration by parts gives, up to sign, $\|f^{((j+1)/2)}\|_2^2$.

Project to $0\le P\le R$ by $E_R$. On this range each translation-covariant vector distribution has the form
$$
 E_R A_j(h)=\widehat h(-P)\,v_{j,R}.
$$
Indeed multiply the projected distribution by $e^{-iuP}$ on this bounded range. The result is translation invariant and hence a constant vector distribution. The projection vectors agree under restriction. Thus $E_R A_j(D_rB_j)/r\to(\int B_j)v_{j,R}$ in norm. For the largest odd $j\ge3$ in (3), multiply the projected test by $r^{j-1}$. All lower terms vanish in the limit, and (1) forces its left side to vanish as well. Hence $v_{j,R}=0$ for every $R$. Descend until only $A_1$ remains. This argument handles cancellations between coefficients without assigning them scaling dimensions.

## 3. The remaining coefficient cannot fluctuate

Set $A_1=B$. Write $B(h)$ for a **vector**. No operator field for $B$ is postulated. Its two-point kernel is of positive type, with a positive tempered measure $\nu$ on $[0,\infty)$,
$$
 \langle B(g),B(h)\rangle=\int\widehat g(p)\widehat h(-p)\,d\nu(p)
$$
for real $g,h$. This follows from the projected formula or the spectral representation of a stationary positive distribution. The latter is tempered by the continuity of $B$.

For disjoint supports the inner product is real. To see this, extract the coefficient by smearing $C$ with $-g(u)s\chi(s)$, where $\chi$ is real, even, equal to one near zero and supported in a sufficiently small neighborhood of zero. Both positions are then confined to the same neighborhood of the support of $g$. The smearing is approximable by sums of real product tests in that neighborhood. The operators $[J(a),J(b)]/i$ in those sums are symmetric on the domain. Use disjoint neighborhoods for $g,h$. All cross factors commute, so the inner products are real, also in the vector limit. This establishes locality of the two-point kernel of $B$ without multiplying distributions at the same point.

Consequently the difference of this kernel and its reversal is an odd distribution supported at zero. Its transform is an odd polynomial. On strictly positive frequencies the reflected measure vanishes, so $\nu$ there has a nonnegative polynomial density $p_*(p)$ obtained by restriction of an odd polynomial, with constants absorbed. A nonzero such density grows at least linearly for large positive $p$. The norm in (1) is now exactly
$$
 \left\|r^{-1}B(D_rB_1)\right\|^2
 =\int_0^\infty|\widehat B_1(-rp)|^2\,d\nu(p)
 \tag{4}
$$
when squared. Here $B_1$ is the real test from §2 and the integral includes any atom at zero. Its transform is bounded away from zero near zero. A nonzero polynomial part therefore gives a lower bound of order $r^{-2}$ on (4) by integrating up to a fixed small constant times $1/r$. This contradicts (1).

Only an atom at zero can remain. Uniqueness of the invariant vector implies $B(h)=c(\int h)\Omega$ with $c$ real by symmetry. Pairing the derivative in (3) with $g(x)h(y)$ gives $\int g h'$ with a positive sign. Thus the commutator on the vacuum equals $ic\int gh'\,\Omega$.

## 4. Why the identity holds on the whole cyclic domain

Use the local separating argument. For any open interval $I$ vectors formed by polynomials supported in $I$ are dense. Here is the translation-line proof. If a vector annihilates all these matrix elements, take a product of tests with supports inside $I$ and independently translate their positions by $a_1,a_1+a_2,\ldots,a_1+\cdots+a_k$. Its matrix element is zero for small independent increments. For any one increment the corresponding translation is between two fixed products. With vacuum-polynomial bra vectors the spectral support in that variable lies on the positive half-line by $P\ge0$, moving the preceding product to the bra. Approximate an arbitrary bra by polynomial vectors. The resulting matrix elements converge as tempered distributions by norm continuity of the translated product on the vacuum with polynomial growth, so the spectral support persists. The function is continuous and polynomially bounded for each fixed choice of other increments.

A distribution with one-sided frequency support vanishing on an open interval is zero, by analytic continuation of its half-plane boundary value across that interval with the zero function on the other side. Apply successively to each increment. All translates now give zero. Partitions of unity into small supports and cyclicity give density. This is the familiar [Reeh–Schlieder argument](shortcomm-protocol.md).

Subtract the scalar commutator just found. The difference kills $\Omega$ and commutes on the domain with every polynomial in a disjoint interval, so kills a dense set. Its adjoint is defined on the polynomial domain by the reversed products. Taking inner products gives vanishing on the entire domain. This proves the first identity in (2) with $c=2\gamma$. The second follows by positive frequency support and centering, since the commutator determines the positive part of the two-point function and there is no centered zero atom. Positivity gives $\gamma\ge0$.

## 5. Ordered moments and scope

Induct on the order. Subtract the Wick expression from the ordered distribution. Exchanging adjacent fields in the true expression contributes the scalar commutator times a lower moment. The identical difference occurs in the Wick expression by induction. The remainder is fully symmetric. Smear all entries except a common translation of the first pulse. Placing it leftmost and rightmost gives opposite spectral half-lines. Both expressions are Fourier transforms of finite measures in that translation, using smeared polynomial vectors for the true moment and products of two-point functions for Wick. Thus the difference can only be a constant. Its zero-frequency projection vanishes by the unique vacuum and centering of the first field. This proves Wick factorization without an assumption that moments have an ordinary density.

The moment formula gives an isometry of the polynomial space to the algebraic vacuum representation of the ordinary free current, by equality of all Gram matrices. The image is spanned by finite Wick products with one-particle test vectors, dense in their symmetric Fock space. Each smeared real field there has a dense invariant domain of finite-particle analytic vectors and is essentially self-adjoint. Equivalently the single-reading Gaussian moments determine a unique law. No choice of probabilities for measurements of other, unspecified systems has been derived.

## 6. Counterexamples to shortcuts

* In a direct sum of two free currents with strengths .1 and 1.9 take the equally weighted vacuum superposition and the block diagonal field. Centering, positivity, locality, (1) and dimension-one covariance survive. The variance matches strength one, the fourth moment at unit cost is $3(.1^2+1.9^2)/2=5.43$. Both invariant directions occur in the cyclic space, since the commutator on the vacuum distinguishes them.
* For a unit free current $j$ take $J={:}j^2{:}$ with vacuum Wick subtraction. It is local with unique invariant vacuum in the generated sector. Its two-point function is twice the square of the current boundary value, with positive spectral weight proportional to $p^3$. Its three-point function at separated points is $8W_{12}W_{13}W_{23}$, generically nonzero. Its commutator expectation on the chosen pair alone grows as $r^{-2}$ by the third delta derivative and $\int f''' f'\ne0$. This violates (1).
* A two-level system with positive gap, unique ground state and a transverse Pauli observable under time translation has bounded short smears but lacks disjoint-support commutation. A nonzero real smear in the equatorial plane has two spectral values. Conversely a classical random field acting by multiplication has commuting observables. The [paired model](chords-proof.md) has mixing, yet its translation generator on classical random variables has both frequency signs. Positive energy cannot be dropped.
* A Euclidean random law can change coincident contact statistics while leaving separated insertions unchanged, as in [42P](chords-proof.md). The present theorem starts with the physical Wightman field. It does not classify all classical auxiliary measures giving that same field.
