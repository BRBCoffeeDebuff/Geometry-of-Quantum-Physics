# 73K · How much can the best memory decoder recover given one outgoing probability?

1 January 2027 UTC · [Source 5b3a5773](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5b3a577352a12639814eb977166734d7ddba606b) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality

Ignore the delayed meter. Choose one fixed pure outgoing state. Calibrate its probability a for uniformly random inputs, then ask for the worst possible **optimal** entangled-pair return, maximizing over a decoder on the retained memory alone for each fixed apparatus. Compare an isometric write with pure initial receiver to an initially mixed independent register. Use a fixed maximally entangled test input, deterministic trace-preserving decoder, no conditioning and no assistance from the outgoing side.

* [König, Renner and Schaffner, Theorem 2 and Eq. (20)](https://arxiv.org/pdf/0807.1338#page=8), [IEEE](https://doi.org/10.1109/TIT.2009.2025545), give the exact conditional min-entropy characterization and semidefinite dual. [Bény and Oreshkov, Theorem 1](https://arxiv.org/pdf/0907.5391#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.104.120501), give complementary-channel recovery duality. The complete complement for an initially mixed receiver includes its inaccessible purifier. Compare [no hiding and dephasing](blankspace-protocol.md), and [73J's twin writes](threeblanks.md).
* Closest constructive step — [Gregoratti and Werner, Proposition 8, Eqs. (16–17)](https://arxiv.org/pdf/quant-ph/0209025#page=11), [J. Mod. Opt.](https://doi.org/10.1080/09500340308234541), optimize recovery with a separate polar decoder for each environment result. One can use a single one of those decoders without observing which result occurred. Also compare [leading Kraus polar decomposition](https://doi.org/10.22331/q-2019-08-12-173). Credit that step and the trace formula as prior. Seek a sharp minimization over the unknown write with only the probability fixed.
* [Qubit quasi-inverse, Theorem 1 and Example F](https://arxiv.org/pdf/1909.06118#page=2), [PRA](https://doi.org/10.1103/PhysRevA.101.032109), includes the standard damping example. [Higher dimensions, Theorem 3, Eq. (37)](https://arxiv.org/pdf/2104.06062#page=11), [J. Phys. A](https://doi.org/10.1088/1751-8121/ac13db), bound the corrected average by the fully entangled fraction and largest Choi eigenvalue. [Qubit singlet fraction, Theorem 1](https://arxiv.org/pdf/1401.1388#page=2), [PRA](https://doi.org/10.1103/PhysRevA.90.052304), permits optimizing the entangled input. Here that input is fixed.
* [Recent optimization, Proposition 3, Eq. (9)](https://arxiv.org/pdf/2607.24968#page=3), preprint, uses the square root of a joint state. The present statistic does not specify that state, the Choi eigenvectors or even a leading eigenvalue. Screened related citations and extensions, with some abstract-only access. No claim of priority.

## Predeclared checks

Check d=2,3,4,7, a throughout [0,1] including exact fractions j/d and either side. Seek a sharp universal guarantee for the pure-start case. Exhibit a channel attaining it using contraction singular values and losses. Verify direct state propagation against a sum of squared traces, a semidefinite upper witness and, for qubit-to-qubit channels, a direct search over unitary corrections by quaternion quadratic forms. Test random complex isometries, zero transfer, different bases, and a mixed receiver flag. Keep the pure and mixed preparations separate. Tolerance $10^{-9}$ for finite identities, distinguish cancellation at endpoints. Seed 73011.

A two-state example has a=.625. Test a calibrated damping interaction with a matched phase against an independent random switch between complete transfer and loss with the switch accessible. Design the mixture to give the same output population. Require a proof of optimality for its decoder before using a low score as an upper bound. Also change the decoder phase deliberately. Use 5,000 and 100,000 trials in each arm with one-sided exact limits, .001 total divided equally between a and recovery, guard .002 and .003 absolute biases respectively. Use five standard errors plus .0001. Reject only the combined apparatus, preparation and specified decoder assumptions if the upper return bound falls below the inferred floor. A suboptimal decoder can fail on a perfect memory. No no-go for mixed starts without a separate proof.

## Search log

~~~text
site:arxiv.org conditional min entropy operational meaning optimal recovery Berta Renner Schaffner maximal entanglement singlet fraction decoupling
site:arxiv.org Beny Oreshkov approximate quantum error correction information disturbance complementary channel optimal entanglement fidelity state specific decoder
site:arxiv.org no hiding theorem mixed initial environment inaccessible purification approximate masking mixed state generalized private subsystem min entropy randomness
site:arxiv.org amount of recoverable entanglement subsystem unital mixed ancilla output entropy rank largest eigenvalue guessing probability erasure isometry one shot
"optimal recovery" "largest eigenvalue" discarded system mixed ancilla entanglement fidelity min entropy channel environmental entropy masking
site:arxiv.org min entropy masking private quantum channels randomness hiding mixed output maximally mixed marginal general no hiding theorem quantum memory
site:arxiv.org bounds fidelity of recovery Hayden Preskill black hole finite temperature random mixed inaccessible early radiation output flat unitary side information
site:arxiv.org geometry holographic code correctability decoupling complementary reconstruction fidelity boundary region quantum error correction theorem
site:arxiv.org "amplitude damping" "optimal recovery" entanglement fidelity one sided unitary recovery semidefinite amplitude damping channel identity optimal
site:arxiv.org minimizing fully entangled fraction fixed spectrum Choi state maximum eigenvalue amplitude damping channel entanglement of assistance qubit one way maximal singlet fraction
"fully entangled fraction" "maximal eigenvalue" lower bound two qubit states fixed marginal amplitude damping channel maximally mixed one sided local unitaries
site:arxiv.org amplitude damping channels maximally nonunital qubit complementary output fixed spectrum minimum optimal singlet fraction teleportation trace preserving channel
"conditional min-entropy" "spectrum" "fixed marginals" largest eigenvalue extremal qubit minimization singular value entanglement
site:arxiv.org rank two qubit channel canonical form amplitude damping Bloch nonunital Ruskai Szarek Werner extremal entanglement fraction
site:arxiv.org maximum purity two qubit states fixed marginals least pure compatible reduced states rank quantum marginal problem entanglement fidelity eigenvalues
site:arxiv.org one sided maximally entangled fraction four state fully entangled fraction optimum qubit channel recovery Choi CJ operator largest eigenvalue upper lower bounds
"Quasi-inversion of quantum" amplitude damping bound maximal eigenvalue lower quasi inverse arxiv Choi spectrum eigenvalues
site:arxiv.org qubit channel optimal recovery amplitude damping "quasi-inverse" optimal fidelity eigenvalue bound
site:arxiv.org quantum channels "entanglement fidelity" lower bound "largest eigenvalue" quasi inverse fully entangled fraction achievable fixed Kraus rank
site:arxiv.org mixed unitary environment max min entanglement fidelity recovery "partially" Choi operator lower bound singular values time reversal emission probability
site:arxiv.org "amplitude damping" "entanglement fidelity" generalized qubit channel entanglement fraction unitarity conditional min entropy eigenvalue
site:arxiv.org "optimal recovery" quantum codes max eigenvalue singular values of Kraus operator transpose channel singlet fraction bound entanglement fidelity trace norm
"singlet fraction" "maximal eigenvalue" "amplitude damping" most entangled channel Choi state qubit partial trace one side unitaries
site:arxiv.org state transfer qubit average fidelity excitation conserving bound single transfer amplitude sqrt bose fidelity amplitude damping quantum spin chain
quantum channel recovery "trace norm" Kraus operator polar decomposition one-way reversal entanglement fidelity sum environment outcome Gregoratti Werner optimal correction feedback
"environment assisted" "entanglement fidelity" trace norm Kraus polar decomposition optimal feedback fixed measurement quantum information
"largest Kraus" operator singular value entanglement fidelity lower bound polar decomposition coherence unitarity errors Carignan Dugas leading Kraus approximation
site:arxiv.org "leading Kraus" trace norm polar decomposition fidelity leading Kraus channel bounds coherence
site:arxiv.org error correction "single Kraus" singular values polar decomposition success probability entanglement fidelity trace norm
"entanglement fidelity" trace norm polar decomposition floor function Frobenius spectral norm lower bound approximate correction amplitude damping worst case entropy
site:arxiv.org "optimal correction" quantum lost information classical feedback trace absolute value entanglement fidelity
site:arxiv.org "min-entropy" channel leakage fidelity "masking" pure states rank upper bound min entropy no hiding lower bound reference overlap
~~~
