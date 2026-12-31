# A common complex structure from local circles of constant readings

[Reader](invisibleturn.md) · [Checks](invisibleturn-check.md) · [Literature and protocol](invisibleturn-protocol.md)

## Exact implication

Let the real input space be the orthogonal sum of $m\ge2$ calibrated planes. For each unit vector $x$ read all $\|x_i\|^2$ and finitely many $x^\top Q_a x$ with fixed symmetric $0\le Q_a\le I$. No block structure is imposed on $Q_a$. Use $L$ for a planar positive quarter-turn in chosen orthonormal coordinates. A circle through $x$ has the form $x\cos t+y\sin t$ for real-orthonormal $x,y$.

Suppose on a positive surface measure set of $x$ there exists such a circle with **every** reading constant. The individual powers imply $\|y_i\|=\|x_i\|$ and $x_i\cdot y_i=0$, by the cosine and sine coefficients of the second harmonic. Therefore $y=J_s x$ with $J_s=\bigoplus_i s_i L$ for signs $s_i$. A zero pair allows either sign. Up to reversing the parameter there are at most $2^{m-1}$ choices.

For a fixed choice and reading put $A=(Q-J_s^\top QJ_s)/2$. The coefficient of $\cos 2t$ is $x^\top A x$. A nonzero homogeneous quadratic polynomial vanishes on a set of sphere measure zero, by radial extension and the polynomial zero-set theorem (or Fubini by degree). If every sign failed to commute with some $Q_a$, then the finite union of all possible success sets would have measure zero. Thus a single $J_s$ commutes with every reading. Conversely commutation implies invariance under $\cos t I+\sin t J_s$ on every input. No measurable or continuous choice of the initial tangents is needed. Almost every successful input admits only globally valid signs. Exceptional inputs can admit more.

## Which signs are possible?

A symmetric diagonal block must be scalar since it commutes with $L$. Each nonzero off-diagonal $2\times2$ block $B=Q_{ij}$ must satisfy $LB=s_i s_j B L$. Solving this equation gives a positive multiple of an orthogonal map with determinant sign $s_i s_j$. Conversely that condition suffices. Draw an edge per nonzero block, labeled by the sign of its determinant. A solution exists precisely when the block tests pass and every cycle has positive product, including parallel edges. Indeed propagate signs along a spanning forest and check leftover edges. This is [signed graph balance](invisibleturn-protocol.md).

Each connected component leaves one free reversal. Every orthogonal complex structure commuting with the power projections preserves their two-planes and so is on this list. A connected graph therefore gives uniqueness up to one overall sign, without assuming any initial cross-channel alignment. In signs making $J$ the ordinary quarter-turn, the compatible symmetric readings become Hermitian forms. This gives a representation of the supplied readings, without asserting that every Hermitian effect is available or that dynamics, composition and state update follow.

## Errors on measured inputs

Fix a sign and write $J=J_s$. The second harmonic has two coefficients $x^\top A x$ and $x^\top A J x$. Its amplitude $r(x)$ is the square root of the sum of their squares. Because $A J=-J A$, the largest possible amplitude is

$$
a=\|A\|_{\rm op}=\tfrac12\|[Q,J]\|_{\rm op}.
$$

The upper bound follows by projecting $Ax$ onto the orthonormal pair $x,Jx$. A top eigenvector in absolute value attains it. Tomography at real coordinate vectors and their normalized pair sums obtains $Q$ by polarization. If each reading has absolute error $\epsilon$, the diagonals have error at most $\epsilon$ and the off-diagonals at most $2\epsilon$. Thus the amplitude maximum changes by at most $(4m-1)\epsilon$ by the row sum bound. Include calibration and sampling in $\epsilon$.

There is also a bound when we can scan signs but do not know $Q$. Suppose for **each** sign some readout has worst amplitude at least $a_0>0$. For an input drawn independently and uniformly on the sphere let $0<h=\eta/a_0<1$. Then

$$
\Pr(\exists s\text{ with every amplitude }\le\eta)
\le\min(1,2^{m-1}(m-1)h[1+\log(1/h)]) .
$$

For a sign take its offending $Q$. The extreme eigenvector $u$ and $Ju$ have eigenvalues $a,-a$ and form an invariant plane for $A,J$. The orthogonal complement is invariant too. Conditional on the complement, the contribution of the extreme plane to the two coefficients runs uniformly around a circle of radius $aW$, where $W$ is the squared length in the plane. It must fall inside a disk of radius $\eta$ translated by the other contribution. The allowed arc fraction is at most $\min(1,\eta/(aW))$ by the chord bound for a disk smaller than the circle. $W$ has the beta $(1,m-1)$ law by normalizing independent real Gaussians. Integrate with its density bounded by $m-1$, splitting at $h$, then sum over signs. This estimate becomes weak for many pairs. It assumes exact trial trajectories of the form $e^{tJ_s}x$ or controlled deviations. Approximate constancy of uncalibrated local powers alone is not sufficient for this numerical statement.

## Broken links

For a link reading $\|\cos\alpha\,x_i+\sin\alpha\,O x_j\|^2$, $O$ orthogonal, the wrong sign gives amplitude $|\sin 2\alpha|\|x_i\|\|x_j\|$. In a triangle with one reflection at $\alpha=\pi/4$ at least one link fails for every sign. A vacant third arm defeats tests restricted to that input subspace. The worst amplitude of the best fixed sign is $1/2$. Reducing the reflected link to $\alpha\ll1$ leaves the exact contradiction while reducing the worst error to $\sin(2\alpha)/2$. This explains why exact connectivity must be distinguished from precision.
