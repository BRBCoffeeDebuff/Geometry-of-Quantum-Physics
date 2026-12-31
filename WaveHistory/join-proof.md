# 27A · Consistency of a free output across interchangeable sections

[Physical picture](join.md) · [Prior work and frozen comparisons](join-protocol.md) · [Numerical and optical tests](join-test.md)

## The proposed geometry

Let $x\in\mathbb C^n$ contain **all** wave amplitudes retained at a cut, in common power-normalized coordinates. Lab transit time or propagation length on each section is divided by a known reference interval. Call the resulting dimensionless coordinate $s$. Fix the entry field. Minimize over absolutely continuous histories with square-integrable derivative and unrestricted exit, at a fixed section length. The action here is a dimensionless cost in input power units. There is no factor of Planck's constant and no minimization over arrival times.

$$
 \mathcal L[x]=\frac12\int
 [(\dot x-Ax)^\dagger G(\dot x-Ax)+x^\dagger W x]\,ds,
 \qquad G=G^\dagger\succ0,\quad W=W^\dagger\succeq0 .
$$

Allow bounded piecewise continuous coefficients, with $G$ uniformly positive. In physical time $A$ has inverse-time units and $W$ has units of $G$ divided by time squared. Completing the square gives this form for every pointwise nonnegative, homogeneous, phase-invariant quadratic integrand in the field and derivative with strictly positive velocity block. In particular the ansatz allows handed phase rotation. It excludes prescribed final fields, interface costs, active sources, singular velocity constraints, nonlocal memory and normalization imposed along the path. At a join identify the two fields and add costs. Each section is independent of its neighbor. A real-linear cost that treats cosine and sine differently is outside the complex version.

## Prior composition identity and its domain

For a section with fixed entry $x$ and exit $y$, minimize in the interior. The resulting value has the form

$$
 V(x,y)=\tfrac12 x^\dagger P x+
 \tfrac12(y-Fx)^\dagger K(y-Fx),
 \qquad P\succeq0,\quad K\succ0 .
$$

To justify existence and uniqueness, multiply out the fundamental solution $S$ of $\dot S=AS,\ S(0)=I$ by writing the history as $S u$. On a compact interval $S,S^{-1}$ are bounded. The derivative part bounds the squared derivative norm of $u$ from below, and fixing its initial value controls the full Sobolev norm. Weak lower semicontinuity and strict convexity on variations with zero entry give the unique minimum. The Euler equations are linear, so the value is quadratic. At zero entry and nonzero exit the derivative cost is strictly positive by Cauchy–Schwarz, giving $K\succ0$. Completing the endpoint square gives $V$ and the free exit $Fx$.

In real variation convention let $p=G(\dot x-Ax)$. Then

$$
 \dot x=Ax+G^{-1}p,\qquad
 \dot p=W x-A^\dagger p,\qquad p_{\rm exit}=0
$$

for the free exit. If $Fx=0$, field and momentum both vanish there. Uniqueness backwards forces $x=0$, hence $F$ is invertible. At an ordinary join $p$ is continuous. Varying a prescribed endpoint gives gradient $p_{\rm exit}=K(y-Fx)$ and at a free exit $p_{\rm entry}=-Px$. For the phase-space matrix with blocks $(a,b;c,d)$ propagating field and momentum, this yields $P=d^{-1}c,\ F=a-bd^{-1}c,\ K^{-1}=bd^{-1}$. Here $d$ is invertible by uniqueness of the free solution at zero entry.

Take left modules $i$ and right modules $j$, used in their designated roles. Let $F_i,G_j$ denote their free output maps, where $G_j$ with subscript denotes a map, separate from the velocity metric $G(s)$. Denote joined output by $H_{ij}$. Minimize
$V_i(x,y)+y^\dagger P_j y/2$
in the intermediate field. Its normal equation is $(K_i+P_j)y=K_i F_i x$. Consequently

$$
 H_{ij}=G_j(I+K_i^{-1}P_j)^{-1}F_i.
$$

