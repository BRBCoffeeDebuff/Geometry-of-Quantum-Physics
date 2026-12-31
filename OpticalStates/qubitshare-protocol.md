# 50A · How often must the unknown qubit survive until the choice?

30 December 2026 UTC · [Source cd8b3ab](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cd8b3ab07d6f95f1d996deb4f097a3b01a5baf8b) · [Plan](../RESEARCH_PLAN.md)

## Operational question

Take the two [49U hexagons](sixrays-proof.md) with directional probability $r$, visibility $v$ inside the target device, and a scalar result otherwise. One unknown qubit enters before a cut in time. The choice is independent and made after the cut. Everything needed later must cross the cut. No copies, setting advance, entanglement bypass or postselection. Count a launch when any nontrivial quantum register is forwarded. Classical data are free. Allow an arbitrary quantum instrument before the cut and arbitrary later processing in one laboratory. Compute the minimal probability on the maximally mixed input and the worst-input optimum separately. Compare with a preset coin deciding between one stored qubit and one earlier measurement.

## Closest results

* [Cope and Uola, Eqs. 12–14 and Fig. 5](https://arxiv.org/pdf/2207.05722#page=7), preprint v4 consulted, already give the qubit compression problem, including input-dependent branches, by semidefinite programming. The order constraint in Eq. 13 involves a **minimum** eigenvalue for the classical part. Eq. 14 instead requires scalar normalization. These can differ. [Cavalcanti and Skrzypczyk, Eq. 7](https://arxiv.org/pdf/1601.07450#page=3), [published](https://doi.org/10.1103/PhysRevA.93.052112), define the incompatibility weight. Credit both formulations as prior work.
* [High-dimensional measurement simulation](https://doi.org/10.1103/PhysRevLett.129.190401), [opening definitions](https://arxiv.org/pdf/2202.12980#page=1), constrains the dimension allowed on every launch. [Quantum strategies, Theorem 3](https://doi.org/10.1103/PhysRevA.85.032333) and [48F](turnmemory-protocol.md) also address dimension. [A recent storage and retrieval preprint](https://arxiv.org/abs/2610.36972) stores a program for a measurement. Here the input state arrives first.
* The [49U overlap bound](sixrays-protocol.md) supplies the classical witness. The remaining calculation is a closed expression and an attaining implementation for these two rotated six-direction readouts at all $r,v$. This is an application of known resource theory. Indexed searches covered later work, without exhaustive citation access or a priority claim.

## Frozen checks

Compare the full input effects, first setting and rotated setting, to the original Kraus calculation. Include the scalar records and all losses at the coarse resolution. Test zero and full visibility, zero and unit reporting, the compatibility curve, the ideal $r=15/16$ point, held-out rates with seed 5001, and the repeated-setting control. Require positivity and agreement to $10^{-10}$. Compare an independent finite-direction linear program and a deliberately insufficient storage fraction. Distinguish an instrument cost, a witness from frequencies and a physical hypothesis about action.

## Queries

~~~text
1 quantum memory cost of a set of measurements measurement incompatibility weight fraction of time carrying a qubit classical memory average simulation measurements
2 site:arxiv.org measurement incompatibility weight quantum memory compression cost simulation of measurements fraction quantum memory operational time steps 2026
3 site:arxiv.org dimension measure sets measurements average amount quantum memory incompatible qubit measurements Bancal simulator minimum dimension incompatibility weight
4 site:arxiv.org incompatibility weight measurements lossy rank-one effects optimal decomposition weight mutually unbiased Bloch planar symmetric qubit POVM noisy
5 site:arxiv.org program delayed choice quantum memory measurement compression classical fraction incompatibility dimension compression 2026
6 site:arxiv.org incompatible weight qubit observables closed form measurement compatibility noise lossy rank one effects joint measurability fraction measurement resource
7 "Quantifying the high-dimensionality of quantum devices" dimensionality weight measurements published DOI qubits later work
8 site:arxiv.org incompatibility weight qubit POVMs for covariant sets dimensionality compression average Schmidt measure 2025 2026 2207.05722
9 site:arxiv.org "incompatibility weight" qubits fraction compatible measurements joint measurement noisy exact qubit mutually unbiased symmetric qubit incompatible weight Pusey
10 site:arxiv.org incompatible weight quantum memory time measurement dimension cost estimation simulable sets incompatible weight 2026 measurement assemblages
~~~
