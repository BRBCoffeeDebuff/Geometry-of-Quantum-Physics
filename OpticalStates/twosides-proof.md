# 43X · Equivalence of the jump, angular and pair costs

[Reader guide](twosides.md) · [Known operator](twosides-protocol.md) · [Numerical and measurement limits](twosides-check.md)

Let $f:S^2\to\mathbb R^3$ be a smooth Bloch response of unit length. Use $\mu=d\Omega/(4\pi)$ and unit auxiliary radius. The componentwise identities also apply to general smooth real data. The positive spherical hypersingular operator $A$ has eigenvalue $a_l=l(l+1)/(2l+1)$ as in [Pham and Le, Eq. (2.29)](https://arxiv.org/pdf/1901.03826#page=9). By [43W](raycost-proof.md), the experimentally defined two-phase cost is $C=\langle f,Af\rangle_\mu$.

## Local representation

Choose finite-energy functions $u,v$ on the inside and outside with $v$ decaying at infinity and traces $u-v=f$. Minimize

$$
 \mathcal E=\frac1{4\pi}\left(\int_{|x|<1}|\nabla u|^2dx+
 \int_{|x|>1}|\nabla v|^2dx\right).
$$

This is a broken-domain energy. It never squares a derivative through the discontinuity. With fixed traces, harmonic extension minimizes each integral by orthogonality to variations vanishing at the surface. For a unit-norm real harmonic $Y_l$ and a scalar jump coefficient $h$, write $u=a r^lY_l$, $v=(a-h)r^{-l-1}Y_l$. Green's identity, with the exterior domain normal pointing inward at radius one, gives

$$
 l a^2+(l+1)(a-h)^2
 =(2l+1)\left(a-\frac{l+1}{2l+1}h\right)^2+a_lh^2 .
$$

Thus $\min\mathcal E=C$. The radial derivatives agree on the two sides at the optimum and equal $a_l hY_l$. A constant has zero cost with zero exterior. Omitting the exterior and fixing the entire inner trace would give weight $l$, with no common rescaling working for both $l=1,2$. For large $l$ the jump is almost evenly divided and $a_l\sim l/2$.

At a finite outer radius $R>1$, set $s=R^{-2l-1}$. Combining $r^{-l-1}$ and $r^l$ gives exterior unit-trace energy $(l+1+ls)/(1-s)$ for a fixed zero wall. A sealed wall with zero normal derivative gives $(l+1)(1-s)/(1+(l+1)s/l)$ for $l>0$, and zero for constants. Replace $l+1$ in the minimized quadratic by the corresponding exterior weight. Only the infinite-radius limit recovers the above general boundary condition. At a sealed wall the constant can be shared arbitrarily.

## Pair representation

Let $r=|n-m|$ be the dimensionless chord, $G=1/r$, and $Sf(n)=\int G f(m)\,d\mu(m)$. The Legendre generating function for $1/|\rho n-m|$, $\rho<1$, followed by $\rho\uparrow1$ gives the eigenvalues $1/(2l+1)$ of $S$ by the addition theorem. Hence $A=-\Delta_{S^2}S$. Away from coincidence, with $t=n\cdot m$,

$$
 \Delta_{S^2}G=(1-t^2)G''(t)-2tG'(t)
 =\frac{1+r^2/4}{r^3}=K(r).
$$

To fix the contact term, write $Af(n)=\int G(-\Delta_m f(m))d\mu(m)$ and integrate by parts twice outside a small cap after subtracting $f(n)$. The cap boundary terms vanish. The azimuthal average of $f(m)-f(n)$ is $O(r^2)$, its radial derivative $O(r)$, boundary length $O(r)$ and $G'=O(r^{-2})$ in radial distance. This yields the symmetric principal value with integrand $K(r)(f(n)-f(m))$. Symmetrization gives the absolutely convergent form

$$
 C=\tfrac12\iint K(r)|f(n)-f(m)|^2\,d\mu(n)d\mu(m).
$$

For two uniform independent inputs, chord length has density $r/2$. The ordinary antisymmetric probability for paired qubits is $p_-=(1-\operatorname{tr}P_nP_m)/2=|f(n)-f(m)|^2/8$. Thus

$$
 C=2\int_0^2(r^{-2}+1/4)\,\mathbb E[p_-\mid r]\,dr .
$$

For an isometry $p_-=r^2/8$, giving $2/3$.

## Exact mean, unbounded noise

For a uniform random pair and its Bernoulli answer $B$, $4K(r)B$ has mean $C$. Even for the identity its second moment diverges like $\int_0 r^{-3}dr$. Changing only the proposal density for $r$ cannot fix the single-shot estimator. For any density $q>0$, the second moment is $\int w^2 p_-/q$ with $w=2(r^{-2}+1/4)$. Cauchy-Schwarz bounds it below by $(\int w\sqrt{p_-})^2$, infinite by the logarithmic divergence for the identity. This argument concerns direct importance weighting of one Bernoulli answer. A model, a smoothness bound, repeated observations or extra structure changes the problem.

On $r\ge h>0$ normalize $w$ by $Z_h=2/h-h/2$. The retained cost is $Z_h$ times the mean event rate under this law. If $f$ is chord-Lipschitz with independently established constant $L$, the omitted contribution is at most $L^2(h+h^3/12)/4$, exactly attained by an isometry with $L=1$. This is a bias bound, separate from shot noise. Taking $h$ to zero worsens the amplification of a fixed probability error.
