# 34A · When each individual history looks right

[Reader explanation](clock.md) · [Theorem](clock-proof.md) · [Protocol](clock-protocol.md) · [Simulation](clock.py)

## A hidden phase at fixed energy

For two equal-frequency labels prepare ordinary coherent amplitudes
$$
F_\kappa(z)=\left(z_1,z_2\exp(i\kappa |z_1|^2/\|z\|^2)\right)
$$
away from zero and extend by zero there. The map is continuous and preserves norms. It commutes with multiplication by a complex scalar. On every single complex line the coherent kernel is unchanged. In particular each time shift and smoothing path has its ordinary speeds and all total-energy probabilities. The generator $H=N_1+N_2$ has a unique ground. Even the two output number histograms and their joint distribution are unchanged for each preparation.

Along $z(\theta)=(\cos\theta,\sin\theta)$ the ray speed is the norm of the coherent amplitude derivative,
$$
\|F_\kappa'(z(\theta))\|_{\text{along the curve}}
=\sqrt{1+(\kappa\sin\theta\sin2\theta)^2}.
$$
The input speed is one. At $\theta=\pi/4$ the $2\pi$ twist stretches the change by $\sqrt{1+2\pi^2}$, about 4.55. Thus the counterexample violates exactly the bound on arbitrary changes, even though every individual clock and smoothing experiment at a single shape is reproduced. It also illustrates that merely checking separate energy laws for every input does not fix their relative phases.

For the pair at $\pi/4,\pi/6$, the squared overlap changes from .934122 to .460586. The argument of $\langle\Omega,\psi_x\rangle\langle\psi_x,\psi_y\rangle\langle\psi_y,\Omega\rangle$ changes from zero to .353553 radians. A twist of $8\pi$ passes this specific comparison exactly because the phase difference winds once. At the held-out angle $\pi/8$ its squared overlap is .314145 versus .858781. See [data](clock-data.csv) and the [full scan](clock-scan.csv).

## Independent numerical controls

* Truncated matrix exponentials of each displacement generator act on the vacuum. Their tensor product gives the actual number-basis inner products used for the swap and cyclic phases. [Cutoff](clock-cutoff.csv) reaches $10^{-8}$ for all three controls. This checks the calculations, not a universal assertion over unknown sources.
* [Angle refinement](clock-speed.csv) compares direct neighboring-state chords and centered derivatives to the explicit speed. The one-sided quotient carries a first-order bias away from stationary speeds. The centered error is below $10^{-7}$ at the final step.
* [Phase transport](clock-transport.csv) uses frequencies $(1,2.3)$ and $(1,.002)$ with fixed complex vectors, 20 levels per oscillator and a centered amplitude step $10^{-5}$. It first constructs actual displacement kets, damps their energy coefficients and normalizes them. The imaginary product with a neighboring derivative and its depth derivative agree with the predicted connection and slope within $10^{-8}$. A control with the second frequency zero retains a phase coefficient −.2127 at depth 10,000. The positive but small frequency needs a long smoothing interval. This observation concerns convergence and provides no uniform infrared error bound.

## Other premises

* [33Z](../ActionScale/bend.md) keeps the entire local ruler, clock and ground, with a shortfall in mean energy. Its chord bound follows by integrating its local speed along segments. This defeats the inference without the saturation calibration.
* A coherent labeling by complex conjugation on an oscillator has the same distances and number means, reversing all oriented phases. With the same positive number generator it fails the specified direction of label advancement.
* Ignoring an exactly stationary component is compatible with the energy calibration and any upper distance bound. No observation of motion would identify its phase from this theorem alone.

The counterexamples address distinct assumptions. They do not describe a mechanism for a detector to select an outcome.
