# 43S · An exact two-basis bound for two inputs

[Plain explanation](twomix.md) · [Sources](twomix-protocol.md) · [Checks](twomix-check.md)

## 1. Result

Let $F:S^3\subset\mathbb C^2\to\mathcal H$ be a continuous unit-vector preparation in a complex Hilbert space with a fixed physical phase convention. Write $b(U,a)$ for the probability outside the two labels $(1,0),(0,1)$ in [43R §1](oneport-proof.md). This uses a coherent superposition over both independent phase controls with integer Fourier readout. The input $a$ is uniform on the complex unit sphere. Set
$$
 H=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
 \quad B_2=\tfrac12\mathbb E_a[b(I,a)+b(H,a)],\qquad
 \eta=\min_{L\ {\rm complex\ linear}}\int\|F(g)-Lg\|^2dg .
$$
Then
$$
 \boxed{\eta/4\le B_2\le \eta.} \tag{1}
$$
The lower coefficient is optimal for unit-vector preparations with arbitrary output dimension. No assumption on the common phase character is needed. In particular $B_2=0$ forces a linear isometry and hence the probabilities $|a_i|^2$ under the assumed readout. The mean total variation estimate of [43R §4](oneport-proof.md) applies with $\eta\le4 B_2$. None of this bounds the worst error on an isolated input. The probability bound holds for square integrable maps. Continuity promotes an almost-everywhere conclusion to every point.

## 2. Projection geometry

Use the sphere harmonics of [43R §3](oneport-proof.md) with bidegrees $(p,q)$ in $g$ and $\bar g$. On scalar functions let $P$ retain just the two target weights in the ordinary input basis, and $Q$ be the conjugate projection for the mixed basis. The measured mean success is the quadratic form of $(P+Q)/2$, summed over output components. Both projections preserve each harmonic sector. When $p-q\ne1$, both vanish. In bidegree $(1,0)$ both are identity.

On $\mathcal H_{q+1,q}$ the two passing weights are the central two weights of the spin $j=q+1/2$ representation. To check the identification directly, this irreducible $U(2)$ space has dimension $2q+2$ by [43R](oneport-proof.md). It remains irreducible under $SU(2)$ since the center acts by a scalar. The irreducible $SU(2)$ representation of this dimension is the space of homogeneous polynomials of degree $2q+1$ in two formal variables $x,y$, acted on by substitution. Its diagonal subgroup has distinct weights $2q+1,2q-1,\ldots,-2q-1$. With total weight one the desired difference is $\pm1$. This identifies the normalized monomials proportional to $x^{q+1}y^q,x^qy^{q+1}$. Global and diagonal phases of a mixer change no singular values.

For the balanced mixer the images of these two monomials are proportional, with the same normalization as the inputs, to
$$
 2^{-q-1/2}(x^2-y^2)^q(x+y),\qquad
 2^{-q-1/2}(x^2-y^2)^q(x-y).
$$
The two central monomials have equal norm by interchange symmetry. Their coefficient block has orthogonal columns with entries of magnitude $2^{-q-1/2}\binom{q}{\lfloor q/2\rfloor}$ by expanding the binomial, for either parity. Consequently
$$
 \|PQ\|_{\mathcal H_{q+1,q}}=c_q=2^{-q}\binom q{\lfloor q/2\rfloor}.
$$
Here $c_0=1,\ c_1=c_2=1/2$ and successive pairs decrease by the ratio of the corresponding binomial coefficients. On all nonlinear sectors $c_q\le1/2$.

For two orthogonal projections the norm of their sum is at most $1+\|PQ\|$ by the [Landau–Pollak projection bound](twomix-protocol.md). Equivalently the map $v\mapsto(Pv,Qv)$ times its adjoint on the direct sum of the two ranges has diagonal blocks identity and off-diagonal norm $\|PQ\|$. Thus on a nonlinear sector at least $(1-c_q)/2$ of the squared norm fails on average. Summing proves (1). The upper bound uses only perfect success on the linear sector.

## 3. Sharpness and other angles

In $\mathcal H_{2,1}$ take $f(g)=g_1(3|g_1|^2-2)$ on the unit sphere. Its homogeneous lift is harmonic, $Pf=f$, and the central block above gives $PQP=P/4$ on the passing subspace. Write $h=f+2Qf$. Then $(P+Q)h=3h/2$. Explicitly
$$
 h(g)=f(g)-\frac{r((g_1+g_2)/\sqrt2)+r((g_1-g_2)/\sqrt2)}{\sqrt2},
 \qquad r(z)=z(3|z|^2-2).
$$
This follows by keeping just the two passing terms of $f(Hg)$ and changing back. For small real $\epsilon$ take the norm-one map
$$
 F_\epsilon(g)=\frac{(g_1,g_2,\epsilon h(g))}{\sqrt{1+\epsilon^2|h(g)|^2}}.
$$
Uniform expansion gives $\eta=\epsilon^2\|h\|_2^2+O(\epsilon^4)$ and $B_2=\epsilon^2\|h\|_2^2/4+O(\epsilon^4)$, since the two original components change only at second order and their linear parts always pass. This proves sharpness by a limit.

For a fixed nontrivial mixer with neither entry of its first row zero, the two central subspaces in degree $2q+1$ have zero intersection for $q\ge1$. A common polynomial would be divisible both by $x^qy^q$ and by the product of the two distinct rotated coordinate forms to power $q$. All four factors are distinct, requiring degree at least $4q>2q+1$. For a fixed such mixer all four central coefficients tend to zero at high degree by [Haagerup and Schlichtkrull, Theorem 2.1](twomix-protocol.md), since the mixing angle stays strictly between zero and $\pi/2$. The supremum of the product norms for $q\ge1$ is therefore strictly below one. This gives a positive stability constant depending on the mixer. No uniform lower bound survives as it approaches identity or a coordinate swap. The nonlinear examples in [43R §2](oneport-proof.md) then pass exactly at the endpoint.

## 4. Four settings can fail on every input

For $g=(x,y)$ write $X+iY=2\bar x y$, $Z=|x|^2-|y|^2$ and $D=X^4+Y^4+Z^4$. Define
$$
 F(g)=g\otimes(\cos D,\sin D).
$$
This changes the output ray and is continuous and norm one. It cannot be a linear map, since the two coordinate vectors have $D=1$ while a superposition with $X=Z=1/\sqrt2$ has $D=1/2$. A relative quarter turn permutes $X,Y$ up to signs. The Hadamard exchanges $X,Z$ and negates $Y$. Hence every four-setting phase sequence in either basis leaves $D$ fixed, including an arbitrary initial input. The sampled map behaves exactly like the linear map on each such sequence. The true continuous meter sees exterior harmonics by (1). The ambiguity here is a finite sampling effect. The proof does not extend that conclusion to every other path count.

With a known absolute frequency bound $M$ in each angle, $d>2M$ samples per angle resolve all labels by ordinary Fourier inversion. A separate spectral tail estimate would be needed for that argument without a strict cutoff. For random independent phase origins the mean powers of aliased harmonics add by orthogonality. This explains the averaged finite-meter comparison in the checks.
