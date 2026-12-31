# Three local probes and two shared receivers

[Picture](vacuumtest.md) · [Screen](vacuumtest-protocol.md) · [Independent checks](vacuumtest-check.md) · [Two-input proof](quantumready-proof.md)

## Statement

Use the tensor product, independence and fixed binary effects of [45Q](quantumready-proof.md). Locally let $v,f,h$ be the unit vectors for the empty, full and half probes. Input pairs are $(f,v),(v,f),(h,h)$, with the obvious site indices. The receivers may share arbitrary quantum memory independent of the probes. Keep the mean $r$ of the two full probabilities, the mean $d$ of the two vacuum probabilities and the balanced double probability $C$. All are dimensionless. Rates are per launch, including failures.

Write
$$
 x=\langle v|f\rangle,\quad y=\langle v|h\rangle,\quad
 A=1-|x|^2,\quad H=1-|y|^2,\quad
 z=\frac{|\langle f|h\rangle-\bar x y|^2}{AH}.
$$
For $AH>0$, $z$ is the squared overlap of $f_0=(f-xv)/\sqrt A$ and $h_0=(h-yv)/\sqrt H$. It depends on a phase as well as three magnitudes. The absolute square is invariant under rephasing any input. For now suppose the geometry is the same at the two sites.

**Exact darkness.** At $d=0$ the entire feasible region for $(r,C)$ is obtained from the two-probe region for $(r_0,C_0)$ at overlap $z$ by $r=A r_0,\ C=H^2C_0$. The following limits follow.

* $r\le A$. At $C=0$ the sharp bound is $2r\le A(2-z)$ even with arbitrary shared quantum memory.
* With classical coordination the sharp lower limit on $C$ for $r\le A$ is $H^2$ times the [45P minimum](halfway-proof.md) for sum $2r/A$ and squared overlap $z$.
* At $z=3/4$ the [certified interval of 45Q](quantumready-proof.md) scales exactly with these factors. For $z\ge3/4$ a valid rounded bound is
$$
 C\ \ge\ H^2 [2r/A-1.393347]_+/2.4 .
$$
This last rounded statement need not be sharp. Brackets with subscript $+$ mean the positive part.

**Proof.** Purify the memory to a unit vector $\psi$, leaving any reference untouched. At each station use the click map $U_i(w)=\sqrt{E_i}(|w\rangle\otimes I)$, implicit identities on spectator systems. This map is linear in $w$ and contractive for unit inputs. Local probabilities are squared norms and $C=\|(U_L(h)\otimes U_R(h))\psi\|^2$. If $d=0$ each local vacuum map kills $\psi$. Operators acting on the other station commute with this action. Expanding every full or half input thus leaves only the scaled complementary vector. Conversely any effects for the complementary probes extend by zero along vacuum. No claim of silence on a memory state outside the support of the experiment is required. Apply the two earlier results. For $z=0,1$ the zero-double bound reduces respectively to $2A,A$. If $A=0$ the full rate is the dark rate. If $H=0$ and darkness is exact then $C=0$. One must not divide by zero in either case.

## Nonzero mean dark response

Let $|x_i|\le X$, $|y_i|\le Y$, $A_i\le A_+$, $H_i\ge H_->0$, $z_i\ge3/4$ on both sides. The nonvacuum full components must exist and $A_+>0$. Then
$$
 L=\frac{[\sqrt r-X\sqrt d]_+^2}{A_+},\qquad
 C\ \ge\
 \left[H_-\sqrt{[2L-1.393347]_+/2.4}-2Y\sqrt d\right]_+^2 .
$$
If $L>1$ the singles already exclude the model.

For the two full amplitudes take the norm of their direct sum divided by $\sqrt2$. The triangle inequality gives $\sqrt r\le \sqrt{A_+ r_0}+X\sqrt d$. Next telescope the product for $C$, replacing first the left and then the right $h$ by its unnormalized component perpendicular to $v$. Both original and replaced local maps are contractions, so
$$
 \sqrt{H_L H_R C_0}\le\sqrt C+Y(\sqrt{d_L}+\sqrt{d_R})\le\sqrt C+2Y\sqrt d .
$$
Apply the 45Q line to the normalized complementary probes, using its channel reduction for higher overlaps. No assumption that a dark event is independent of the other receiver, or that it is classical additive noise, enters either inequality.

**Failed linear correction.** On a basis $v,e$, project onto $\sqrt d\,v+\sqrt{1-d}\,e$. The vacuum probability is $d$ but that on $(v+e)/\sqrt2$ is $1/2+\sqrt{d(1-d)}$. Reversing the relative sign reverses the shift. A uniform $O(d)$ correction to the local response is impossible. This does not establish optimal constants in the two-receiver bound.

**Failed universal increase of overlap.** For $f=(v+e_1)/\sqrt2$, $h=(v+e_2)/\sqrt2$ with orthogonal directions, the raw overlap squared is $1/4$ and the reduced one is zero. The exact-dark feasible region is always a subset of that with unconstrained vacuum behavior. No monotonicity of the reduced angle is needed. Strict improvement is also impossible if both signals were already orthogonal to vacuum.

## Calibrated coherent example

In [boundary action](clock-proof.md) units let $\mu=\mathcal A(f_{\rm wave})/a$. For matched shape, phase and coherent-state convention,
$$
 x=e^{-\mu/2},\quad y=e^{-\mu/4},\quad
 \langle f|h\rangle=e^{-\mu(1-1/\sqrt2)^2/2}.
$$
At $\mu=3.8$, $z=.75398834$, $A=.97762923,H=.85043138$. With $r=.8,d=0$ the entangled-memory lower bound exceeds .07330. The classical sharp value .07631092 (rounded upward) is attainable with shared randomness and therefore an upper bound on the entangled minimum.

For the same inputs **without** imposing darkness, take the two [45P projectors](halfway-proof.md) with balanced probabilities .61 and .115 and swap their assignments by a fair bit. They give mean full rate .8005204 and doubles .07015. Disable both with the small probability needed to reduce the full rate to .8. This gives .0701044 doubles. The new lower bound thus excludes an attainable strategy even if the receivers have entangled memory. It does not merely improve a particular proof.

For $3.79\le\mu\le3.81$ use $X=.151,Y=.389,A_+=.9785,H_-=.849$. A conservative lower bound on $z$ is
$$
 \frac{(e^{-3.81(1-1/\sqrt2)^2/2}-e^{-3(3.79)/4})^2}
 {(1-e^{-3.81})(1-e^{-3.81/2})}>.7516 .
$$
This separately bounds numerator and denominator using monotonicity. The signs can be checked by bounding $1/\sqrt2$ between .70710678 and .70710679 and using adjacent Taylor partial sums through orders 26 and 27 for $e^{-u}$ at $0\le u\le3.81$. These constants assume no unexplained phase or timing label. Otherwise certify the actual Gram data or recalculate the test.
