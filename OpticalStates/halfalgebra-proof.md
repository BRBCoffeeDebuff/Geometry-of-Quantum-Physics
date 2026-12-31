# 43A · How a two-point condition controls products of two fields

[Plain explanation](halfalgebra.md) · [Literature](halfalgebra-protocol.md) · [Checks](halfalgebra-check.md)

## 1. Assumptions and conclusion

Retain the centered single Hermitian chiral Wightman field, common domain, positive translations and unique cyclic vacuum of [42Z §1](shortcomm-proof.md). Replace its norm hypothesis by the following two conditions.

1. For one nonzero real compact smooth pulse $f$, along some $r\downarrow0$,
   $$r^2\|J(D_r f)\Omega\|^2\longrightarrow0,\qquad D_r f(t)=f(t/r).$$
2. There is a von Neumann algebra $\mathcal M$ for which $\Omega$ is cyclic and separating. For real compact tests in the positive half-line the closed symmetric field operators are affiliated with $\mathcal M$, and on the negative half-line with its commutant $\mathcal M'$. More precisely, it suffices to have closed symmetric extensions of the given smearings with those affiliations, acting as given on the polynomial domain. Affiliation means that the unitaries of the opposite algebra preserve the domain and commute with the closed operator there.

Only a **single cut** is used. Neither geometric modular action on a net, a stress tensor nor conformal covariance is assumed. Under these hypotheses (2) and the Gaussian conclusion of 42Z follow. The nontrivial issue is the passage from vectors made by one field to those made by two. Equality of unbounded operators from agreement on $\Omega$ would be unjustified in general.

## 2. First recover the two-point kernel

By the spectral theorem and tempered positivity, the stationary two-point distribution is the Fourier integral of a positive measure at $p\ge0$ in the convention $e^{-ipt}$. Centering and uniqueness exclude a zero atom. The difference with the reversed distribution is odd and supported at zero by locality. As in [42Z §3](shortcomm-proof.md) its transform is an odd polynomial. Thus on $p>0$ the measure has a nonnegative polynomial density $p_*(p)$ of odd degree, unless zero. If the leading term is $c p^d$ with $d\ge3$,
$$
 \|J(D_r f)\Omega\|^2\sim c\,r^{1-d}\int_0^\infty p^d|\widehat f(p)|^2\,dp.
$$
This violates condition 1. The density must be $\gamma p/\pi$. If $\gamma=0$, the field vanishes on the cyclic domain by local separation. Otherwise normalize to $\gamma=1$ for the proof. Disjoint-support commutation on the polynomial domain was enough up to this point.

The closed complex span $\mathcal H_1$ of $J(h)\Omega$ has the concrete description $L^2(\mathbb R_+,p\,dp/\pi)$ with vector $\widehat h(-p)$. This notation presumes no particle interpretation. The test images are dense by Fourier localization and approximation by smooth compact time tests. Real-linear spans on the right and left close to real subspaces $K_+$ and $K_-$.

## 3. The geometry of the two rays

Here we verify the standard current half-line modular data directly. Rates and times are in reciprocal reference units. Write $F(x)=h(e^x)$ on the right and $G(x)=h(-e^x)$ on the left. Compact smooth test functions inside either half-line give arbitrary compact smooth log profiles. Change one-particle coordinates to $v=\log p$, multiply the wave function by $e^v$, then Fourier transform in $v$ using $e^{ikv}$. The transformed right vector is
$$
 m(k)\widehat F(k),\qquad
 m(k)=i e^{-\pi k/2}\Gamma(1+ik).
$$
Indeed $\int_0^\infty p^{ik}e^{ipt}\,dp=m(k)t^{-1-ik}$ for $t>0$ in the Abel limit. Damping at positive $p$ justifies swapping the integrals and the limit is uniform for $t$ in the test support. For the left vector the multiplier is $-e^{\pi k}m(k)$. Divide out $m(k)$, nonzero on the real line. The new space is $L^2(w(k)\,dk/(2\pi))$ with
$$
 w(k)=|m(k)|^2/\pi=\frac{2k}{e^{2\pi k}-1}
 =k(\coth(\pi k)-1).
$$
At zero use $1/\pi$. In these coordinates the right and left vectors are $\widehat F(k)$ and $-e^{\pi k}\widehat G(k)$. The sign follows from the opposite oscillatory exponential. No extra physical temperature was postulated.

