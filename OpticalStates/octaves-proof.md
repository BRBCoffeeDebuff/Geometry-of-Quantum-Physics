# 40U · An exact symmetry at one ratio with current production

[Reader](octaves.md) · [Screen](octaves-protocol.md) · [Error and measurement](octaves-check.md)

## Which prior theorem is used?

Work with the vacuum representation of **one** neutral chiral current from [40T](lightline-proof.md). By [Bischoff and Tanimoto, §4, Lemma 4.2 and Theorem 4.3](https://arxiv.org/pdf/1111.1671#page=24), a scalar upper-half-plane inner function $\phi$ gives an admissible right half-line unitary via the free complex fermion. It fixes the vacuum and commutes with translations. In particle and hole coordinates $p_j,q_j>0$ the multiplier is
$$
\prod_{j=1}^m\phi(p_j)\prod_{l=1}^n\overline{\phi(-q_l)} .
$$
The bar is important. The neutral subspace $m=n$ over all sectors is the vacuum current representation in the boson–fermion correspondence. Its dilation acts by rescaling momenta with the usual unitary Jacobian. The paper proves nonpreservation of the current one-particle subspace for nonexponential inner functions. We use that construction, including its locality conclusion. This is a half-line endomorphism. No claim of finite memory, realizability as a point interaction or locality in both time directions is needed.

## A phase character invisible on neutral states

Take $0<\theta<\pi$, $a=e^{i\theta}$ and
$$
B_j(z)=\frac{z-2^j a}{z-2^j\bar a},\qquad
\phi(z)=\prod_{j\le0} B_j(z)\ \prod_{j\ge1} e^{-2i\theta} B_j(z).
$$
The reference angular frequency is one. Each factor is bounded by one in the upper half-plane. On compact subsets away from zero the departures from one at the two tails are $O(2^j)$ as $j\to-\infty$ and $O(2^{-j})$ as $j\to+\infty$. This holds up to the real boundary away from zero. The product converges, is not identically zero and has unimodular real boundary values except possibly at zero. It is an inner function with genuine zeros. It cannot be an exponential phase.

Since $B_j(2z)=B_{j-1}(z)$, shifting indices gives
$$
\phi(2z)=e^{-2i\theta}\phi(z).
$$
In the full fermion description this gives a charge-dependent phase. On the neutral current space it cancels **exactly** between particles and holes, for every $m=n$. Hence the device commutes with doubling on the entire neutral representation. It obeys all integer powers of doubling by unitarity. A truncation to finitely many factors generally loses that symmetry.

## What a current number measurement sees

The one-current excitation embeds into the one-particle one-hole sector as a function of $p+q$ alone, up to a normalization constant. Set $E=p+q$ and $r=p/E$. Since $dp\,dq=E\,dE\,dr$, orthogonal projection back to that subspace is uniform averaging in $r$ at fixed total. The two-output frequencies from 40O and these internal fermion variables have different physical meanings. Only their Jacobians coincide.

For an input normalized with density $w(E)dE$, this gives
$$
H_E(r)=\phi(Er)\overline{\phi(-E(1-r))},\qquad
A(E)=\int_0^1 H_E(r)dr,\qquad
P_1=\int w(E)|A(E)|^2dE.
$$
The complement has no vacuum component by orthogonality and vacuum preservation. It therefore gives current occupation at least two. The calculation does not resolve that occupation further. The lost one-excitation weight at fixed total also equals $\tfrac12\int\int|H_E(r)-H_E(s)|^2dr\,ds$ because each phase is unit length. This gives a geometric explanation as a mean squared chord. For constant or purely delayed $\phi(p)=e^{i\beta+i\tau p}$, $\tau\ge0$, the phase is independent of $r$ and all the weight survives.

Each normalized pair factor on the positive axes is
$$
\frac{(u-2^j a)(v+2^j\bar a)}{(u-2^j\bar a)(v+2^j a)},\qquad u=Er,\quad v=E(1-r).
$$
This expression is the one used in the [numerical calculation](octaves.py). The normalization phases of the infinite products cancel. The [bounds](octaves-check.md) give strictly different outcomes near $E=1$ and $E=\sqrt2$. Thus the failure of continuous scale invariance is observable in this model. It is not necessary to infer it from the locations of complex zeros.

## Two exact ratios

If the **whole unitary** commutes with dilations by $b,c>1$ and $\log b/\log c$ is irrational, the generated group is dense in the dilation group. Indeed the additive subgroup of their logarithms has arbitrarily small nonzero elements by the pigeonhole principle, and integer multiples of those approximate any real number. Strong continuity and boundedness of the unitary give commutation with every dilation. For 2 and 3 the irrationality follows by unique prime factorization. Then [40T](lightline-proof.md) applies again, given its other assumptions. For a single current this leaves just the two signs. Arbitrarily many powers of a single ratio do not suffice. With approximate commutation errors can accumulate under the large powers needed in the density proof. Tests of a single marginal are weaker still.
