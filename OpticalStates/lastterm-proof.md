# 41S · A finite Hankel realization

[Picture](lastterm.md) · [Prior art and comparison](lastterm-protocol.md) · [Checks](lastterm-check.md)

## Traveling kernel

Use the chiral, linear-dispersion, filled-sea model of [41K](whichwave-proof.md). Frequencies $l,u>0$ label a particle and a vacancy. A normalized one-quantum state has the kernel $K(l,u)=g(l+u)/\sqrt{l+u}$, with $\int_0^\infty |g(k)|^2dk=1$. The equality $\|K\|_{\rm HS}^2=\|g\|^2$ follows by integrating along $l+u=k$.

Choose width $\tau>0$ and center $t_0$. Use orthonormal orbital functions $e_j(l)=\sqrt{2\tau}\exp[-(\tau-it_0)l]L_j(2\tau l)$ and normalized wave functions

$$
 g_n(k)=2\tau\sqrt{k/n}\,\exp[-(\tau-it_0)k]L_{n-1}^{(1)}(2\tau k).
$$

The [Laguerre addition identity](whichwave-proof.md) gives $K_n=\sum_{i+j=n-1}e_i\otimes e_j/\sqrt n$. For $r$ coefficients $h_j$ write

$$
 g=\sum_{j=0}^{r-1}\sqrt{j+1}\,h_j g_{j+1}.
$$

Then the full kernel is represented by $H_{ij}=h_{i+j}$, zero for $i+j\ge r$, with no components outside these orbitals. This matrix is Hankel, meaning the entries are constant along each anti-diagonal. The wave norm squared is $\sum_{j=0}^{r-1}(j+1)|h_j|^2$. The amplitude $g$ has units of inverse square root of angular frequency. The entries of $H$ are dimensionless.

## The last coefficient

For $r\ge2$ and $0\le\theta\le\arctan\sqrt{r-1}$ put

$$
 m=\cos\theta,\qquad b=\frac{\sin\theta}{\sqrt{r-1}},
 \qquad a=(b/m)^{1/r}.
$$

Choose

$$
 h_j=m(1-a^2)a^j\quad(0\le j<r-1),\qquad
 h_{r-1}=m a^{r-1}.
$$

This is a finite form of the [known triangular model matrix construction](lastterm-protocol.md). If $S$ has ones on the first superdiagonal and $J$ reverses order, multiplication of polynomials modulo $S^r=0$ gives

$$
 (aI-S)HJ=b(I-aS).
$$

At $a>0$ this identifies $HJ$ with the scaled inverse of the truncated Blaschke transform. A direct check avoids any inverse. Put $v_i=a^i$ for $0\le i<r$. Then

$$
 HH^\dagger=b^2I+m^2(1-a^2)vv^\dagger.
$$

Indeed, for $i<j$ sum the row product through column $r-2-j$. The geometric sum contributes $m^2(1-a^2)a^{i+j}(1-a^{2(r-1-j)})$. The final column supplies the missing power. For $i=j$ the last term now occurs in both rows and leaves the extra $m^2 a^{2r}=b^2$. The matrix therefore has one squared singular value $b^2+m^2(1-a^{2r})=m^2$ and $r-1$ others equal to $b^2$. Their sum is one. At $a=0$ the wave is $g_1$ and at $a=1$ it is $g_r$. This proves existence without any uniqueness claim.

## Apply the control bound

For $r=4,\theta=.20$ change to separate singular bases on the two orbital sets and absorb signs into their phases. This is a coordinate change, preserving the one- and two-body property. We obtain exactly the target of [41R](fourlinks-proof.md). In a finite implementation with these eight active orbitals and any finite number of auxiliary modes, the normalized cost is between .21259365 and .23094011. This is a direct counterexample to extending the [three-pair angle law](oneangle-proof.md) to all one-wave shapes under that cost.

The open-line state identity is exact in the filled representation. The speed result is about controls on the finite active orbitals and finite extensions. It also describes an embedding with the rest of the sea idle. It does not establish a spectral-width bound for arbitrary unbounded continuum generators. The ideal orbital functions extend throughout time. No compactly supported hardware interaction has been constructed here.