For clarity, $K_+$ is the closed real form with $z(-k)=\overline{z(k)}$. Its norm on real profiles uses the even weight $k\coth(\pi k)$ comparable to $1+|k|$. Compact smooth log profiles are dense in that Sobolev norm. Its complex span is dense in the full weighted space by frequency truncation followed by this same approximation. The antilinear operator $S_+$ fixing $K_+$ and negating $iK_+$ acts as $z(k)\mapsto\overline{z(-k)}$ on its natural domain. Therefore
$$
 \Delta_+=S_+^*S_+=w(-k)/w(k)=e^{2\pi k}.
$$
Its unitary powers multiply by $e^{2\pi i t k}$, or translate $F(x)$ to $F(x+2\pi t)$. On ordinary tests this is $D_{\exp(-2\pi t)}$.

Also $K_-=K_+^\prime$ in $\mathcal H_1$, where prime denotes symplectic complement for the imaginary part of the scalar product. Indeed for any vector $z$ to have real overlap with all right real profiles one needs $w(-k)z(-k)=w(k)\overline{z(k)}$. Writing $z(k)=-e^{\pi k}u(k)$ makes this the real-profile condition on $u$. Its norm again uses the even weight on such profiles. This proves both inclusions, including closure. Taking the complement again gives $K_-'=K_+$.

## 4. Restrict the modular group without assuming covariance

Let $K$ be the real closure of $\mathcal M_{\rm sa}\Omega$ in the full Hilbert space, and $E$ the orthogonal projection onto $\mathcal H_1$. The standard Tomita–Takesaki theorem gives $K'=\overline{\mathcal M'_{\rm sa}\Omega}$, $S_K$ the closure of $X\Omega\mapsto X^*\Omega$ for $X\in\mathcal M$, and $\Delta^{it}$ preserving $\Omega$ and both algebras by conjugation. Here $\Delta=S_K^*S_K$. The real space $K$ is the fixed space of $S_K$.

Affiliation gives $K_+\subset K$ and $K_-\subset K'$. For a closed symmetric affiliated $T$ with $\Omega$ in its domain, $T\Omega$ has real overlap with every $X\Omega$ for $X=X^*\in\mathcal M'$ by the domain commutation and symmetry. Bounded $X$ is a linear combination of unitaries, so this argument does not require spectral truncations of a merely symmetric operator. Apply the same reasoning on the other side.

Now $EK\subset (K_-)^\prime=K_+$ inside $\mathcal H_1$, because taking the projection does not change overlaps with left field vectors. Conversely $K_+\subset EK$. Thus $E$ preserves $K$ and so does $1-E$. The Tomita operator splits on $K+iK$ into the two parts, and its polar data split as well. This is the [standard-subspace projection argument](halfalgebra-protocol.md). In particular
$$
 \Delta^{it}J(h)\Omega=J(D_r h)\Omega,\qquad r=e^{-2\pi t}
$$
for right tests. No assumption about what this unitary does on states outside $\mathcal H_1$ went into that equality.

## 5. Recover precisely two insertions

Write $V=\Delta^{it}$, and take real compact $g,h$ to the right of the cut. For every bounded $X\in\mathcal M'$,
$$
 \begin{aligned}
 \langle X\Omega,VJ(g)J(h)\Omega\rangle
 &=\langle (V^*XV)\Omega,J(g)J(h)\Omega\rangle\\
 &=\langle (V^*XV)J(g)\Omega,J(h)\Omega\rangle\\
 &=\langle X J(D_rg)\Omega,J(D_rh)\Omega\rangle\\
 &=\langle X\Omega,J(D_rg)J(D_rh)\Omega\rangle .
 \end{aligned}
$$
The second and last lines move one symmetric field using affiliation. They require the polynomial two-insertion vectors and the opposite bounded operations on the vacuum, all in the stated domains. We did not apply an unbounded field to an arbitrary modular transform of a polynomial vector. Density of $\mathcal M'\Omega$ proves equality of these two vectors with $V$ placed as on the first line.

Choose the pulse in [42Z](shortcomm-proof.md) supported strictly on the right and use also its derivative. The commutator-vector norm is exactly constant under joint shrinking by subtraction of the two orders. This establishes (1) of 42Z, completing the argument. It even suffices to assume on the left just the one-field inclusion $K_-\subset K'$ and on the right the matrix-element identity used here together with $K_+\subset K$.

## 6. Limits

The independent random-strength counterexample of 42Z lacks vacuum uniqueness. The Wick square fails the variance bound already at order $r^{-2}$. A product of two independent ray marginals loses the cross term and translation invariance across the cut. A model with an arbitrary opposite-side coupling does not automatically have the required algebra. Commutation on a polynomial domain alone supplies real subspaces but does not give the bounded opposite operations in §5 by this proof. That weaker case is unresolved here. The conclusion is about one cyclic current sector. It does not exclude other inaccessible fields and does not determine $\gamma$ or the occurrence of a detector record.
