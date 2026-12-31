# One turn, a sharp matrix bound and a conditional counting law

[Reader](oneturnmatrix.md) · [Checks](oneturnmatrix-check.md) · [Literature and protocol](oneturnmatrix-protocol.md)

### Surface and observables

Use smooth $m\times m$ unitary $U(z)=\sum_n U_n z^n$ on $|z|=1$, with $z=e^{i\theta}$ the positive orientation. In the filled-edge convention one may take $\theta=-\Omega t$ so positive shifts raise energy. Put
$$
 X=\sum_{n>0} nU_nU_n^\dagger,\quad Y=\sum_{n<0}|n|U_nU_n^\dagger,\quad
 A=X-Y,\quad F=\operatorname{tr}(X+Y).
$$
If $W$ extends $U$ harmonically entry by entry, $F=\int_{\mathbb D}\|\nabla W\|_F^2\,d^2z/(2\pi)$ is the least cost of any filling with this boundary. Integrate each $r^{|n|}e^{in\theta}$ and use orthogonality of the harmonic extension to zero-boundary perturbations. No unitary filling is required or possible continuously at nonzero winding. This normalization is twice that in [41A](onepole-proof.md).

We have $A=\int(\partial_\theta U)U^\dagger d\theta/(2\pi i)$. It is Hermitian with trace the winding of $\det U$ by Jacobi's formula. The signed row circulations in any fixed output frame $L$ are $\operatorname{diag}(LAL^\dagger)$. Both $A$ and $F$ are unchanged under disk automorphisms of the parameter by change of variables and two-dimensional conformal invariance. Thus so are $X,Y$ as regards their traces. In fact the entire matrices are invariant, by applying the row cost to every linear combination of rows. Physical energy at a specified clock speed need not be invariant.

Assume determinant winding one. Then $F=1+\delta$, $\operatorname{tr}Y=\delta/2$, $\operatorname{tr}X=1+\delta/2$. The sharp conclusion for signed means is
$$
 \boxed{\min_{\|v\|=1}\tfrac12\|A-vv^\dagger\|_1\le\delta}
$$
where the norm is the sum of singular values. A single choice works for all fixed output frames. Signed circulations need not be positive. The inequality bounds their diagonal errors even then.

### A zero chooses a row

If $W$ were nonsingular everywhere, its determinant would extend the boundary to a disk avoiding zero, contradicting the winding. Move any singular point to the origin by a disk automorphism. In this chart write the coefficients as $V_n$. The constant $V_0$ is now singular because the composed extension is harmonic and its central value equals its mean. Choose a unit left null vector $u$ of $V_0$. Pointwise unitarity and Parseval give

$$
 \sum_{n\ne0}\|V_n^\dagger u\|^2=1,\qquad
 u^\dagger X u\ge1-\sum_{n<0}\|V_n^\dagger u\|^2\ge1-\delta/2.
$$

The sum of the eigenvalues of $X$ below its largest, counting multiplicities, is therefore at most $\delta$. As $A\le X$, the sum of positive eigenvalues of $A$ excluding the largest is at most $\delta$ by the eigenvalue variational principle. Its total negative mass is at most $\operatorname{tr}Y=\delta/2$. For a top eigenvector $v$ of $A$ the half trace norm in the box equals the greater of these two masses, since $\operatorname{tr}A=1$. A diagonal in any basis has no larger absolute sum by the triangle inequality. The same trace estimate applies to all coarse grainings. This argument needs neither particle statistics nor a gap in a temporal spectrum.

### What the boundary itself looks like

At $\delta=0$ all cost is in the chosen row, and that row uses only harmonic $+1$. Therefore $V(z)=L\operatorname{diag}(z,1,\ldots,1)R$ for constant unitaries $L,R$, by completing the turning row with the constant orthogonal rows. Undoing the chart replaces $z$ by a disk automorphism. This is the established single Blaschke–Potapov factor. The direction $L e_1$ is free. It gives $A=L e_1 e_1^\dagger L^\dagger$ and the weights in the example.

