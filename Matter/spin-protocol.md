# 25D · Two turns, two orders

28 December 2026 UTC · Starting point 38d0e957b8294827ab12c004ee554a3bc8684945 · [Plan](../RESEARCH_PLAN.md)

**Question.** Given two independently calibrated turns on a two-state system, how much of a spinor sign can we predict in a coherent comparison of their orders? Can a change of phase convention erase it? How much survives noisy devices? Does it select the exchange sign for identical particles?

## Prior results screened

* [Rauch et al., Phys. Lett. A 54 (1975), abstract pp. 425–427](https://doi.org/10.1016/0375-9601(75)90798-7) measured spinor periodicity with unpolarized neutrons. [Pollmann and Turner, PRB 86 (2012), Eq. 9](https://arxiv.org/pdf/1204.0704) identify the gauge-invariant sign of the orthogonal half-turn commutator in projective representations. The latter is already the essential sign argument.
* [Procopio et al., Nat. Commun. 6 (2015), Eq. 1, Fig. 1 and Pauli tests](https://arxiv.org/pdf/1412.4006) measured order interference. [Gao et al., PRL 130 (2023), Eqs. 6–9](https://arxiv.org/pdf/2208.06210) give the exact mixed-target commutator probability for arbitrary channels in the quantum switch. Use it as prior. [Chen and Ma, preprint, Thms. 1–2](https://arxiv.org/pdf/2609.21310) study preservation of states under switching commuting channels. Their fidelity is a different target.
* [Abbott et al., Quantum 4 (2020), discussion of transformation matrices](https://arxiv.org/pdf/1810.09826) explain why coherent control over independent implementations can retain device information beyond channel tomography. Order comparison here assumes the same implementation in both histories and the switch pairing of the environments.
* [Carignan-Dugas et al., NJP 21 (2019), Thm. 1 Eq. 12](https://arxiv.org/pdf/1610.05296) bound process fidelity of sequential composition by the two fidelities, with sharp angle-addition endpoints. We ask for the antisymmetric order port. [Rajchel-Mieldzioć et al., J. Math. Phys. (2021), Eqs. 9a–b](https://arxiv.org/pdf/2101.11288) give the polygon condition for orthogonal columns with prescribed moduli. Here the quantities optimized are Kraus coefficients, subject also to trace preservation.
* [Berry and Robbins, J. Phys. A 33 (2000), alternative transported bases](https://doi.org/10.1088/0305-4470/33/24/101) and [Harrison and Robbins, J. Math. Phys. (2004), introduction and §3.4](https://arxiv.org/pdf/math-ph/0302037) identify the nonrelativistic freedom in statistics. [Goldstein et al., preprint, §2 and Props. 2–3](https://arxiv.org/pdf/1403.3705) give configuration-space holonomy and the antisymmetric lift. Treat independence of the two signs in ordinary nonrelativistic kinematics as prior.

The narrower comparison to check is the **sharp range of order probability** from three signed axis readings on each device, and a lower guarantee from only two target scores when classical drift can be correlated. Backward checks included the experimental switch and transported-basis discussions. Searched forward by author, topic and exact terms, including optical implementations, matrix inequalities and coherent gate noise. Access to indexed web results, some abstracts and arXiv versions, no complete citation export. Priority open.

## Frozen comparison

Use a balanced, phase-stable two-path device. The paths apply the same two transformations in opposite orders. Read the difference output and keep all incident trials. Prepare the maximally mixed internal state independently of every setting. Quantum switch and matched classical coherent Jones waves for deterministic two-component rotations both give unity difference-port fraction for orthogonal half-turns. Rigid vector rotations composed on either path, with the same scalar optical phases, give zero because those rotations commute. A generic two-component optical analog need not represent physical spatial rotations.

1. Check spin 0, 1/2, 1, 3/2, 2 and 5/2 using angular momentum matrix exponentials separately from the two-component derivation. Compare a controlled full turn and two ordered half turns. Include arbitrary common gate phases and change the phase of just one history. Vary the angle between the axes. Hold out independent rotations of the coordinate basis. No inference of causality or statistics from a fringe alone.
2. Use the three antipodal axis pairs for calibrated survival of each channel. Test the range for 256 independent random pairs of trace-preserving qubit maps including nonunital channels, a unitary control and the proposed extremizing constructions. Check all probabilities using direct joint states with path and independent environment indices. Compare a Kraus sum, an independent Pauli calculation and population measurements. Also change the Kraus basis. Seed 250004, absolute tolerance $10^{-10}$ on bounded probabilities and normalization. Retain failures before modifying any hypothesis.
3. Stress the ambiguity with each channel having no identity component and equal diagonal weights on the three Pauli directions. Test explicit mixed maps, deterministic rotations and partially distinguishable paths. Use identity or an intended half-turn with equal marginal weights for the correlated-drift control. Challenge the two-score guarantee with 512 mixtures and a grid of extremal coherent rotations. A single violation beyond tolerance disqualifies a claimed bound.
4. Primary proposed test uses just the target half-turn scores $f,g$ for the $x,z$ devices and the difference-port fraction. Design for $f=g=0.99$, no fitted fringe phase. Require a combined independently bounded systematic error at most 0.005 per measured probability, count all misses, and give simultaneous 95% intervals for the three quantities. A difference below the conservative lower guarantee challenges the assumed shared-device model. Multiple simulation variants carry no additional significance. Distinguish near-perfect two-level maps from a physical sign under real rotations.

## Queries

28 December 2026 UTC. Scholarly search m178, m187, m198, m206, m217 and m226, web otherwise. Failed or ambiguous searches retained.

~~~text
m171  site:arxiv.org spin 1/2 rotation SU(2) SO(3) projective representation derivation quantum mechanics symmetry qubit Bloch sphere Wigner rotations half angles 2pi geometric phase interferometer sign
m171  spin 1/2 projective rotations fundamental group Bell belt experiment neutron rotation 4pi phase detected single interferometry Rauch Werner 1975
m172  site:arxiv.org two pi rotations orthogonal axes spin 1/2 commutator topological sign central minus phase projective representations SO(3) operations order reversed neutron interferometry sign
m172  site:arxiv.org spin 1/2 neutron interferometry commutation anticommutation pi rotations about perpendicular axes Pauli phase 4pi experiments 2026
m173  site:arxiv.org quantum switch commutation anti-commutation unitary gates two Pauli rotations interferometer photonic experiments visibility superposition order spinor phase measurement
m173  site:arxiv.org exceptional SU2 group commutator trace formula half angles noncommutative interference qubit trace switch two rotations Wigner Bloch quaternion cross product
m174  site:arxiv.org two unitary quantum switch probability commutation anti-commutation qubit formula trace commutator Pauli matrices rotation axis angles sine squared inner product analytical robustness
m174  site:arxiv.org qubit unitaries anticommutation cross product rotation axes probability quantum switch noncommutativity witness single photon self testing Pauli anticommuting unitaries
m175  site:arxiv.org SU2 gates group commutator trace tr(XYX^-1Y^-1) formula real rotations SO3 Fricke identities trace axes commutator SU(2) quaternion
m175  site:arxiv.org trace commutator rotations interference OTOC randomized measurements Pauli response probability trace square axes noncommutation exponentials
m176  site:arxiv.org symmetry protected topological phase measurement projective commutator pi rotations SO(3) SPT extract gauge invariant phase interferometric projective representation Pollmann Turner spin difference commutation
m176  site:arxiv.org measurement projective representations topological invariants interferometry Pauli pi rotations SO3 integer spin half spin symmetry fractionalization group commutator measurable sign
m177  site:arxiv.org spin 1/2 commutation anti-commutation quantum switch certify noncommutativity error bound imperfect rotation probability robust gate errors axes interferometer calibration
m177  site:arxiv.org qubit tomography determine order interference versus process tomography matrix overlap formula switch channels phase gauge vacuum extension
m178  quantum switch SU(2) anti-commutation trace formula rotation angles robust calibration worst-case infidelity two Pauli gates common path interferometer projective sign
m179  site:arxiv.org anti-commutation incompatible qubit observables validation error bounds Pauli rotations approximate diamond process tomography worst-case angles gate fidelity unitarity witness analytical
m179  site:arxiv.org quantum switch commute anticommute imperfect gates calibration error entanglement fidelity commuting order control success probability threshold experiment 2026
m180  site:arxiv.org fundamental groups exchange spin statistics non relativistic topology no spin statistics theorem exchange sign particle configuration space spinor statistics counterexamples Berry Robbins Laidlaw DeWitt Leinaas Myrheim Pauli alternative
m180  site:arxiv.org spin statistics theorem nonrelativistic geometric spin exchange assumptions no relation critical rotation exchange proofs Berry Robbins criticisms
m181  site:arxiv.org spin statistics correlation configuration space topology fermionic line bundle fundamental group scalar wave functions Goldstein Teufel Tumulka exchange rotation signs spin statistics theorem statistics from geometry
m181  site:arxiv.org exchange topological argument spin statistics pair creation annihilation configuration space framed particles spin Berry Robbins Balachandran exchange rotation
m182  site:arxiv.org 2025 2026 spin statistics theorem geometry rotation exchange geometric derivation assumptions nonrelativistic pair creation spinor Berry Robbins responses fundamental group
m183  site:arxiv.org symmetry fractionalization commutator phase group commutator integer versus half integer SO3 180 degree rotations Haldane chain overlap projective symmetry experiment
m183  site:arxiv.org integer half-integer spin topology projective representation measurement nonlocal order parameter controlled swaps rotations pi phase interferometric order
m184  site:arxiv.org Spin Statistics spinor sign half integer nonrelativistic fundamental proof gap role Lorentz group spacetime topology local field positivity microcausality spin statistics Pauli experimental testing
m185  site:arxiv.org SO(3) rotation commutator minimal tomography Bloch space certify commuting Pauli gates calibration fidelity trace norm commutator anti commute robust rotations dimension witness
m186  site:arxiv.org quantum switch single photon demonstration superposition order two unitary operations Procopio Rubino anticommute error experimental visibility imperfect phase 2026 results
m187  quantum projective spin statistics SO(3) commutator order interference pi Pauli anti-commuting rotations rigidity operationally certify spinor interferometer robust classical analogs
m188  site:arxiv.org projective representation of rotation group standard derivation spinor 2 pi neutron coherent spin Berry phase tracer interferometry sign global phase kinematics dynamical phase experiments neutron spin turn 360 degrees
m189  site:arxiv.org tomography infidelity anticommuting unitaries markov quantum switch trace commutation measure channel commutation fidelity average gate diamond norm robust criterion 2025 2026
m190  site:arxiv.org "quantum switch" measure noncommutativity quantum channels Kraus operators Hilbert Schmidt commutator switch probability witness Choi matrix commuting Pauli qubit operators
m190  site:arxiv.org "noncommutativity" quantum operations channel Kraus commutator switch average input mixed probability non-commuting gates measurement
m191  site:arxiv.org "quantum switch" general qubit channels Bloch affine map probabilities commutator anticommutator Frobenius norm nonunital coherence communication control qubit analytic expression
m191  site:arxiv.org quantum switch "Pauli transfer matrix" general qubit noise algebra Kraus commutator formula probability process matrix Bloch translations witness channel
m192  site:arxiv.org quantum switch qubit rotations probability commutator traces four process fidelities fidelity comparison interference channel composition anti commute order calibration without switch averaged gate fidelity tomography unitaries
m193  site:arxiv.org quantum switch interference two qubit gates order experimentally measured process fidelity tomography predict statistics without causal order orthogonal axis rotations classical compensation errors calibration controls
m194  "quantum switch" "commutator" Kraus operator average norm qubit channel noncommutativity anticommutation success probability trace preservation numerical measurement control qubit unitaries
m195  site:arxiv.org measurement incompatibility noncommutativity of two channels via quantum switch Li Chiribella non-commutation measure Kraus anticommute operations qubit distinguishability control outcome probabilities formula
m196  site:arxiv.org trace identity quaternion Pauli two gates commutator probability average gate infidelity gate fidelity commutator Fricke trace decomposition randomized benchmarking single qubit commutation rotation fidelity
m197  site:arxiv.org Pauli anticommutator qubit approximation orthogonal axes fidelity matched gates two ideal Pauli qubit rotations worst case anticommutator gate fidelities robustness lower bounds quantum switch commutation
m198  quantum switch tomography lower bound commutator probability channel Bloch rotation fidelity random gate survival estimated noncommutativity noise qubit channels
m199  site:arxiv.org quantum switch higher order transformations guessing projective commutation phase gauge phases superposition qubit operations estimate without tomography single unitary direct measurements 2025 2026
m200  site:arxiv.org quantum operations non-commutativity measure SWITCH "Choi" qubits commutators estimate out of time order correlator Pauli transfer product channel traces interference 2026
m201  site:arxiv.org robust certification quantum switch success probability gate errors process fidelities randomized normalized noncommutativity Pauli tomography geometry single qubit entanglement fidelity bounds geometric angle
m202  site:arxiv.org tight bounds on average gate fidelity of composition dressed qubit operations Pauli targets unital error angles Carignan Dugas "unitarity" device characterization diamond
m203  site:arxiv.org "quantum switch" phase shifts interferometry quantum operations path distinguishability depolarizing channels coherent control experimental noisy commuting anticommuting superposition orders 2025 2026
m204  site:arxiv.org comparing coherent control of unknown unitaries using switch or interferometers role global phase coherent implementation channel tomography Araújo Abbott interferometry switch phases vacuum qubit
m205  site:arxiv.org non commutation of quantum channels probability noncommutative Kraus operators switch disagreement commutativity coherence phase 2026 measurement compatibility sequential order
m206  measuring noncommutativity quantum operations with a quantum switch Kraus commutator commutativity operational incompatibility 2026 Choi trace
m207  site:arxiv.org quantum switch probability qubit channel identity of Pauli process matrix commutator average fidelity symmetric transfer rotation probability unitary nonunitary control qubit polarization 2025 2026
m208  "quantum switch" "commuting" "anticommuting" Pauli photon polarization experiments two wave plates errors visibility coherence classical wave interference commutator SU(2) quaternions
m209  site:arxiv.org "NCOM" channels noncommutativity probability lower bounds Pauli channel switch Kraus Gao gate fidelity diagonal comparison 2025 2026
m209  site:arxiv.org qubit channels quantum switch "commutator" Pauli decomposition cross product "noncommutativity" 2026 measure robustness lower bound Kraus matrices
m210  site:arxiv.org sharp bounds trace overlap density matrices with fixed diagonals triangle inequality polygon min overlap amplitudes fixed probabilities Hilbert Schmidt inner product quantum states phase
m211  "minimum overlap" "fixed" "probabilities" pure quantum states phases polygon inequality min fidelity square roots distinguish photon number distribution interference overlap bounds triangle inequality bunching
m211  "orthogonal" "polygon inequalities" unistochastic quantum states probability vectors orthogonal fixed moduli phase columns
m212  site:arxiv.org "quantum switch" Pauli twirling commutator average fidelity channel fidelity noncommutativity probabilities lower bound Pauli diagonal noise channels use process tomography chi matrices
m212  site:arxiv.org qubit channel switch Choi commutator Kraus Pauli matrix overlap gate error estimator lower bounds process fidelity coherent control orders anti commuting arbitrary operations
m213  site:arxiv.org "quantum switch" "average fidelity" lower bound non-commuting unitary channels anticommute axis error gate commutation fidelities fidelity estimates two noisy qubit operations dimension witness
m214  site:arxiv.org "quantum switch" "incompatibility" mutual eigenspace disturbance qubit Kraus bounds NCOM commuting channels Gao Mishra interferometric measure channel commutator 2026
m214  site:arxiv.org channel commutator compatibility incompatibility Kraus noncommuting non-commutation quantum switch noncommutativity matrix product 2025 2026 probability bound Pauli
m215  site:arxiv.org "commutator" "average gate fidelity" anticommutator angles randomized benchmarking composition diamond lower bound chi00 qubit infidelities 2026 Pauli coherence noise correlated channels
m216  site:arxiv.org polygon inequalities bistochastic unistochastic two columns orthogonal squared absolute values bracelet inequality phase fidelity minimum trace overlap
m216  site:arxiv.org fixed diagonal states quantum coherence maximum Hilbert Schmidt product minimum overlap phases polygon pure mixed probability distribution square root triangle inequality
m217  qubit channel Kraus commutator norm measured diagonal Pauli vectors probability interference quantum switch upper lower bound entanglement fidelity noncommutativity robustness analytic
m218  "NCOM" "commutator" "Gao" quantum switch channels coherence incompatible observables 2025 2026 entanglement fidelity bounds phase diagonal Pauli joint calibration
m219  site:arxiv.org qubit channels lower upper bound chi00 process matrix products Pauli channel off diagonal coherent errors noise randomized benchmarking composition sharp minimum entanglement fidelity distinguishability covariance 2026
m219  site:arxiv.org Hilbert Schmidt inner product density operators fixed diagonal polygon entanglement fidelity qubit channels Pauli product Choi unitary error correction
m220  site:arxiv.org "quantum switch" correlated noise operations control channel anti-commuting Pauli rotations temporal correlations memory process matrix 2025 2026 identical dephasing channels
m221  site:arxiv.org 2026 quantum switch commutation test calibration fixed order phase global phase causal order visibility photons Procopio Pauli single shot errors switch geometry measurement classical analogue
m222  site:arxiv.org generalization commutation test quantum switch anticommute Paulis "success probability" two operations noise bounds depolarization Pauli channels 2026 switch games fixed order phase
m223  site:arxiv.org angular fidelity "jointly convex" cosine arccos composition lower bound fidelity classical correlated rotations angle addition convex binary probability covariance fidelity coherent error
m224  site:arxiv.org "Fermionic Wave Functions on Unordered Configurations" spin statistics "Berry" rotational exchange geometry 2025 2026 Kuckert 3D relative angular momentum statistics
m225  site:arxiv.org rotation phase projective neutron spinor 4π Rauch Werner 1975 Spinor Euler SU(2) quantum mechanics Global phase observer experiments polarimeter half-integer Sign
m226  quantum channel noncommutativity average Kraus commutator lower bound Pauli twirl gate fidelity orthogonal rotations quantum switch probability diagonal Choi
m227  site:arxiv.org "bracelet" "unistochastic" "polygon" columns probability bistochastic bracelet inequalities Rajchel Mieldzioć triangle closure phases
m227  site:arxiv.org "channels" Cauchy "Gao" "NCOM" commutator Kraus operators noisy gate interference non-commutativity 2025 2026 Pauli
m228  "Fermionic Wave Functions on Unordered Configurations" DOI journal Taylor Goldstein Tumulka 2015
m228  Berry Robbins indistinguishability exchange spin statistics 1997 degeneracy transported spin basis alternative construction assumptions 2000 half spin geometry statistics DOI 2025
~~~
