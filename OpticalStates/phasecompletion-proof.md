# A five-phase completion theorem

[Reader](phasecompletion.md) · [Protocol](phasecompletion-protocol.md) · [Checks](phasecompletion-check.md)

## Claim

In the [planar model](freecurves-proof.md), suppose each of the five pure inputs at $t_j=2\pi j/5$ has a three-qubit density matrix giving all its local sign probabilities on the real $Z,X$ circles. Matrices may be chosen independently. Then the simultaneous rotation average of the whole table is realizable by a trace-preserving quantum channel from one qubit to three. In particular:

* The set of attainable rotation-invariant linear scores, including the joint region of $R,C$, coincides with the quantum region. At $C=0$ this restores $R\le(1+\sqrt{10})/9$ and the [known attaining example](zeropair-proof.md).
* If the table is rotation covariant, the complete table has a channel realization. In that case even one phase with a state completion suffices, since the other phases can be produced by rotations.

The claims concern the input disk and these planar local tests. No constraint on the physical channel away from that disk is inferred.

## Align five states

Write $U_t$ for the tensor cube of the real rotation through half-angle $t/2$ on a two-component column. It rotates a $Z,X$ question through $t$ under conjugation. Replace each matrix by its real part, which is still a density matrix because it averages the matrix with its complex conjugate. This preserves all measured rates.

Set
$$A=\tfrac15\sum_j U_{-t_j}\operatorname{Re}(\rho_j)U_{-t_j}^{T},\qquad \rho(t)=U_t A U_t^T.$$
For arbitrary questions at input angle zero, the expectation in $A$ is the mean of the original rates with input and three questions rotated together. Each of the four vector slots is separately affine. The angular degree is therefore at most four. Five equally spaced samples integrate that expression exactly. By rotation, the orbit of $A$ gives the continuous simultaneous rotation average at every pure input. This argument requires no measurable choice of a continuum of completions.

## The unmeasured terms

Expand $\rho(t)$ in Pauli strings. Coefficients involving just $I,X,Z$ come from the rotation-averaged table and therefore are affine in the input vector $(\cos t,\sin t)$. A real symmetric matrix has zero coefficients on strings with an odd number of $Y$ factors. Any remaining unobserved string contains two $Y$ factors. Each is invariant under this rotation. Only one site remains, and it is either invariant or rotates once. Hence **the full matrix** is of the form $A_0+A_1\cos t+A_2\sin t$, with no higher harmonics.

## Complete the input map

Put $r=(r_0,r_1)$ real and define
$$Q(r)=(r_0^2+r_1^2)A_0+(r_0^2-r_1^2)A_1+2r_0r_1 A_2.$$
For a unit vector $r=(\cos(t/2),\sin(t/2))$ this is $\rho(t)$. Thus $y^TQ(r)y\ge0$ for every real $r,y$ by homogeneity. By [Calderón's theorem](phasecompletion-protocol.md) with dimensions 2 and 8 the biquadratic form is a sum of bilinear squares $\sum_l (y^T K_l r)^2$ with real matrices $K_l$. Equality on all $y$ gives $Q(r)=\sum_l K_l rr^T K_l^T$. Taking traces for all $r$ gives $\sum_l K_l^T K_l=I$. These real Kraus matrices define a quantum channel also on complex states. Conversely a channel gives state completions at every phase. This establishes the score equivalence.

## Limits

An orbit-averaged channel can erase genuine angular preferences of an original experiment. The proof does not provide a channel fitting that unaveraged input-output table. For four readers the real positive matrix $(I+0.6\,Y\otimes Y\otimes Z\otimes Z)/16$ has completely flat measured planar statistics but its orbit contains a second harmonic. This breaks the argument for an arbitrary completion. The same flat observations have a constant completion, so this example alone does not refute a four-reader existence theorem.
