# All prior odds, one optimal pair of classical laws

[Reader](spherepair.md) · [Checks](spherepair-check.md) · [Literature and protocol](spherepair-protocol.md)

Let $x,y$ be unit Bloch directions for pure states in two paths, $\alpha=\arccos(x\cdot y)$, $s=\sin(\alpha/2)$, $c=\cos(\alpha/2)$. In the usual spinor convention $c$ is the modulus of the quantum overlap. For the common classical record take the [known model](spherepair-protocol.md) on unit directions $u$,

$$
p_x(u)=\frac{(x\cdot u)_+}{\pi}
$$

relative to surface area. Query $z$ by the event $z\cdot u>0$. Integrating $(x\cdot u)_+=(|x\cdot u|+x\cdot u)/2$ over a hemisphere gives $(1+x\cdot z)/2$ after division by $\pi$. The absolute part uses antipodal symmetry, and the vector integral is $\pi z$. A binary effect with eigenvalues in $[0,1]$ follows by a classical randomization of its two spectral outcomes.

### Every weighted comparison

For $k\ge0$ maximize $P_y(E)-kP_x(E)$. The sign of $p_y-kp_x$ wherever nonzero is the sign of $(y-kx)\cdot u$. This holds when both densities are positive and also when just one is positive. Thus the best event is itself a hemisphere, except that identical laws at equal odds allow any choice. Its value is

$$
H(k)=\frac{1-k+\|y-kx\|}{2}
=\frac{1-k+\sqrt{(1-k)^2+4ks^2}}{2}.
$$

The conventional calculation diagonalizes $\rho_y-k\rho_x$ with $\rho_x=(I+x\cdot\sigma)/2$. Its positive part has the same trace, since $\|y-kx\|\ge |1-k|$. The success probability for priors $k/(1+k),1/(1+k)$ in input order is $(k+H(k))/(1+k)$. At $k=1$ this is the known $(1+s)/2$. All statements allow preparation-dependent laws fixed before an independent measurement choice. No noisy joint measurement of noncommuting projectors is invoked.

Any alternative common classical record giving the projective probabilities has weighted optimum at least $H(k)$ for every $k$, by using the corresponding analyzer response. Both orientations of the pair have the same bound. The [integrated positive-part identity](nearzeros-proof.md) then gives

$$
1-A\ \ge\ \int_1^\infty\frac{H(k)}{2k^{3/2}}\,dk.
$$

Here $A=\int\sqrt{dP_x\,dP_y}$, defined using any dominating measure. The hemisphere family attains equality simultaneously for every pure pair. This is pairwise maximal affinity over records reproducing the whole binary menu. It does not make a hidden direction available to an observer.

### Shape of the overlap

Take $x,y$ in the equatorial plane at azimuths $\pm\alpha/2$. Integrating the polar angle gives the one-dimensional density $\tfrac12(\cos(\phi-\phi_x))_+$. The overlapping interval gives

$$
A_{\max}=\int_0^{\arcsin c}\sqrt{c^2-\sin^2\phi}\,d\phi
=E(c^2)-(1-c^2)K(c^2).
$$

Use $\sin\phi=c\sin\theta$ and complete elliptic integrals with **parameter** $m=c^2$, so $K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}d\theta$ and $E$ uses exponent $1/2$. At coincident inputs the limit is one, at orthogonal inputs zero. By [DLMF 19.12](https://dlmf.nist.gov/19.12), with modulus $c$,

$$
1-A_{\max}=\frac{s^2}{2}\log(4/s)+\frac{s^2}{4}
+O(s^4\log(1/s)).
$$

A single null measurement has affinity $c$, and [57E](twonulls-proof.md) gives $c^2$ for both nulls. With all binary choices even a fixed rescaling of the smooth wave distance fails at close range. For a pair of coherent states separated by $h$ after attenuation by intensity fraction $\eta$, $c=e^{-\eta h^2/2}$. Thus $s^2\sim\eta h^2$ and this expression has the same leading logarithm as [57F](nearzeros-proof.md), where the allowed optical measurement menu was smaller. Each distinct pure pair spans a two-dimensional space. The corresponding spheres need not assemble into a single representation for multiple preparations or all analyzers.
