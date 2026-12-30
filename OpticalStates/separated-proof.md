# 43E · A fourth moment fixed by a commutator on the vacuum

[Reader](separated.md) · [Prior work](separated-protocol.md) · [Calculation and test](separated-check.md)

## 1. Result

Keep the line hypotheses of [43D §1](mixedprobe-proof.md). Write $X=J_i$, $Y=J_j$, $b=b_{ij}$. For smooth real $f,g$ of disjoint compact supports put $S=X(f)$ and $T=Y(g)$. Then
$$
\begin{split}
 \Delta(f,g)&=\langle S^2T^2\rangle-\langle S^2\rangle\langle T^2\rangle
                       -2\langle ST\rangle^2\\
 &=\frac{b}{4\pi^3}\int
 \frac{f(x)f(x')g(y)g(y')\,dx\,dx'\,dy\,dy'}
 {(x-y)(x-y')(x'-y)(x'-y')} . \tag{1}
\end{split}
$$
All expectations are in the vacuum. For nonzero nonnegative pulses in ordered disjoint intervals the integral is strictly positive. Thus the **same coefficient** that measures the failure of overlapping drives to commute is available in two commuting readings, with no small-strength extrapolation. The subtraction is essential when the channels have cross covariance.

In an affine model this is a usual four-current formula [Dolan and Goddard](separated-protocol.md). We give the argument for the weaker hypotheses here. The measured currents need not close under commutators. The proof uses no assumption about their transformation under changes of scale.

## 2. Promote the contact to an operator on the domain

Denote $[A,B]/i$ by $\{A,B\}$. We know from 43D that
$$
 \{X(f),Y(g)\}\Omega=2\Gamma_{ij}\int fg'\,\Omega+K(fg)\Omega,
 \qquad \langle K(h)K(k)\rangle=b\,W(h,k),
$$
where $W(x,y)=-1/[\pi(x-y-i0)^2]$ and the notation $K(h)\Omega$ initially denotes only a centered vector. Define an operator on the common polynomial domain by
$$
 K(h)=\{X(h),Y(\chi)\},\qquad \chi=1\ \text{near }\operatorname{supp} h .
$$
Choose real smooth compact cutoffs. Different choices agree by locality and the definition is linear by taking a common cutoff. The subtracted mixed commutator and this operator with $h=fg$ agree on the vacuum, hence on the domain by [local separation](shortcomm-proof.md). The operator is symmetric for real tests and local in the support of $h$, since a cutoff can be confined to any neighborhood. This gives the needed commutations with other local polynomials.

Jacobi and the scalar $X,X$ commutator give
$$
 \{K(fg),X(h)\}=\{K(hg),X(f)\}.
$$
Choose $f$ equal to one near both supports of $g,h$. There is therefore a local field $L$ with $\{K(g),X(h)\}=L(gh)$. The same argument gives $\{Y(g),K(h)\}=M(gh)$. Define both by a cutoff as above. No energy bound on triple products has been assumed.

For clarity, these new letters have tempered distributions in all vacuum words used below. On each unit interval use a fixed translated cutoff with a slightly larger support (nested cutoffs for $L,M$). Resolve a general test into a smooth translated partition of unity. For each resulting term the original tempered bounds cost at most a fixed polynomial in the interval centers and finitely many local test seminorms, also for the vector norms via the doubled word. Schwartz decay absorbs these polynomials in the sums. This constructs the needed continuous distributions by completion, with translation covariance inherited from the cutoff-independent compact prescription. All domain identities may first be used with compact tests. The vacuum vector of any such word is a Hilbert vector. Total translations of a block in an expectation thus obey the usual one-sided spectrum. No domain invariance of noncompact composite operators is needed.

## 3. Determine the third moments involving the new letter

Define
$$
 F(u,v)=\langle\{L(u),Y(v)\}\rangle,\qquad
 G(u,v)=\langle\{M(u),X(v)\}\rangle.
$$
Jacobi for $K(h),X(f),Y(g)$, together with the found $K,K$ two-point function, gives
$$
 F(hf,g)+G(hg,f)=2b\int h(fg)' . \tag{2}
$$
Both forms are translation invariant and supported at coincidence. Thus each is the integral of the first test times a constant-coefficient differential operator on the second. Neither contains a term of derivative order zero. Here is the low-energy check needed for that assertion.

Center $L,M$ if necessary for this check. Each one's two-point measure on $p>0$ has density the restriction of an odd polynomial, by disjoint locality, positivity and the spectrum as in [42Z §3](shortcomm-proof.md). It is $O(p)$ as $p\downarrow0$. The same holds for $X,Y$. Cauchy–Schwarz for the positive matrix spectral measure bounds each cross density by the geometric mean and hence by $O(p)$. Uniqueness of the vacuum and centering of $X,Y$ exclude a cross atom at zero. On $p>0$ the reflected order of a pair has no support, so the commutator polynomial has zero constant term. This rules out opposite scalar terms in (2) which would otherwise cancel.

