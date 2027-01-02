# 88O · Can the source wave itself program the difference phase?

2 January 2027 UTC · [Source c1349824](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c13498245e046d56642eaf6bc19ca127c176a0d6) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Remove direct numerical knowledge of $p$ from the [phase comparison](twodrifts.md). Give a processor $n$ identical qubits with unknown amplitude $\sqrt p$ on the marked basis state and arbitrary common relative phase. It must implement $\operatorname{diag}(1,e^{iap})$ on a separate unknown probe with no heralded failures. Measure error by the largest trace distance including a reference, equivalently half the diamond norm for the channel difference. Require worst-case performance over the program parameters. The share $x$ can initially be supplied separately. Also test independent copies of both quantities. No state-preparation unitary, inverse or classical gain label is supplied.

## Screen

* Exact programming is already ruled out by [Nielsen and Chuang, Phys. Rev. Lett. 79, 321 (1997)](https://doi.org/10.1103/PhysRevLett.79.321), [Result before Eqs. (6)–(8)](https://arxiv.org/pdf/quant-ph/9703032#page=2). Different unitaries require orthogonal programs. See also the [earlier switch problem](../OpticalStates/turnprogram.md). No novelty sought there.
* [Kimmel et al., npj Quantum Information (2017)](https://doi.org/10.1038/s41534-017-0013-7), [Theorem 5 and the diagonal pair immediately after it, plus Theorems 9–10](https://arxiv.org/pdf/1608.00281#page=7), give optimal order for density matrix exponentiation and linear combinations. [Go et al., Quantum Science and Technology](https://doi.org/10.1088/2058-9565/ae075b), [Theorem 2, Corollary 3 and Theorem 5](https://arxiv.org/pdf/2412.02134#page=10), give nonasymptotic upper and lower sample bounds. Dephasing a program qubit gives a diagonal density matrix, so the order in the number of copies is strongly anticipated. We seek the leading constant in the restricted phase task, including a lower bound even when pure copies are available.
* [Hayashi, Horibe and Hashimoto, Phys. Rev. A 73, 062322 (2006)](https://doi.org/10.1103/PhysRevA.73.062322), [Eq. (21) and discussion](https://arxiv.org/pdf/quant-ph/0512037#page=3), find independent projective measurements with a biased estimate for a Haar-average quadratic criterion. See [a subsequent extension](https://arxiv.org/abs/quant-ph/0610014). Here an output channel must be close after averaging over its internal records, uniformly in the unknown preparation. This is a different risk from the mean error of an estimate.
* Checked subsequent Hamiltonian simulation, programming, quantum Bernoulli factories, functional estimation, positive polynomial constraints and reuse. Public records and selected full texts, incomplete forward citation coverage. No priority claim.

## Decision and tests

Seek an exact finite minimax reduction and a sharp asymptotic at fixed nonzero $a$, or show which available prior already implies it. Compare separate count-and-rotate, coherent coupling to all source copies, and a free classical label. Check zero scale, pure endpoints, tied gains, changing source phase and loss of fringe contrast. Keep at least one broken recovery claim. Independently propagate small joint states and check output trace distance or fringe error to $10^{-10}$, test uniform asymptotic scaling over increasing copy counts and report the finite correction. Check the difference between returning each copy and the full joint state. Supply a feasible readout and sample budget. Do not extrapolate to all hardware couplings.

## Search log

~~~text
site:arxiv.org sample based Hamiltonian simulation expectation scalar functional tr(A rho) phase kickback optimal density matrix exponentiation sample complexity
site:arxiv.org "phase" "expectation value" encoding phase gate from copies unknown state probability to quantum amplitude or phase quantum samples
site:arxiv.org unknown qubit program phase shift programmable gate angle expectation z phase gate approximate optimal mixed diagonal qubit programmable processor
site:arxiv.org quantum state exponentiation optimal simulation sample copies Kimmel expectation values simulating Hermitian-preserving maps diagonal
site:arxiv.org quantum Bernoulli factory transform probability phase qubit phase function amplitude coherent erasure input state unknown relative phase
site:arxiv.org phase rotation ability for quantum programs pure state diagonal programmable quantum gates Nielsen Chuang phase fidelity programmability continuous parameters
site:arxiv.org quantum sample access non asymptotic "sample-based" Hamiltonian exponentiation density 2026 channel diamond phase gate sharp
site:arxiv.org approximate programming unitary expectation value non destructive reusable program sample Hamiltonian simulation superpositions recycling input copies phase
site:arxiv.org "sample-based Hamiltonian simulation" 2026 exact constants sharp asymptotic diagonal upper and lower bounds Go Wilde optimal
site:arxiv.org sample-based Hamiltonian simulation diagonal classical commuting states optimal program copies variational sharp minimax dephasing coherent phase 2026
site:arxiv.org phase gate expectation "density matrix exponentiation" optimal Bernstein polynomial Bernoulli parameter quantum copies sample Hamiltonian
site:arxiv.org programmable quantum gate unitary learning asymptotic constant Choi error programming mixed qubit phases 2026 optimal n copies
site:arxiv.org Bernstein operator complex polynomial constrained coefficients disk approximation rate saturation positive modulus Bernoulli factory analytic probabilities
site:arxiv.org "optimal quantum measurements of expectation values" unknown phase qubit pure i.i.d. Hayashi Horibe minimax phase loss collective measurements unknown observable sample average
site:arxiv.org sample based Hamiltonian simulation reuse copies phase disturbance catalytic control expectation weak measurements 2026
site:arxiv.org "sample-based" Hermitian-preserving maps density matrix exponentiation known expectation Hamiltonian optimal phase gates mixed state samples "asymptotic"
site:arxiv.org i.i.d. "Optimal estimation of the expectation" Hayashi pure states sample mean phase nuisance minimax copies unknown parameter qubit
site:arxiv.org "Hamiltonian simulation" "sample" 2026 "Go" Kwon Wilde density matrix exponentiation lower constants minimax optimal copies state exponentiation asymptotically tight
site:arxiv.org estimating function of quantum state sample mean quantum Cramér Rao Bernstein polynomials phase minimax expectation pure state 2026 quantum functional estimation
site:arxiv.org Bernoulli minimax risk quantum phase estimation cos loss binomial sample mean worst case constant Cramer Rao bounded bias
site:arxiv.org "catalytic" "density matrix exponentiation" copy consumption catalytic samples expectation state exponentiation 2025 2026
"Optimal estimation" "expectation value" "Horibe" pure states operator observable measurement qubit 2006 Ishida optimal pure Hayashi
"optimal" quantum average expectation values repeated copies measuring observable each copy D'Ariano Giovannetti Perinotti expectation sample average
~~~

## Additional return comparison before testing

[Yang, Renner and Chiribella, Phys. Rev. Lett. 125, 210501 (2020)](https://doi.org/10.1103/PhysRevLett.125.210501), [Supplement Eq. (A12)](https://arxiv.org/pdf/2007.10363#page=6), derive approximate joint program recovery with forward and inverse gates and square-root error. Here require one forward call and the same original source copies returned in product with its result. Seek matching orders of worst trace distance for this extra task. Compare distinguishability of two different inputs before and after the ideal map, and separately check whether individual marginals are a sufficient test. This is a channel test, beyond the ordinary fringe average.

~~~text
site:arxiv.org approximate catalytic programmable quantum processor disturbance reusability joint program returned gate simulation minimax nonorthogonal Nielsen Chuang reuse embezzling
site:arxiv.org catalytic programmable gates "program state" returned approximate unitary learning quantum channels recycling bound square root Yang Renner Chiribella
site:arxiv.org reusable quantum program copies catalyst Hamiltonian simulation quantum samples returning training states disturbance density matrix exponentiation no programming
site:arxiv.org approximate quantum control catalytic coherence no broadcasting asymptotic disturbance trace distance nonorthogonal control phase reference reuse
site:arxiv.org generalized quantum state transformation trace distance approximate two pure states CPTP pure to pure optimal fidelity state dependent cloning
~~~