Even away from equality we obtain an estimate on the drive modulo constant terms. The total row weight at negative frequencies is at most $\delta/2$. Its weight at $n\ge2$ is at most $\delta$ because the full cost exceeds that row's unit mass by only $\delta$. Thus $\|V_1^\dagger u\|^2\ge(1-3\delta/2)_+$. Choose an exact minimum $V_*$ with first harmonic $u w^\dagger$, $w$ the normalized $V_1^\dagger u$ or any unit vector if zero. Then in the same harmonic seminorm
$$
 F(V-V_*)=2+\delta-2\|V_1^\dagger u\|
 \le 2+\delta-2\sqrt{(1-3\delta/2)_+}\le4\delta .
$$
The final step uses $\sqrt{1-s}\ge1-s$ for $0\le s\le1$ and $2+\delta\le4\delta$ above that regime. Pull back the minimum to the original chart. This is a bound on oscillatory components. It gives no uniform-in-time approximation.

### Add the filled fermion premise explicitly

In the ideal [32O](../Receivers/leviton-proof.md) free sea with every negative mode filled in every channel, $X$ is the channel matrix of mean positive occupations, traced over temporal modes. $Y$ gives the missing negative occupations in the same one-particle frame. A positive shift $n$ crosses $n$ filled levels and the negative shifts count holes by the complementary projector. Net particle number is one on every record. Indeed the two diagonal blocks of the occupied projector pair all fractional occupations with complementary vacancies as in 32O, leaving a fixed difference of occupied and empty integer modes equal to the trace difference. This step assumes the Slater law, an ideal sharp edge and the reservoir convention for the infinite sea.

Disk reparametrization here is a coordinate change on the occupied and empty spaces. Composition with the automorphism weighted by a holomorphic square root of its derivative preserves boundary norm by change of variables, maps the analytic Hardy space onto itself, and preserves its orthogonal complement. It intertwines multiplication by the two boundary descriptions and commutes with constant channel rotations. Counts summed over temporal modes are unchanged. The energy resolved in actual clock coordinates is a separate observable.

In the centered chart the probability of occupation of the lowest positive orbital (index zero) in direction $u$ equals $\sum_{n>0}\|V_n^\dagger u\|^2\ge1-\delta/2$. The probability of a hole anywhere is at most $\operatorname{tr}Y=\delta/2$. Both checks commute. With probability at least $1-\delta$ the only excess particle is in that orbital and there are no holes. Equivalently the squared overlap with that reference configuration is at least $1-\delta$.

Trace out time in the one-particle, no-hole sector **without dividing by its probability**, to obtain a channel matrix $D$. Its top eigenvalue is at least $1-\delta$. Include a separate invalid symbol of probability $1-\operatorname{tr}D$ for every other count pattern. The trace distance of this enlarged state from one particle in a top direction of $D$ is $1-\lambda_{\max}(D)\le\delta$. This bounds the total variation of all such channel readouts. The top directions of $D$ and $A$ need not have been independently identified in an experiment. The row estimate alone would give a weaker square-root bound for arbitrary coherent measurements of the full state.

### Sharpness and failure of local integer circulation

For $0\le x\le1/4$ write $c=\sqrt{1-x},s=\sqrt x$ and take
$$
 U(z)=\begin{pmatrix}cz&-s z^{-1}\\s z^2&c\end{pmatrix}.
$$
Its determinant is $z$, $F=1+2x$, $A=\operatorname{diag}(1-2x,2x)$. No rank-one projector can be closer than $2x$ in half trace norm, by testing the projector itself against $A$ of largest eigenvalue $1-2x$. The boxed constant is sharp. For the sea, input modes $(1,j),(2,j+2)$ feed $(1,j+1),(2,j+2)$. Only $j=-2,-1$ have single occupation before mixing. The first pair leaves a hole with probability $x$. With no hole, the second gives channel weights $1-x,x$ in two orthogonal temporal modes. Thus $\lambda_{\max}(D)=(1-x)^2$ and the counting constant is also sharp to first order. Rotating the output by a fixed splitter preserves both bounds.

A negative spectator circulation is possible by putting a separate opposite-frequency rotation on two spare channels. Reversal flips $A$ and preserves $F$. Two independent positive turns give $F=2$ and rank two. A constant mixer has zero cost and zero turn. Real rescaling $U\mapsto2U$ leaves the unitary domain. Rescaling a physical input field by two leaves this entire mixer calculation unchanged and multiplies its quadratic incident action by four. To equate $F$ with a physical action one would still need a dimensional coefficient. No local rule for a whole optical payment has followed.
