# 62D · Can a detuned three-mode contact attain the reciprocal limit exactly?

31 December 2026 UTC · [Source 331021d9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/331021d99801f3fc5ba20a10132c17cdb5ff70fc) · [Plan](../RESEARCH_PLAN.md)

## Scope and literature

[62C](failed.md) found that one tuned static contact misses the minimum reciprocal failure rate. Test if that miss is forced by its diagonal energies. Fix bare energies $(0,\delta,0)$ with $\delta>0$. Couple each of the first two coordinates to the last by independent **constant real** matrix elements. Keep the coupling between the first two zero. Vary the two strengths and the single observation time. For prescribed transition probabilities $a,b>0$ from the leaves to the center, $a+b<1$, ask for the [Schnabel et al. Eq. 12](failed-protocol.md) minimum probability between leaves. Distinguish exact one-triple synthesis, repeated identical triples and two different triples that must share a time.

* [Morris–Shore transformation for non-degenerate systems, PRA (2020), Eq. 31](https://arxiv.org/pdf/2009.11191#page=4), [DOI](https://doi.org/10.1103/PhysRevA.102.063113), has exactly this Hamiltonian with Rabi frequencies twice our couplings. Its perturbative reduction near degeneracy is a different question.
* [Dunkl and Życzkowski, JMP (2009), Eq. 13 and discussion](https://arxiv.org/pdf/0909.0116#page=7), [DOI](https://doi.org/10.1063/1.3272543), give the three-term triangle and the real orthogonal boundary up to phases. [Schnabel et al.](https://arxiv.org/pdf/0707.0206#page=2) already give the scalar endpoint. Do not claim either as new.
* [Innocenti et al., NJP (2020), Eqs. 1a–c in arXiv version](https://arxiv.org/pdf/1803.07119#page=2), [DOI](https://doi.org/10.1088/1367-2630/ab8aaf), give the commutation and spectral conditions for constant gate design. [Chan et al., Discrete Appl. Math. (2019), §5 and Theorem 5.5](https://arxiv.org/pdf/1801.09654#page=11), [DOI](https://doi.org/10.1016/j.dam.2018.12.017), illustrate the importance of eigenvalue differences for fractional revival with strong cospectrality. We seek a whole matrix of probabilities, with adjustable phases and real-valued couplings.
* Further selected searches of static couplers, phase mismatch, integer phase conditions, transfer and matrix geometry did not settle the exact coverage of this two-coupling family. The search is limited and does not establish priority.

## Design before solving

Set the energy scale to the split and time to $\hbar/\delta$. Try a phased real reflection with the desired probabilities. First find a continuous family of field strengths for which the reflection commutes with the fixed-diagonal generator. Then test whether the two eigenphase differences can be matched by integer turns. A solution by a continuity argument must bracket an actual root. A close recurrence from a grid alone is inadequate.

Use $a=3/16,b=3/8$ from 62B, also the swapped pair, equal strengths in probability, $a=3/16,b=3/4$ from the higher contrast comparison, a small ratio and a near-complete transfer. Compare direct exponentials, eigenphase arithmetic and independent integration with refinement. Check a missed clock setting and the fixed-duration control from 62B, and retain solutions with long times or high sensitivity. Tolerance $10^{-9}$ for exact designs, $10^{-8}$ for refined integration. No claim about a passive choice of the observation time. For a local test estimate the resolution and trials needed to distinguish the designed probability vector from a launch read at half its time, with 0.003 absolute probability bias and 0.005 directional error budget. Use one prechosen input and one output, and report if this control is underpowered.

## Search log

~~~text
site:arxiv.org detuned three state quantum system propagator exact simultaneous half transfer transition probability 3 level Lambda static dark states nondegenerate detuning
site:arxiv.org continuous time quantum walk on three sites potential detuning fractional revival pretty good transfer three site path endpoints perfect cospectrality
site:arxiv.org three-level V system detuned spectator coupling constant Hamiltonian dark transition probability bound multistate degenerate Morris Shore transformation
site:arxiv.org directional coupler 3 waveguide tritter phase mismatch detuning analytic constant coupling transfer minima reciprocity
site:arxiv.org symmetric three port unitary extremal couplings conditions phases Hamiltonian static coupler coherent scattering grating
site:arxiv.org 3 by 3 symmetric unistochastic orthostochastic matrix triangle equality Jarlskog invariant Hamiltonian
site:arxiv.org unistochastic 3 orthostochastic symmetric unitary matrices bound on moduli phases CP Jarlskog class
site:arxiv.org "pretty good" quantum transfer tunable potential eigenvalue gaps time arbitrarily long perfect state transfer arbitrary coupling weighted three path
site:arxiv.org exact gate synthesis time independent Hamiltonian tuning graph inverse eigenvalues constraints phases exp continuous time quantum walk three nodes arbitrary gate
site:arxiv.org three mode coupler exact unitary synthesis symmetric matrix constant tritter detuned Hamiltonian photon phase waveguide arbitrary splitting ratio
site:arxiv.org unistochastic matrices 3 symmetric orthogonal reflection Jarlskog degeneracy triangle symmetric orthostochastic exact 2026
site:arxiv.org spectral conditions exact perfect fractional revival time eigenvalue ratio three path endpoints different potentials inverse problem
"Volume of the set of unistochastic matrices of order 3" DOI Dunkl
"Quantum Fractional Revival on Graphs" doi Chan
"Morris-Shore transformation for non-degenerate systems" doi "Λ"
site:arxiv.org Hamiltonian design time-independent unitary gate commutation commutes phase winding eigenvalue integer spectrum Paternostro Innocenti gate synthesis
site:arxiv.org phase matching Hamiltonian commutes target unitary identity spectrum eigenvalues periodic exact state transfer commutator gate synthesis eigenphase
site:arxiv.org quantum three level Hamiltonian population trapping exact time two detunings V system dark states stationary nonzero two-photon fixed field commensurable Rabi frequencies
"Supervised learning of time-independent Hamiltonians for gate design" DOI
"quantum fractional revival" three vertices couplings non mirror long time pretty good exact
site:arxiv.org Lambda systems "non-degenerate" "transformation" Morris Shore 2026 multistate exact solutions adiabatic elimination
~~~
