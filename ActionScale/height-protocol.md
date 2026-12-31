# 33U · A check on the energy of the harmonic extension

29 December 2026 UTC · [Source 63eb76f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63eb76fcd986702b8097877a4b280a45c7899538)

**Question.** Put a real pulse $x$ on a time boundary. Smooth it to depth $u$ by the Fourier multiplier $e^{-u|\omega|}$. Its classical energy in action units is $(x,|D|x)$ with $|D|$ multiplier $|\omega|$. Assume a pure-state encoding, the actual translating clock and upper bounds on the local changes of ray distance for true time and smoothing depth, both given by the corresponding change of pulse norm. Can the mean generator above the vacuum exceed this energy? Does equality fix the probability against silence without assuming a Gaussian or a coherent preparation? Check whether one initial energy or a continuum is required. Only then ask about all pairs with common offsets.

## Screen

* García-Pintos et al., [Phys. Rev. X 12, 011038](https://doi.org/10.1103/PhysRevX.12.011038), [preprint Eq. 3](https://arxiv.org/pdf/2108.04261#page=2) bound changes in an observable by its uncertainty times the statistical speed. For pure differentiable paths the relevant factor is twice the projective speed in our units. Use a direct vector argument to handle domains and verify assumptions.
* Hackl et al., [SciPost Phys. 9, 048](https://doi.org/10.21468/SciPostPhys.9.4.048), [§IV D, Eqs. 158–164](https://arxiv.org/pdf/2004.01015#page=26), give normalized imaginary-time evolution and projected gradient descent. Zoufal et al., [preprint Thm. 2](https://arxiv.org/pdf/2108.00022#page=4), bound variational time-evolution errors using residual vectors. [Recent imaginary-time speed limits](https://doi.org/10.1103/bln8-8xzy) compare elapsed time and angular distance in a given evolution. These ideas are established. Here the physical dynamics is real time and the separately prepared smoothing path need not obey imaginary-time dynamics.
* The independent complex analytic route has precedents in [Facchi and Lonigro, Appendix A, Props. A.1–A.2](https://arxiv.org/pdf/2309.03625#page=9), logarithmic estimates for lower half-plane amplitudes. Treat any harmonic mean or log representation as subject to zeros and boundary hypotheses. Prefer the shorter proof if the paths alone suffice.
* Screen included positive spectrum, gradient geometry, fractional energy, observable speed limits, variational error work and follow-ups. Indexed material and selected equations, incomplete citation coverage. No priority claim.

## Frozen checks

Work on $H^1$ input first. Check unbounded generators, phase choice, convergence to vacuum, singular derivatives, frequency zero and what weaker assumptions suffice. Try dropping the speed constraint and the energy equality. Seek a finite-precision inequality or state exactly why the argument is only exact.

For a broadband calibration choose $x_u(t)=a/[\sqrt\pi(t^2+a^2)]$, $a=1/2+u$, with unit squared norm at the boundary. Compare linear coherent encoding with [33T](pulse.md)'s circular component. Check both local speeds, mean energy, vacuum probability and a conventional energy calculation. Depths 0, .25, 1 and 3. Separate box and mesh refinement, and if possible a nonperiodic quadrature. Require $10^{-8}$ on smooth analytic controls by independent quadrature. Keep any failures. No unannounced infrared cutoff.

One primary experiment compares mean energy at depth zero for those two specified sources. Use independent calibration of the action and pulse units. Use .01 mean bias per model in these units, target .01 errors each, and require a justified variance or outcome bound. Do not interpret a mean test as certification of all speeds, an action scale or a photon record.

## Search ledger

~~~text
n7366  positive Hamiltonian survival probability Hilbert transform energy expectation integral logarithm survival amplitude quantum mechanics Paley Wiener zero free minimum phase Kramers Kronig
n7367  quantum fidelity survival probability expectation energy positive spectrum analytic continuation integral log absolute value Mandelstam Tamm speed limits minimum phase
n7368  harmonic extension fractional laplacian Dirichlet to Neumann integral squared difference fractional Sobolev H1/2 exact constant Caffarelli Silvestre
n7369  coherent states energy mean classical energy uniqueness ground state reproducing kernel pulse shift transition probabilities Fock complex structure positive frequency quantum field geometry
n7370  nonlinear coherent states equal mean classical energy uniqueness minimum uncertainty projective Hilbert space translation invariant fidelity Ehrenfest ground state
n7371  energy expectation equation moment map projective space quantum geometric tensor symplectic inequality Kähler coherent immersion holomorphic maps minimal energy theorem
n7372  Kähler projective quantum mechanics imaginary time gradient flow energy moment map horizontal lift pure state imaginary time evolution Fubini Study normalized generator gradient McLachlan
n7373  site:arxiv.org Geometry variational methods Kähler Hackl Guaita imaginary time real time projected dynamics equivalence equation
n7374  site:arxiv.org quantum geometric tensor saturation trace inequality holomorphic Chern bands quantum geometry metric Berry curvature inequality coherent states
n7375  site:arxiv.org survival amplitude logarithm integral Paley Wiener bound energy quantum decay amplitude exact inequality logarithmic bound mean Hamiltonian
n7376  site:arxiv.org linear Bose quantum field coherent states uniqueness classical energy functional symplectic space Fubini Study transition kernel energy metric positive frequency
n7377  site:arxiv.org quantum statistical speed gradient observable expectation quantum Fisher information saturation differential equation pure states imaginary time
n7378  site:arxiv.org normalized imaginary time evolution double bracket gradient flow Fubini Study metric descent convergence energy ground state 2025
n7379  Hackl Geometry variational methods imaginary-time closed quantum systems SciPost DOI projection McLachlan Fubini Study
n7380  imaginary time evolution quantum speed limits equality Bhattacharyya bound imaginary-time pure states norm speed energy variance derivative ground probability normalized quantum geometric tensor 2025
n7381  site:arxiv.org saturation observable time speed limit energy fluctuation gradient bound quantum Fisher information expectation measurement response Cauchy Schwarz arbitrary family
n7382  site:arxiv.org Aharonov Anandan quantum speed limit projective Hamiltonian variance Fubini Study distance normalized speed exact relation
n7383  site:arxiv.org observable speed limit expectation value Fisher information coherent time evolution |dA| <= uncertainty speed saturated inequality 2022 Garcia-Pintos
n7384  site:arxiv.org energy variance bound expectation two states tan angle Fleming master inequality fluctuation bound arxiv
n7385  quantum speed limits imaginary time normalized saturated derivative expectation variance Cauchy Schwarz geometry eigenvalue energy 2025 doi SciPost Hackl closed quantum systems 254
n7386  site:arxiv.org imaginary time variational simulation a posteriori error bounds residual norm fidelity lower bound Zoufal Fubini Study
n7387  site:arxiv.org variational imaginary time evolution error McLachlan residual tangent energy variance VarQITE measurable bound Bures distance gradient 2025
n7388  Unifying quantum classical speed limits on observables Garcia Pintos DOI 2108.04261 PRA PRX
~~~
