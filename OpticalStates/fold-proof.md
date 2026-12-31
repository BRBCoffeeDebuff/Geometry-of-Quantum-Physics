# 38R · Kinetic regularity, winding and a uniform clock

[Example](fold.md) · [Prior work](fold-protocol.md) · [Optimal cost](fold-price.md) · [Checks](fold-check.md)

## Model and units

Use the circle with angular average $\langle u\rangle=\int_0^{2\pi}u(\theta)d\theta/(2\pi)$. The initial rotor wave is 1. Its momentum in units of $\hbar$ is $P=-i\partial_\theta$ with periodic boundary conditions. The kinetic energy in units $E_0=\hbar^2/(2I)$ is $K=\|P\psi\|^2=\sum_{k\in\mathbb Z} k^2|\psi_k|^2$. Finite mean kinetic energy is exactly membership in the form domain $H^1$ on the circle. This does not require a finite second moment of energy.

Let $n$ be a calibrated nonnegative integer input number. At progress $t\in[0,1]$ apply
$$
\psi_r(\theta)=e^{ir f(\theta)},\qquad r=tn .
$$
A Hamiltonian realizing this model has the free rotor term suspended and interaction $-\hbar \dot t\,G f(\theta)$ in physical time, where $G$ has value $n$. The sign fixes the positive momentum convention. A constant shift of $f$ contributes an optical phase and can be used to set a lower bound on the potential for nonnegative forward rates. The entire phase profile and the suspension are controls. If one keeps only the endpoint unitary, no claim about intermediate energy follows. The free rotor with its kinetic term on is a different evolution.

A blank tests return to the initial state. To give zero blanks for all $n>0$ requires the pushforward of uniform angle by $f$ modulo $2\pi$ to be Haar measure. Indeed all nonzero integer Fourier coefficients must vanish by conjugacy and Fourier uniqueness. On a single interval of length $2\pi$ this is exactly uniform coverage. As in [38Q](spacing-proof.md), the result is a statement about an overlap, not an energy-transfer rule.

## A winding endpoint can hide a singular path

For $f(\theta)=\theta$ on $[0,2\pi)$, the final state is the momentum eigenstate $n$. At a noninteger stage $r$ the [fractional ramp law](fold-protocol.md) is
$$
|\psi_{r,k}|^2=\frac{\sin^2(\pi r)}{\pi^2(r-k)^2}.
$$
The energy diverges linearly with the momentum cutoff. Even the first absolute moment diverges logarithmically. A symmetric principal value of the signed series, as used in fractional angular momentum calculations, is not an ordinary expectation. A final finite energy says nothing about an earlier jump.

More generally an $H^1$-continuous path of unit-modulus waves from 1 cannot end in $e^{in\theta}$ for nonzero $n$. In one dimension $H^1$ embeds continuously into continuous functions, so winding is invariant along the path. This does not exclude a path passing through zeros of the wave, using more components or leaving the finite-energy class.

For a bounded measurable real $f$ the requirement that even one sufficiently small nonzero imprint $e^{ir f}$ have finite energy forces a periodic $H^1$ representative of $f$. Choose $|r|$ times its essential range width strictly below $2\pi$. A single Lipschitz inverse angle is then available on that arc. Composing with it recovers $f$ up to a harmless constant. Thus the regularity assumption below follows from demanding finite energy at every stage of this bounded scalar imprint.

## Minimum mean cost

For periodic real $f\in H^1$,
$$
\langle P\rangle_r=r\langle f'\rangle=0,\qquad K_r=r^2\langle(f')^2\rangle .
$$
The probability density stays uniform. The torque integrated against it vanishes for a periodic potential. Uniformity modulo $2\pi$ requires $\max f-\min f\ge2\pi$. Traversing the ring visits both extrema and returns, giving $\int |f'|\,d\theta\ge4\pi$. Cauchy–Schwarz therefore gives $K_r\ge4r^2$. Equality for nonzero $r$ requires two monotone traversals and $|f'|=2$ almost everywhere. The symmetric triangle works, unique up to translation, reflection and constant shifts.

For $0<\delta<1$ take
$$
f_\delta(\theta)=
\begin{cases}
\theta/(1-\delta),&0\le\theta\le2\pi(1-\delta),\\
(2\pi-\theta)/\delta,&2\pi(1-\delta)<\theta\le2\pi.
\end{cases}
$$
Each branch covers the full interval uniformly. The squared return is $\operatorname{sinc}^2(\pi r)$ with $\operatorname{sinc}(x)=\sin(x)/x$. The final energy is $n^2/[\delta(1-\delta)]$. With $H(y)=e^{i\pi y}\operatorname{sinc}(\pi y)$ the amplitude at integer $k$ is
$$
(1-\delta)H(r-k(1-\delta))+\delta H(r+k\delta).
$$
At $r=k=n>0$ the probability reduces to $\operatorname{sinc}^2(\pi n\delta)/(1+\delta)^2$. For each fixed $n$ this tends to one as $\delta\downarrow0$, although the mean momentum is always zero. The family fails uniform integrability of momentum. Input $n$ times a fixed rational $\delta$ can also be an integer, giving zero in the desired order. There is no uniform high fidelity on the entire ladder for this family.

The rotor kinetic expectation after restoring its free dynamics is work that has to be supplied in the ideal control description when the optical number energy is unchanged and the interaction vanishes at the endpoints. This is a lower accounting requirement on the rest of an isolated implementation, not a model of the actuator. A triangle has a jump in derivative at a corner and can have infinite energy variance. Finite mean alone is the criterion used here.

## Smoothing and changing the ready state

No single-valued real $C^1$ periodic profile on a ring of uniform density can give this exact test. Near a maximum, an arc of length $2h$ maps into a phase interval of length $o(h)$ by the vanishing derivative. Uniform phase measure could only place mass $o(h)$ there, a contradiction. This obstruction holds even for a range spanning more than one turn.

Remove uniformity of the initial density. Take $f(\theta)=\pi(1-3\cos\theta/2+\cos^3\theta/2)$ with $f'=(3\pi/2)\sin^3\theta$. Use a real nonnegative ready wave with probability density relative to $d\theta$ equal to $p|f'|/(2\pi)$ on the rising half and $(1-p)|f'|/(2\pi)$ on the falling half. The two halves cover all phases with masses $p$ and $1-p$. The square root has square-integrable derivative even at the turning points. Its initial kinetic energy is $9/8$. Return to this **particular prepared wave** is again exact. For $p=3/4$ the final signed mean in units of $\hbar$ is $n(2p-1)45\pi^2/128$, about $1.735n$, by integrating $f'$ against this density. It vanishes at $p=1/2$. This smooth-profile exception costs a special preparation with nodes and a matched readout.

The calculation uses standard ring kinematics. It locates the lost premise when a singularity, a nonzero mean or an apparent quantized payment occurs.
