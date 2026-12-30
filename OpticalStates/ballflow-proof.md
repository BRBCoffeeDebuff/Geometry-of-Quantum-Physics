# 43V · Four-ball identity, linearized rate and stalled flow

[Physical picture](ballflow.md) · [Prior results and frozen comparison](ballflow-protocol.md) · [Numerics](ballflow-check.md)

## A quadratic form on programs

Use normalized surface measure on $S^3\subset\mathbb C^2$ and real parts of Hermitian inner products for variations. Let $F:S^3\to S^{2D-1}$ be smooth. In each Haar-random basis take the sum of the absolute integer frequencies of the two input phase rotations, weighted by the squared norms of the vector Fourier coefficients. Average over uniform inputs and bases as in [43R](oneport-proof.md). Denote the resulting dimensionless form by $C=\langle F,A F\rangle$. Its definition treats the outputs as amplitudes with a fixed coherent convention. We impose $F(e^{it}g)=e^{it}F(g)$ throughout the proposed evolution.

Here is the spectrum **before** this restriction. In the sphere harmonics of bidegree $(p,q)$ in $g,\bar g$, put $\ell=p+q$ and $d=p-q$. The diagonal weights are $(r,d-r)$, $-q\le r\le p$, each once. Indeed subtract the weights of bidegree $(p-1,q-1)$ multiplied by $|g|^2$ from the full monomials. The remaining representation is irreducible under $U(2)$, the spin $\ell/2$ representation with central weight $d$ as in [43S](twomix-proof.md). The invariant average acts by its trace divided by dimension. Thus

$$
 A_{p,q}=\frac{\sum_{r=-q}^p(|r|+|d-r|)}{\ell+1}
 =\frac{p(p+1)+q(q+1)}{\ell+1}
 =\frac{\ell+1}2+\frac{d^2-1}{2(\ell+1)} .
$$

Let $\Lambda$ be the outward normal derivative after harmonic extension to the unit four-ball, with **free interior norm**. A degree $\ell$ harmonic extends by $r^\ell$ times its angular function, so $\Lambda$ has eigenvalue $\ell$. Green's identity and the zero-boundary orthogonality of variations give, in the $d=1$ sector,

$$
 A=(I+\Lambda)/2,\qquad
 C=\tfrac12+\frac1{2|S^3|}\min_{U|_{S^3}=F}\int_{B^4}|\nabla U|^2.
$$

The same works for $d=-1$. It fails for a constant, which costs zero. The normalized Hopf vector $(2\bar x y,|x|^2-|y|^2)$ lies in $(1,1)$ and costs $4/3$ in place of $3/2$. All sums extend by the quadratic form norm where finite.

## Projected evolution

Write $P_F v=v-F\operatorname{Re}(F^\dagger v)$. In calibrated adaptation time $\tau$ use the negative constrained gradient of $C/2$,

$$
 \dot F=-P_F A F=-P_F\Lambda F/2,\qquad
 \dot C=-2\int|\dot F|^2 .
$$

The vector field respects the common character by equivariance and pointwise length by projection. All differential claims apply to smooth solutions in that sector. No general existence, global regularity or convergence theorem is used. Eliminating the interior at each instant prescribes quasistatic coupling across all settings.

The minimum is one, attained exactly at complex isometries $F=Ug$, since $A_{q+1,q}=q+1$ and a linear map of unit norm on the sphere is isometric. For tangent variations $h$, differentiating the length constraint twice yields the Hessian of $C/2$,

$$
 Q(h)=\langle h,(A-I)h\rangle=\sum_{q\ge1}q\|h_{q+1,q}\|_2^2 .
$$

Its kernel consists of $Lg$ with $U^\dagger L+L^\dagger U=0$, the tangent space to isometries. On the real orthogonal complement of this kernel, the linear harmonic of $h$ is $UH g$ with $H$ Hermitian. This follows by decomposing $L$ into columns orthogonal to $U$ and a matrix in its range, with the real Hilbert-Schmidt inner product divided by two. For any such $H$,

$$
 \|P_{Ug}UH g\|_2^2
 =\tfrac12\operatorname{tr} H^2-
 \frac{\operatorname{tr} H^2+(\operatorname{tr}H)^2}{6}
 \le \tfrac23 \|UH g\|_2^2 .
$$

Diagonalize and integrate the uniform share $|x|^2$ on $[0,1]$. Since $h$ is tangent, pairing it with its linear harmonic equals pairing it with this projection. Cauchy-Schwarz bounds the squared norm of its linear part by $2\|h\|_2^2/3$. Hence $Q(h)\ge\|h\|_2^2/3$. Equality occurs at $h=P_{Ug}UH g$ for traceless nonzero $H$. It is orthogonal to the kernel, has only linear and cubic terms, and its linear projection is $(2/3)UH g$ by polarization of the displayed identity. The **linearized** flow therefore decays in norm at least as fast as $e^{-\tau/3}$ off rotations. This does not prove nonlinear stability.

## Exact failure of universal convergence

For $g=(x,y)$ take

$$
 Z(g)=(-\sqrt3\,x^2\bar y,\ x(|x|^2-2|y|^2),\
 y(2|x|^2-|y|^2),\ \sqrt3\,y^2\bar x).
$$

Expansion gives $|Z|^2=(|x|^2+|y|^2)^3$. Applying $\partial_x\partial_{\bar x}+\partial_y\partial_{\bar y}$ kills each component. Use the six-output program $F=(\sqrt{1-p}\,g,\sqrt p\,Z)$, $0\le p\le1$. The two blocks have $A$ eigenvalues one and two. The multiplier $\operatorname{Re} F^\dagger AF=1+p$ is spatially constant. Substitution gives

$$
 C=1+p,\qquad \dot p=-2p(1-p),\qquad
 p(\tau)=\frac{p(0)}{p(0)+(1-p(0))e^{2\tau}} .
$$

Thus $p=1$ is a smooth stationary nonminimum. The mean probability outside the two unit shifts is $p/2$ by [43R](oneport-proof.md), or directly by integrating $3p|xy|^2$ in the coordinate basis. This integral is basis independent since $Z$ is the normalized symmetric product of $g,g,(-\bar y,\bar x)$, transforming by a constant unitary and determinant phase under a mixer. Reversing the flow reverses time on this family. Dropping the projection in $-\Lambda F/2$ gives total mass $(1-p(0))e^{-\tau}+p(0)e^{-3\tau}$. Renormalizing afterward would conceal this loss.
