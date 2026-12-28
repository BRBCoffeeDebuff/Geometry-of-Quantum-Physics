# 29D · From a single ray to a plane of displacements

[What to measure](order.md) · [Precedents and test design](order-protocol.md) · [Simulation](order.py)

Imagine the same loop applied to two nearly identical waves. If it returns each wave exactly, a different phase for each would change their overlap. A lossless operation cannot do that. This observation connects a phase on one prepared wave to a phase on many waves.

## 1. An exact implication

Let $X(x),Y(y)$ be strongly continuous unitary groups on the real line, each with its own addition law. Use negative settings for inverses. The Hilbert space can be infinite dimensional. Always prepare the same unit vector $\psi$. Compare the same operations in two orders, with no additional order-dependent phase. In the convention linear in the second argument define

$$
z(x,y)=\langle X(x)Y(y)\psi,Y(y)X(x)\psi\rangle
      =\langle\psi,W(x,y)\psi\rangle,\qquad
W=Y(-y)X(-x)Y(y)X(x).
$$

**Proposition.** If $|z(x,y)|=1$ for all real x,y then for a single real $\kappa$,

$$
Y(y)X(x)=e^{i\kappa xy}X(x)Y(y)
$$

on the closed linear span of all finite products applied to $\psi$. Conversely this relation implies the stated contrast. Zero is an allowed slope. Here $xy$ has units of knob area and $\kappa$ is radians per unit area.

**Proof.** Equality in Cauchy–Schwarz gives $Y(y)X(x)\psi=\lambda(x,y)X(x)Y(y)\psi$, with $\lambda=z$. Fix x,y. Direct substitution of the relation **on the initial state** for the pairs $(x+a,y),(a,y)$ and then for $(x,y+b),(x,b)$ gives

$$
\begin{aligned}
W X(a)\psi &= \lambda(x+a,y)\overline{\lambda(a,y)}X(a)\psi,\\
W Y(b)\psi &= \lambda(x,y+b)\overline{\lambda(x,b)}Y(b)\psi .
\end{aligned}
$$

For instance $Y(y)X(x)X(a)\psi$ and $X(x)Y(y)X(a)\psi$ equal the same vector $X(x+a)Y(y)\psi$ multiplied respectively by the first two phases in the ratio. For the second line, replace $X(x)Y(b)\psi$ by $\overline{\lambda(x,b)}Y(b)X(x)\psi$ before adding the two y pushes.

Two eigenvectors of the same unitary with nonzero overlap have the same eigenvalue, by preservation of inner products. Neighbouring points along either continuous curve of unit vectors have nonzero overlap. Each eigenvalue is therefore locally constant, hence constant on the whole connected curve. Its value at zero is $\lambda(x,y)$. Both ratios above equal this value. Thus $\lambda$ is multiplicative in each argument.

Strong continuity gives a continuous phase lift $\phi$ on the simply connected plane fixed by $\phi(0,0)=0$. It vanishes on the axes. Either additive defect of $\phi$ is a continuous integer multiple of $2\pi$, zero when one step is zero. Both vanish everywhere. Continuity of the real additive functions gives $\phi(x,y)=\kappa xy$.

Finally set $v(a,b)=X(a)Y(b)\psi$. The only moves needed are

$$
X(x)v(a,b)=v(a+x,b),\qquad
Y(y)v(a,b)=\overline{\lambda(a,b)}\lambda(a,b+y)v(a,b+y)
=e^{i\kappa ay}v(a,b+y).
$$

The second equality uses the two orders on $\psi$ twice. These moves generate the entire accessible span and verify the claimed relation on every $v(a,b)$. Extend by linearity and continuity. The converse follows by substitution. ∎

With $u=(x,y)$ define $D(u)=e^{i\kappa xy/2}X(x)Y(y)$. The exponent in $D(u)D(v)$ relative to $D(u+v)$ is $-i\kappa(u_1v_2-u_2v_1)/2$, the sign in [29A](loop-proof.md). The chronological loop right, up, left, down gives $+\kappa xy$. Reversing either axis reverses its sign. Scalar rephasings of the individual pulses cancel from z. A phase inserted into only one order need not cancel.

**Local version.** On a box $[-A,A]\times[-B,B]$ with $A,B>0$, the allowed a for fixed x is the intersection of two intervals containing zero, and similarly for b. The same argument gives local additivity. Rational subdivisions of each interval and continuity again give $\phi=\kappa xy$ on the box. The two moves are valid when the required corners remain in the box. This does not propagate to arbitrary strings of small steps with large cumulative offsets.

## 2. Failure modes

