# Sharp canonical completion from two power profiles

[Reader](blankphase.md) · [Checks](blankphase-check.md) · [Literature and protocol](blankphase-protocol.md)

## Inputs and predictions

Use $m$ canonical real pairs, Euclidean metric in action coordinates, $J(x,y)=(-y,x)$ and $\Omega(u,v)=(Ju)\cdot v$. For the classical energy reading assume equal angular frequencies $\omega$ and equal normalization so energy is proportional to $\omega$ times squared length. Allow a pump. Use one fixed homogeneous real symplectic map $S$ on **all** modes, with complete outputs partitioned into nonempty groups of whole pairs. No coherent offsets. Take a unit $e$ and its quarter-turn $Je$, with outgoing columns $u=Se,v=SJe$. Put

$$
A=\|u\|^2,\quad B=\|v\|^2,\quad M=(A+B)/2,\quad
p_i=\|u_i\|^2/A,\quad q_i=\|v_i\|^2/B,\quad H=\sum_i\sqrt{p_iq_i}.
$$

Powers of coherent probes in the quantum version mean the increments of the mean photon numbers above a common blank, divided by the calibrated input mean. Let $N_0$ denote **total mean photons** at the outputs on vacuum with the same Gaussian unitary. It is distinct from the classical action of Note 12. Then

$$
\sqrt{AB}\,H\ge1,\qquad M\ge 1/H,\qquad
N_0\ \ge\ \frac{M+\sqrt{1+AB(1-H^2)}-2}{2}\ \ge\ 1/H-1 .
$$

The first condition is also sufficient for the given gains and profiles. The strongest displayed blank bound is attained for every feasible choice. For profiles alone both minima are attained together. Disjoint profiles are impossible for any finite canonical gain.

## Area constraint

Identify each real pair with a complex coordinate to compute lengths and areas. For $L=u\cdot v$, the complex inner product has real part $L$ and imaginary part $\Omega(u,v)=1$. Grouped Cauchy–Schwarz gives

$$
1+L^2\le ABH^2,\qquad
t^2:=AB-L^2\ge1+AB(1-H^2).
$$

Here $t$ is the Euclidean area of the output parallelogram. The first two gain bounds follow. At $A=B=1$ equality forces $v=Ju$ directly from $\Omega=1$. If there can be no gain on **any** input, all these pairs must have unit length and $SJ=JS$. This recovers the standard passive result. Energy balance without the canonical condition permits a real orthogonal permutation that interchanges just two momentum coordinates while keeping both positions fixed. It can send the two inputs to disjoint ports. A canonical map without the gain condition can instead use a pump.

## Cost of completing the other columns

Take a passive input basis beginning with $e,Je$. Gaussian vacuum has covariance $I/2$ with dimensionless quadratures obeying $[x_j,y_j]=i$. Its outgoing covariance is $SS^\top/2$. Summing $(x_j^2+y_j^2-1)/2$ gives

$$
N_0=(\|S\|_F^2-2m)/4 .
$$

This is the conventional quantum step. For a coherent input with mean vector $\sqrt{2n}\, e$, the covariance stays the same as for vacuum and the extra output photon means are $n\|u_i\|^2$. The classical homogeneous map emits zero from an exact zero input.

Write $E=u/\sqrt A$ and $z=\sqrt A(v-(E\cdot v)E)-JE$. Then $z$ is perpendicular to $E,JE$ and has norm $g=\sqrt{t^2-1}$. For $g>0$ put $W=z/g$. The span of the two columns is the span of $E,JE+gW$. The other columns must lie in its symplectic complement. In the four-dimensional block spanned by $E,JE,W,JW$ that complement has orthonormal basis

$$
W,\qquad Z=(JW+gE)/t,\qquad \Omega(W,Z)=1/t .
$$

The other $m-2$ pairs can be ordinary orthonormal canonical pairs perpendicular to this block. In these coordinates the remaining square matrix $C$ of columns satisfies $C^\top K C=J_{\rm rest}$ with $K$ the matrix of $J_{\rm rest}$ scaled by $1/t$ on the first pair. Inverting, $C J_{\rm rest} C^\top=-K^{-1}$, with corresponding scale $t$ on the first pair and one on the others. The absolute symplectic product of two rows is at most half the sum of their squared lengths. Thus

$$
\|C\|_F^2\ge 2t+2(m-2).
$$

Equality is achieved by taking $\sqrt t W,\sqrt t Z$ and the other ordinary pairs. When $g=0$ the complement is an ordinary complex subspace and its minimum squared norm is $2(m-1)$, also valid for one mode. This gives $N_0\ge(M+t-2)/2$. It is a two-column realization of the [Gaussian marginal constraint](blankphase-protocol.md).

## All equalities are possible

Use one complex coordinate per group and set $u_i=\sqrt{A p_i}, v_i=e^{i\gamma}\sqrt{B q_i}$ with $\sin\gamma=1/(\sqrt{AB}H)$. This preserves the required symplectic product and makes both overlap estimates equalities. The completion just given attains the cost. If the gains are unrecorded, $A=B=1/H$ minimizes both $M$ and $t$, each equal to $1/H$. For the 75/25 exchange, $H=\sqrt3/2$. An ideal amplifier must supply at least $(2/\sqrt3-1)$ times the input signal energy on average over the two phases, plus the separately predicted vacuum contribution in the quantum case. This is an output energy balance, without a model of pump efficiency.

The two profiles miss changes of strength that leave the normalized split fixed. A single-mode stretch by two with reciprocal compression gives $H=1$, $A=4,B=1/4$. The stronger bound gives $N_0=9/16$, while the profile-only bound vanishes. The assumptions of a common linear map, a resolved phase reference, a complete collection of modes and a quadratic energy readout do real work.