Take $f=1$ near the other supports, then $g=1$ in the other calculation. It follows that $F(u,v)=G(u,v)=2b\int uv'$. Positive energy and the absent cross zero atom give $\langle L(u)Y(v)\rangle=\langle M(u)X(v)\rangle=bW(u,v)$, also in the reversed orders with reversed arguments.

## 4. Reconstruct the ordered distributions

Use $D_{uv}=1/(u-v)$ as an oriented factor. For each ordering, give the earlier slot a more negative imaginary part and take the boundary value. Thus an adjacent exchange across an oriented factor with its first letter earlier gives $2\pi i\,\delta(u-v)$. Products here are well defined. Orient every edge from earlier to later, retaining minus signs. Each edge admits the positive-frequency integral $i\int_0^\infty e^{-ip(u-v)}dp$. For a fixed external frequency vector the flow along each edge is bounded by a sum across a cut of this acyclic graph. The resulting measures are tempered, with the ordered spectrum. After merging two adjacent vertices the remaining graph is still acyclic, so the exchange rule with a delta also holds as a distribution, including at higher coincidences. Equivalently collapse the two imaginary parts first while keeping the other slots separated.

The three-point function with labels $K(k),X(x),Y(y)$ is the boundary value, in the requested order, of
$$
 -\frac{b}{2\pi^2} D_{kx}D_{ky}D_{xy}. \tag{3}
$$
For example exchanging $X,Y$ gives $i\delta(x-y)bW(k,x)$ when $K$ is first. Exchanging $K,X$ uses $L,Y$ and exchanging $Y,K$ uses $M,X$, with the same coefficients and the orientation signs. These exhaust the adjacent differences.

Likewise the connected fourth function with $X(x),X(x'),Y(y),Y(y')$ is
$$
 \frac{b}{4\pi^3}D_{xy}D_{xy'}D_{x'y}D_{x'y'}. \tag{4}
$$
The connected part subtracts the three ordered Wick pairings. Adjacent equal labels give zero difference since the scalar commutator cancels against the pairings. Exchanging $X(x'),Y(y)$ in the displayed ordering of labels gives
$$
 \frac{ib}{2\pi^2}\delta(x'-y)D_{xy}D_{xy'}D_{x'y'},
$$
which is $i$ times the contracted three-point function $X(x)K(y)Y(y')$ from (3). The other mixed differences follow by relabeling and reversing order. The scalar cross contact cancels against the pairings.

**Uniqueness in both steps.** A remainder with zero adjacent differences is permutation symmetric in the labeled slots. Place one measured letter first and then last. Its translation after smearing all slots has frequency of both required signs, so is supported at zero. In each ordering this translation is the Fourier transform of a finite measure after smearing, by the vector spectral theorem for true products and the flow representation for the proposed kernels. For a measured letter at an end the true zero atom vanishes by centering and unique vacuum. The same holds for the Wick subtractions. In the displayed connected graphs a zero frequency at an end forces the incident positive momenta all to vanish, a set of measure zero. Thus no remainder survives. This checks possible coincident additions as well as separated values. Smearing (4) across the disjoint supports proves (1).

## 5. Joint observation and a failed sign extension

Commutation on a polynomial domain alone does not in general imply that spectral measurements commute. For these two letters on the cyclic subspace of $S,T$ there is a direct check. Their individual vacuum moments are Gaussian by 43B. Since the letters commute on the domain,
$$
 \|S^m T^n\Omega\|^2
 \le\langle S^{4m}\rangle^{1/2}\langle T^{4n}\rangle^{1/2}.
$$
The Gaussian factorial bounds imply absolute norm convergence of the double exponential series on every polynomial vector for all finite arguments. Thus both symmetric restrictions are essentially self-adjoint there and the unitary groups commute, by summing the two orders of the series. This supplies a joint vacuum law. A device must still implement these particular observables on the same preparation.

Arbitrary signed profiles need not give a positive kernel integral. Choose two distinct points $x_1,x_2$ in the first interval. Put $a_i(y)=1/(x_i-y)$. On the second interval project $a_1a_2$ away from the span of $a_1^2,a_2^2$ in $L^2$ with a nonnegative smooth bump weight. Multiply the residual by that bump to define $g$. These three rational functions are linearly independent, as is seen by clearing denominators. Then $M_{ij}=\int g a_i a_j$ has zero diagonal but nonzero off-diagonal. Approximate $\delta_{x_1}-\delta_{x_2}$ by a smooth signed $f$ in the first interval. The integral in (1) tends to $-2M_{12}^2<0$ by smoothness at separation. In contrast, if just one profile is nonnegative the expression can be grouped as an integral of a square against its two copies. Using both nonnegative ensures strictness.
