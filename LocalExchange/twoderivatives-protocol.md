# 77A · Can an interference reading measure a change in the transfer with total action?

1 January 2027 UTC · [Source d98a85bb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d98a85bb995a7475b09b89b67eabe2a108e0d3d4) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

[76Z](threehigh.md) needed external speed and distortion limits. Can the canonical law itself relate a local phase comparison at one total to the change in action split needed to hold the normalized output fixed when total action varies? Start with an invertible canonical map conserving the norm. Test whether the derivative is forward, inverse, or neither. Keep nonlinear dynamics. Try to use only a relative launch phase and a recombination measurement.

* [Marsden, Lectures on Mechanics, §6.2](https://www.cds.caltech.edu/~marsden/volume/LecturesOnMechanics/lom.pdf#page=133), reconstruction. [Connection and horizontal lift, §4.2](https://arxiv.org/pdf/1808.08459#page=10), [MRL](https://doi.org/10.4310/MRL.2020.v27.n4.a9). [Zelditch and Zhou, §3.1, Lemmas 3.1–3.3](https://arxiv.org/pdf/1708.09267#page=14), [Geometry & Topology](https://doi.org/10.2140/gt.2019.23.1961), contact lift of Hamiltonian motion. The connection, symplectic adjoint and reconstruction machinery are standard.
* [Generalized Wigner–Smith operator, Eqs. (1)–(3)](https://arxiv.org/pdf/1703.07250#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.119.033903), relates a scattering matrix derivative to a change of conjugate observable. [Later review](https://arxiv.org/abs/2506.07144), [Reports on Progress in Physics](https://doi.org/10.1088/1361-6633/ae0bac). Compare the generator $-iU^\dagger\partial_N U$ in the rigid case. Here total action is part of the input coordinates, the full map may be nonlinear and the probes change a launch angle at **fixed** total. No clock interpretation follows.
* [Pancharatnam phase and Hopf connection, pp. 7–8](https://arxiv.org/abs/quant-ph/0205132), [Annals of Physics](https://doi.org/10.1016/S0003-4916%2803%2900006-X). [Nonlinear coupler phase space](https://doi.org/10.1109/3.299490), IEEE JQE, bibliographic comparison. See [76X sources](onefixedcoupling-protocol.md) for the resonant reduction. Indexed and open texts, no priority conclusion.

## Decisions before testing

Test a norm conserving canonical two-mode transformation with intensity dependent angle, its deliberately incomplete version with the same reduced motion, additional common phases, and a nonlinear deformation of the sphere. Compute both preparations separately, compare neighboring complex overlaps with inverse launches at neighboring totals, vary steps and cross-check the exact generator in a rigid case. Check phase conventions, signs, dimensions, cancellation of absolute phase and null directions. Target $10^{-7}$ agreement at suitably refined steps. Seed 77001.

One held-out apparatus comparison at total 1.5. Choose a rigid mixing angle with slope $\pi$, a launch balanced between modes with relative phase $\pi/2$, and two launches separated by .10 radian centered on that phase. Compare with a map having identical output intensities but omitting the compensating phase. Use the signed interference quadrature and ordinary intensity readouts. Seek .95 power with 1,000 independent bounded readings, absolute score bias .02 and .001 each for sampling and joint calibration. Keep all trials. Other settings diagnostic. Check what discontinuous thresholds or a single phase reading cannot establish.

## Search log

~~~text
symplectic lift of action dependent unitary map radial Hamiltonian Hopf fibration sphere common phase derivative intensity quantum optics
nonlinear beam splitter intensity dependent unitary matrix classical amplitudes nonlinear phase derivative input total intensity symplecticity
nonlinear directional coupler output common phase conserved power-dependent coupling extra phase Hamiltonian consistency
canonical maps preserving norm family of projective unitary transformations symplectic common phase reconstruction generating function
geometric mechanics symplectic reduction reconstruction phase derivative Hamiltonian parameter momentum Hopf fibration reduced dynamics
prequantization contact lift time dependent Hamiltonian paths symplectization strict contactomorphisms symplectic horizontal phase lift
Wigner Smith time delay operator input dependence eigenvalues derivative phase shifts scattering optical wave delay matrix
site:arxiv.org nonlinear scattering Wigner-Smith power derivative operator intensity nonlinear maps global phase classical fields
site:arxiv.org two mode spinor Stokes nonlinear Jones matrix intensity dependent common phase canonical symplectic derivative
site:arxiv.org generalized Wigner-Smith operator parameter derivative wave scattering phase expectation multiparameter optics
site:arxiv.org "Wigner-Smith" "parameter" expectation generalized force scattering operator optimal measurement optical
site:arxiv.org "reconstruction phase" "derivative" momentum symplectic area mechanical connection dynamical system
site:arxiv.org derivative action with respect to momentum reconstruction angle reduced action phase monodromy rigid body
site:arxiv.org contactomorphism lift Hamiltonian symplectic isotopy geometric quantization prequantization Hamiltonian circle bundle formula
nonlinear directional coupler full solutions dynamics "common phase" Poincare sphere conserved Stokes nonlinear all-optical switch relative phase
site:arxiv.org "Phase space description of nonlinear directional couplers" Hamiltonian relative phase analytic
site:arxiv.org symmetries wave function ray Wigner transition probabilities symplectic map generators projective unitary Weinberg nonlinear quantum mechanics
site:arxiv.org phase sensitivity measurement optical phase derivative intensity nonlinear Jones matrix interferometry coherent beams
Fourier transform uniform distribution spherical surface sinc Cramer Wold sphere random direction phase average characteristic function
symplectomorphism commutes with circle action prequantization lift family varying reduced symplectomorphism connection momentum derivative flux one form
symplectic reduction inverse reconstruction of equivariant symplectomorphisms connection curvature Hamiltonian lifts principal circle bundle moment level
"symplectomorphisms" "reduced" equivariant moment map Moser connection family S1 invariant Karshon Tolman lifting symplectomorphism
site:arxiv.org "prequantization" Hamiltonian path lift contact form derivative connection horizontal isotopy
Berry phase infinitesimal Pancharatnam neighboring states inner product connection curvature Bloch sphere half area arxiv
"geometric phase" "reconstruction" Hamiltonian systems symplectic orthogonal phase derivative Montgomery area reconstruction Marsden reduced
site:arxiv.org "symplectization" norm-preserving symplectomorphism projective space connection Hamiltonian loop lifts
site:arxiv.org "canonical transformations" "Pancharatnam" intensities phase derivative nonlinear optics symplectic sphere
site:arxiv.org geometric phase Pancharatnam connection imaginary inner product Hopf bundle sphere qubit half area Bargmann invariants
site:arxiv.org Hamiltonian lifts prequantization circle bundle formula Hamiltonian function connection derivative lift of Hamiltonian isotopy contactomorphism
site:arxiv.org Hamiltonian lift strict contactomorphisms formula vector field circle bundle connection alpha Reeb
"Phase space description of nonlinear directional couplers" Hamiltonian DOI
inverse action-angle coordinate transformation symplectic Jacobian derivative input action with respect to total action output fixed generating function optical phase
canonical scattering transformation optics symplectic derivative relative phase action conjugate input shift nonlinear frequency power reciprocal identity
site:arxiv.org "Wigner-Smith" "nonlinear" scattering generalized sensitivity intensity dependent input wavefront
site:arxiv.org "phase derivative" "symplectic" optical rays propagation generating function angular shift angle change action
site:arxiv.org "Hamiltonian" "common phase" two mode state nonlinear Schrodinger derivative action inverse coupling interference
~~~