This is [Särkkä and García-Fernández, Lemma 7, Eq. 39](https://arxiv.org/pdf/2212.11744#page=7) in these coordinates. Realifying complex vectors yields the same formula. No priority is claimed for this composition rule.

## An inverse test on output data

**Criterion.** Given invertible complex maps $F_i,G_j,H_{ij}$ of the same size, put $D_{ij}=G_j^{-1}H_{ij}F_i^{-1}$. The data are realizable by some such sections precisely if there are Hermitian matrices solving

$$
 K_i\succeq I,\qquad P_j\succeq0,\qquad
 K_i(D_{ij}^{-1}-I)=P_j\quad\text{for every measured pair}.
$$

These are linear matrix conditions with the data fixed. Necessity follows from the identity and common rescaling for a finite family of left modules. No inference about the uniqueness of the cost is possible.

**Construction proving sufficiency.** Work on a unit interval. An arbitrary smooth invertible frame $x=S(s)u$ with $S(0)=I$ turns a cost in $u$ with zero drift and constant matrices $G_0,W_0$ into an allowed one in $x$ with

$$
 A=\dot S S^{-1},\qquad G=S^{-\dagger}G_0 S^{-1},\qquad W=S^{-\dagger}W_0 S^{-1}.
$$

Any desired complex invertible endpoint for $S$ is possible by a path from identity using polar decomposition and logarithms of the unitary and positive factors. For a left module take $S(1)=F_i,\ G_0=F_i^\dagger K_i F_i,\ W_0=0$. The straight minimizer in $u$ has exactly the desired end stiffness and preferred map.

For a right module choose $Q\succeq0$ spectrally so $Q\tanh Q=P_j$. The scalar function $q\tanh q$ increases from zero to infinity on the nonnegative half-line. Use $G_0=I,\ W_0=Q^2$. The solution with zero exit momentum is
$u(s)=\cosh((1-s)Q)(\cosh Q)^{-1}u(0)$.
It has initial momentum $-P_j u(0)$ and free exit $(\cosh Q)^{-1}u(0)$. Set $S(1)=G_j\cosh Q$. Both required features are realized. The composition rule gives all specified $H_{ij}$. This establishes the inverse criterion for roles kept separate. Requiring a physical piece to be identical when used on either side would impose further joint constraints.

For one pair $D$ is similar to $(I+K^{-1/2}P K^{-1/2})^{-1}$. Its eigenvalues lie in $(0,1]$ and it is diagonalizable. Conversely if $D=V\Lambda V^{-1}$ has these properties, take $K=V^{-\dagger}V^{-1}$ and $P=V^{-\dagger}(\Lambda^{-1}-I)V^{-1}$ up to common scaling. Eigenvalues alone generally miss compatibility across pairs. Consistent changes of input and exit coordinates cancel from $D$ and a change of join coordinates conjugates it, with the cost matrices transformed by congruence. Power readings require a calibrated norm. Exact zero transmission of the complete matrix along even one nonzero input is impossible for finite regular coefficients. With noise, arbitrarily small positive transmission can imitate zero.

## What power alone tests in one complex mode

Suppose only the individual power ratios $L_i=|F_i|^2,\ R_j=|G_j|^2$ and $T_{ij}=|H_{ij}|^2$ are known and strictly positive. In the scalar case $D$ must be positive real. Therefore

$$
 r_{ij}=\sqrt{L_iR_j/T_{ij}}-1=c_i p_j,\quad c_i=1/K_i>0,\quad p_j=P_j\ge0 .
$$

For a complete rectangular array this factorization is equivalent to every nonzero column being strictly positive and proportional to the same positive vector. All-zero data for $r$ are allowed. It is sufficient by choosing all transmissions positive real and using the construction. If phases are measured, the joined phase must also equal the sum of individual phases modulo $2\pi$. A zero row alongside a positive entry elsewhere shows why vanishing minors alone are insufficient.

For two settings on each side with positive entries a single equality suffices, $r_{11}r_{22}=r_{12}r_{21}$. For instance take $c_1=1$, $p_j=r_{1j}$ and $c_2=r_{21}/r_{11}$. Any three positive entries can be explained. With an arbitrary pair-dependent cost or a hidden field at the join the shared factorization need not hold.

## What lossless transmission forces

Even the determinant gives the restriction

$$
 \frac{|\det H_{ij}|}{|\det G_j|\,|\det F_i|}
 =\prod_a (1+\lambda_a)^{-1}\le1,\qquad
 \lambda_a=\operatorname{eig}_a(K_i^{-1/2}P_jK_i^{-1/2}).
$$

Equality holds precisely when $P_j=0$. Thus lossless isolated and joined transfer on the **full mode space** forces zero optimal cost for every entry of each downstream section. Both nonnegative terms must vanish almost everywhere on those minimizing paths. The first gives $x(s)=S(s)x(0)$. Applying the second to a finite basis and using invertibility of $S(s)$ gives $W(s)=0$ almost everywhere. No corresponding claim follows for a piece tested only upstream. Conversely $W_j=0$ gives the ordinary composition with that section.

If the determinant ratio is at least $1-\epsilon>0$, each $\lambda_a\le\epsilon/(1-\epsilon)$. This bounds a penalty **relative to** the upstream stiffness. An arbitrarily stiff first section can hide a finite penalty. Absolute scale is invisible. A single lossless map in isolation is insufficient. The right-module construction above can give a unitary exit even with nonzero $W$.

With $W=0$ the minimum just enforces $\dot x=Ax$. Conservation at every interior length gives $A^\dagger+A=0$ by differentiating $S^\dagger S=I$. An isolated unitary exit at one length cannot guarantee interior conservation. A drift without a phase preference, $A=0$, gives no change whatsoever in this limit. Taking $A=-iH$ for a chosen Hermitian frequency matrix gives standard wave propagation with that matrix supplied. A known least-squares representation has been recovered. Neither $H$ nor an action spacing has been deduced.

This proof concerns a regular positive velocity cost on amplitudes with a free terminal field and a fixed interval. It has no general implication for a stationary signed optical action, first-arrival geometry, normalized ray constraints or a theory with other data at future boundaries.