* **Disconnected controls.** On the integer lattice take $X(n)|j\rangle=|j+n\rangle$, $Y(y)|j\rangle=e^{iyj^2}|j\rangle$ and input $|0\rangle$. Every fringe has modulus one with phase $yn^2$. Adjacent translated states are orthogonal. The proof loses the connection between eigenvalues.
* **Bad scale.** Replace each physical translation x of a regular pair by $x+x^3$ in the displayed control coordinate. Every order still gives perfect contrast with a nonlinear phase. Same-axis pushes no longer add in the reported units. A commuting pair also gives perfect contrast with zero slope.
* **Finite window.** On the real line let $(X(x)f)(q)=f(q-x)$ and $(Y(y)f)(q)=e^{iyh(q)}f(q)$. Both obey the exact group assumptions for any finite real measurable h. On a unit-width input centered at zero the fringe is the average of $\exp(iy[h(q+x)-h(q)])$ over the illuminated q, weighted by its initial intensity. Choose $h(q)=\kappa q$ on $|q|\le A+1/2$ and add $(|q|-A-1/2)_+^2$ elsewhere. All $|x|\le A$ and **all y** give the perfect area law. At $x>A+1$ the phase varies across the entire beam for any nonzero y. The triangle inequality is strict for nonzero input width. This also defeats extrapolation from any finite sample.
* **Regular grid.** For uniform intensity on $[-1/2,1/2]$ use $h(q)=\kappa q+\beta\sin(2\pi q)$. The sine difference is $2\sin(\pi x)\cos(2\pi q+\pi x)$. Integrating one full period gives $z=e^{i\kappa xy}J_0(2\beta y\sin(\pi x))$. Every integer x passes, even if the vertical axis is scanned continuously. In fact the integer relation holds on every state. At half a step and $y=1,\beta=1.20$ the residual visibility is about .002508. Integer grids can even alias the slope if both axes are sampled only at integers.
* **No global norm guarantee.** Superpose two orthogonal sectors of weights $1-w,w$, with ideal slopes $\kappa\ne0$ and zero respectively. The dark probability against the first law is at most w for all settings. A loop with $\kappa xy=\pi$ separates the two components exactly by adding or subtracting the returned vector. Both components therefore belong to the closed accessible linear span for any $0<w<1$. The commutation error there has operator norm 2. This is why we bound operations on the prepared input below. Cancellations in a normalized linear combination can magnify arbitrarily small errors.

## 3. A finite comparison without extrapolation

Use an independently fixed slope, even a wrong one. Measure the nominally dark port after phase compensation,

$$
p(a,b)=\frac{1-\mathrm{Re}(e^{-i\kappa ab}z(a,b))}{2}
=\frac{\|Y(b)X(a)\psi-e^{i\kappa ab}X(a)Y(b)\psi\|^2}{4}.
$$

Starting at zero, record the current horizontal and vertical offsets $(a,b)$ before every vertical step t. The second move in section 1 now costs at most $2\sqrt{p(a,b)}+2\sqrt{p(a,b+t)}$ in norm, by using exactly those two imperfect substitutions. Horizontal moves remain exact. Unitarity preserves any accumulated error. The predicted final vector is $v(a_f,b_f)$ times the phase $\kappa\sum at$ in radians. For a closed path the sum is its oriented area, counted with multiplicity. A bypass measurement after removing that phase therefore obeys

$$
p_{\rm path}\ \le\
\min\left(1,\left[\sum_{\text{vertical steps}}
\left(\sqrt{p(a,b)}+\sqrt{p(a,b+t)}\right)\right]^2\right).
$$

Measured upper confidence limits may replace the individual p's if they hold simultaneously, for instance by a Bonferroni allocation over distinct corners. A laboratory rejection would need a separate lower confidence limit at the path, with shared systematics included. A small bias in dark probability can be expensive here because the square roots add.

## 4. What near-perfect contrast alone buys locally

This supplementary bound assumes a continuum of controls. It answers a different question from the finite test. Assume $|z|\ge V>0$ on the box and positive lower bounds $\eta_x,\eta_y$ for $|\langle\psi,X(a)\psi\rangle|,|\langle\psi,Y(b)\psi\rangle|$ throughout the respective intervals. Put

$$
\lambda=z/|z|,\quad \epsilon=\sqrt{2(1-V)},\qquad
\delta_j=2\arcsin\!\left(\frac{3\epsilon}{2\eta_j}\right),\qquad
3\epsilon<2\min_j\eta_j .
$$

Take the continuous phase lift of $\lambda$ with zero at the origin and $\kappa_*=\phi(A,B)/(AB)$. Then

$$
|\phi(x,y)-\kappa_*xy|\le 3\delta_x+3\delta_y.
$$

To see this, the first substitution on $\psi$ has error at most $\epsilon$. Each eigenvector equation on a shifted state costs at most $2\epsilon$. If the shifted phase ratio is r, preservation of the overlap with $\psi$ gives $|r-\lambda(x,y)|\eta_j\le3\epsilon$ by replacing one output vector at a time. Thus the additive defect of the lift is within $\delta_j<\pi$ of a multiple of $2\pi$. The allowed triples with both arguments and their sum in range form a convex set. The multiple stays zero.

Here is an elementary interval estimate. Scale one coordinate to $[-1,1]$, fix the other and subtract the straight line through zero and the positive endpoint. The residual g has the same additive defect at most $\delta$ and $g(0)=g(1)=0$. For $0\le t\le1/2$, $|2g(t)-g(2t)|\le\delta$. For $1/2\le t\le1$, use $t=(1-t)+(2t-1)$ and $1=t+(1-t)$ to get $|2g(t)-g(2t-1)|\le2\delta$. Hence the maximum absolute residual on the positive half satisfies $M\le M/2+\delta$. On the negative half add one defect using $t+(-t)=0$. Apply the resulting $3\delta$ estimate first to x, then to the y dependence at $x=A$. This proves the stated bound. A single corner fringe modulo $2\pi$ does not fix the lift.

For $h(q)=.90q+.05q^2$ and the unit-width uniform input, $z=e^{iy(.90x+.05x^2)}\operatorname{sinc}(.05xy)$, where $\operatorname{sinc}(u)=\sin(u)/u$. At $A=.25,B=.5$ use $V=\operatorname{sinc}(.05AB)$, $\eta_x=1-A$ and $\eta_y=\cos[B(.90/2+.05/4)]$ from the real part of the vertical overlap. The bound is .076666 rad. The actual maximum, at $x=-A,|y|=B$, is .003125 rad. The [sampled check](order-local.csv) is consistent. Here the analytic plate and input established the required uniform bounds. A grid of measured fringes alone could not do that.
