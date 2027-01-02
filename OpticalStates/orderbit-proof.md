# One interior sample and a sharp lower bound

[Reader](orderbit.md) · [Checks](orderbit-check.md) · [Literature and protocol](orderbit-protocol.md)

Use [52N](returnarm-proof.md) with any density operator on the initially blank-second-arm subspace. Both path generators have nonnegative integer spectra, the operators give an honest passive unitary representation and the zero arm is invariant under its own turns. The total commutes with the mixer, so cross terms between different total orders vanish. The [one-arm result](onearm-proof.md) makes the compressed matrix element scalar on every order, including the constant at zero. Equivalently conventional passive optics expands a symmetric product of $n$ identical one-path factors. Write $t$ for intensity transmission, $z=\sqrt t\,e^{i\theta}$ and $\phi$ for a controlled phase difference. With ideal contrast,
$$2P_+-1=\sum_{n\ge0}p_n t^{n/2}\cos(n\theta+\phi).$$
All quantities are dimensionless. The unused output is kept coherently. The formula concerns a control measurement, not a probability of finding no photons in a physical absorber.

## Two failures and one success

* For any finite list of pure phase tests there are arbitrarily large positive integers $h$ with every $e^{ih\theta_j}$ arbitrarily close to one. Partition the phase torus into finitely many small boxes. Infinitely many powers enter one box and arbitrarily distant pairs give the required differences. Thus order $2+h$ approaches order two in every tested probability. This is a finite-precision obstruction. For a perfectly known irrational turn, attaining a phase-aligned cosine of exactly one can single out order two.
* At any single $0<z<1$ real, a mixture of zero and three with zero-order weight $(z^2-z^3)/(1-z^3)$ has the entire same complex return as two. At zero or one the degeneracy is immediate.
* Set $\theta=\pi/2,\ \phi=\pi$. Odd orders give zero score, multiples of four give nonpositive scores and orders $2\bmod 4$ give positive scores. The largest is $t$, followed by $t^3$. Therefore
$$p_2\ge\max\{0,(2P_+-1-t^3)/(t-t^3)\}.$$
A mixture of two and six attains equality above the competitor ceiling. Below it zero and six suffice for any feasible rate. Maximizing $t-t^3$ selects $t=1/\sqrt3$ within this family. No claim of optimality over all controls follows.

Conjugating the representation gives order $-2$ with return $\bar z^2$ and identical score here. The [signed orbit](orbitreturn-proof.md) also permits other rotations. The proof supplies no count, action scale or explanation of a quantum event without the stated assumptions.
