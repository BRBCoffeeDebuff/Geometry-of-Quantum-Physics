# 39C · Phase transport through an isolated crossing

[Reader](focus.md) · [Scope and literature](focus-protocol.md) · [Prediction](focus-prediction.md) · [Numerics](focus-check.md)

## Reference and statement

Keep [39B](chirp-proof.md), with matched width $B=W$ or widened $B=W+2h\to W$, $h\ge0$. In the frame used there, let $A_g(q)=U_{01}(q)$ be the transition from photon number 1 to 0, including its phase. This removes the free final phase $\exp[-i(q+1)^2T]$ in the original units. The rotation following the drive is identity on the final photon vacuum and has initial phase zero. A scalar dropped separately at each offset would invalidate this comparison.

Take a pure normalized receiver packet with flat momentum density $1/W$ on the band. Use its own input phase for the comparison mode. Apply a phase correction $e^{-if(q)}$ on the outgoing step. The **unconditional** probability for vacuum and the reference mode is
$$
J_g(f)=\left|\frac1W\int_{-W/2}^{W/2} A_g(q)e^{-if(q)}\,dq\right|^2.
$$
Arbitrary phases shared between input and reference cancel. A classical mixture cannot generally replace the pure packet in this projection. It mixes different quasimomenta, falling outside [38Z's equivalence](unwrapped-proof.md#what-repeats). Total step probability $S_g=\langle |A_g|^2\rangle$ is independent of $f$. Here brackets denote uniform averaging.

Put
$$
a=B/2+q,\quad b=B/2-q,\quad \beta=B/T,\quad D_B(q)=a^2/\beta,\qquad
\chi_B(q)=\frac FB\left[\frac12\log(ab)-\log(1-a)\right].
$$

For each fixed interior offset there are unit phases $c_g$ **common to all offsets** such that
$$
A_g(q)=c_g\sqrt{P(W)}\,\exp(iD_B(q)+i\chi_B(q))+o(1),
\qquad P(W)=1-e^{-\pi F/W}.
$$
The remainder goes to zero in band $L^1$ and $L^2$ as well. The endpoints need no assigned logarithm for integrals. Pointwise phase control at the endpoints is not claimed.

## Compare just the two ends

Use $\lambda=r-q$ as time coordinate. The propagator $V(y,x)$ evolves by $i\beta\partial_y V=K_g(y)V$ and is common to the entire family. With $a_0=b_0=B/2$ the identity
$$
V(b,-a)=V(b,b_0)\,V(b_0,-a_0)\,V(-a_0,-a)
$$
holds in either order of each pair of endpoints, using the adjoint for backward evolution. For fixed interior $q$, the left and right extra intervals stay a fixed distance from the crossing. They can be long in physical time. The central propagator, with every detail of the crossing, is identical.

On the negative interval follow the ground eigenstate close to $|1\rangle$, on the positive interval the one close to $|0\rangle$. The [39B estimates](chirp-proof.md#outer-parts) give $O_q(g)$ deviations of the spectral projections from the corresponding bare projections and $O_q(g)$ derivatives with respect to $\lambda$. Use real unit eigenvectors with positive overlap with the corresponding bare state, obtained by projecting that state and normalizing. Their derivatives are $O_q(g)$. An eigenvector times its integrated dynamical phase solves the evolution with residual $i\beta$ times the derivative of the vector. Duhamel thus bounds its propagated norm error by the integral of the derivative norm, $O_q(g)$. There is no phase convention left at the endpoints beyond this error. These estimates hold uniformly in a finite cutoff $M\ge2$, and the [39A limit](band-proof.md#step-4-remove-the-cutoff) transfers the matrix-element comparison.

Let $E_1$ denote the ground energy on the incoming piece, $E_0$ that on the outgoing piece. With $D_n=n(n-1)+2\lambda n$ as before, ordinary second-order perturbation gives
$$
E_1=2\lambda+g^2\left(\frac{1}{2\lambda}-\frac{1}{1+\lambda}\right)+O_q(g^3),
\qquad
E_0=-\frac{g^2}{2\lambda}+O_q(g^3).
$$
Indeed the first-order diagonal vanishes. The squared links from 1 to 0 and 2 are 1 and 2 in units of $g^2$, with denominators $2\lambda$ and $-2(1+\lambda)$. From 0 only the link to 1 occurs. The contour Neumann bounds in 39B have a fixed convergence radius on these extra intervals, so the Taylor remainders are uniform in cutoff. Equivalently integrate $z(z-K_g)^{-1}$ and the projection on a fixed local contour, then divide their bare diagonal elements. The denominator stays bounded away from zero.

Thus $A_g(q)$ agrees up to $O_q(g)$ with $A_g(0)$ times
$$
\exp\left[-\frac{i}{\beta}
\left(\int_{-a}^{-a_0} E_1(\lambda)d\lambda+
\int_{b_0}^{b} E_0(\lambda)d\lambda\right)\right].
$$
The leading integral is $a_0^2-a^2$. The next two use antiderivatives $\tfrac12\log|\lambda|-\log(1+\lambda)$ and $-\tfrac12\log\lambda$. Since $g^2/\beta=F/B$, their total phase is $\chi_B(q)-\chi_B(0)$. Even the integrated cubic remainder is $O_q(g)$. The central amplitude has modulus tending to $\sqrt{P(W)}$ by 39B. Absorb its phase and the two subtracted central terms into $c_g$. Boundedness of both sides gives the norm convergence by domination. This proof never assumes that a small population error implies a small phase error.

## What can restore the wave?

1. **Any translation fails in the limit.** A translation of the receiver coordinate gives $f(q)=xq$ up to a constant. Then $\sup_{x\in\mathbb R}J_g(xq)\to0$. To see this, replace the amplitude using the $L^1$ estimate and replace $e^{i\chi_B}$ by $e^{i\chi_W}$ by domination. Approximate this fixed integrable weight in $L^1$ by a finite step function. On each interval, completing the square gives an integral of $e^{it^2}$ times $\sqrt\beta$, with arbitrary translated endpoints. These integrals are uniformly bounded before multiplying by $\sqrt\beta$, by one integration by parts outside $[-1,1]$. First take $g\to0$, then the approximation error to zero. This covers sequences of translations growing arbitrarily fast.
2. **A period of free motion can help.** $D_B(q)=q^2/\beta+Tq+\mathrm{constant}$. On outgoing momentum $p=q+1$, free propagation for $1/\beta$ adds $-p^2/\beta$ to the phase. A translation with slope $T-2/\beta$ in the subtracted phase completes the correction up to a constant. The reference must be stored or compensated during this additional time. This is a calibrated relative operation. In physical time the duration is $(\hbar/E_0)/\beta$. A translation alone cannot produce the same operation. The limit of $J_g(D_B)$ is $P(W)|\langle e^{i\chi_W}\rangle|^2$, strictly below $P(W)$ since the residual phase is nonconstant.
3. **The analytic correction recovers the limiting mode.** $J_g(D_B+\chi_B)\to P(W)$. If the last term $-(F/B)\log(1-a)$ is dropped, the limit is $P(W)|\langle(1-W/2-q)^{-iF/W}\rangle|^2<P(W)$. Endpoint logarithms are an idealization. One can cap the mask on strips of total width $\delta$ with amplitude penalty at most $2\delta/W$. Accuracy of the quadratic part becomes demanding as $\beta$ decreases. The unrestricted phase-only optimum at finite $g$ is $\langle |A_g|\rangle^2$ by the triangle inequality, attained by subtracting $\arg A_g$ wherever defined. Its difference from $S_g$ is the variance of $|A_g|$. Finite convergence can be slow.

## A comparison that isolates the next state

Compare $q$ and $-q$ after subtracting $Tq$ from each phase. The quadratic part left over is even. Their relative phase approaches, modulo $2\pi$,
$$
\Delta(q)=\frac FW\log\frac{1-W/2+q}{1-W/2-q}.
$$
For the exactly truncated two-state model this phase is **zero at every duration** where both amplitudes are nonzero. Subtract the trace half $\lambda I$ from its generator. The other part is real symmetric with diagonal $(-\lambda,\lambda)$ and coupling $-g$. Changing $q$ to $-q$ reverses and negates the detuning path. Interchanging the states implements negation, while transposition reverses the ordered factors. The new propagator is $XU^tX$ with $X$ the exchange matrix, leaving element 01 unchanged. The removed trace contributes $e^{iTq}$ since the ramp is centered. This proves the exact cancellation. The detuning is assumed independently calibrated. An unknown extra linear slope can mimic a difference for a single pair.

The asymmetry is a conventional virtual transition energy shift. Real final populations at $n\ge2$ vanish in the interior limit, but the phase carried from the intermediate coupling survives. The construction uses a pure packet, a number state and a specified transducer and readout. It supplies no stochastic rule for an individual detector.
