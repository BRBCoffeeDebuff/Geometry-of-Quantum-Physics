# 24B · From a preparation pulse to joint and local records

28 December 2026 · [Input 37d89fd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/37d89fdd3fe5903b2e5687caee3fb4b5e4e36730) · [Plan](../RESEARCH_PLAN.md)

## Screening decision

These predictions already belong to conventional quantum theory. Use them as benchmarks for the [reconstructed state space](contact.md), with an explicit source and no imported conditional states. No originality claim for this circuit or its correlations.

| Prior work | Relevant result and reuse |
|---|---|
| [Loss & DiVincenzo, p. 4, exchange discussion preceding the XOR sequence](https://arxiv.org/pdf/cond-mat/9701055#page=4) · [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.57.120) | Exchange implements a partial swap. Supply the exchange pulse, its sign and a local phase explicitly. |
| [Zangi et al., Eqs. 10–15](https://arxiv.org/pdf/2212.03413#page=5) · [Entropy](https://doi.org/10.3390/e25030415) | Swapping pure pairs with a Bell analyzer gives the product of the two concurrences in the outcome-weighted mean. Check each output as well as that average. |
| [Branciard et al., Eqs. 21–23](https://arxiv.org/pdf/1112.4502#page=7) · [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.85.032119) and [Gisin et al., Eqs. 3–8](https://arxiv.org/pdf/1702.00333#page=2) · [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.96.020304) | Independent-source inequality and its evaluation for pure links. Use the former's normalization. Source independence, setting independence and local response are distinct premises. |
| [Sun et al., pp. 7–8](https://arxiv.org/pdf/1807.05375#page=7) · [Nature Photonics](https://doi.org/10.1038/s41566-019-0502-7) and [Larsson & Gill, Theorem 2](https://arxiv.org/pdf/quant-ph/0312035#page=4) · [Europhys. Lett.](https://doi.org/10.1209/epl/i2004-10124-7) | Prior independent-source photonic demonstration explicitly discusses remaining detection limitations. Coincidence conditioning changes Bell bounds. Our simulated complete spin analyzer makes no claim to describe a linear-optical station. |
| [Cabello, Eq. 4](https://arxiv.org/pdf/0808.2456#page=2) · [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.101.210401) and [Krishna, Spekkens & Wolfe, abstract and §I](https://arxiv.org/pdf/1704.01153) · [New J. Phys.](https://doi.org/10.1088/1367-2630/aa9168) | Peres–Mermin product test and limits of interpreting its deterministic bound with noisy instruments. Check the ideal algebra and all deterministic assignments. Do not infer a loophole-free test of general noncontextuality. |

These public manuscripts cover the specific calculations below and the distinction between a network model and a postselected correlation. The search did not access every journal version or reconstruct experimental data.

## Comparison before simulation

* Prepare opposite computational inputs. Use an isotropic spin-exchange generator $(XX+YY+ZZ)/2$ in chosen angular units and a calibrated quarter turn of relative phase on one system. The ordinary prediction is unitary evolution and projective measurement. Propagate the matrix exponential on the product input. Check the singlet, no-pulse, partial and sign-error limits, generic local analyzers and CHSH. Compare with a real-space correlation tensor computed analytically. Independently compare the conditional outer states by contraction and by the circuit with no intermediate projection.
* Use a full four-port Bell station on the two inner spins. Run two independent links at $(\pi/4,\pi/4)$ and at biases with amplitude squares $(0.8,0.2)$ on both. Hold out unequal links and a nearly absent interaction. Log each branch probability, concurrence and the weighted total. Test the independent-source inequality using all station outcomes. Remove the source phase as an adverse control. No conditional outcome is to be put into the source.
* Keep every setting and trial. Test a missed record as value zero in the Bell contrasts. Use independently thinning output flags of probability 0.95 on each of three analysis stations as the primary noise example. Test an explicitly local time and energy readout dependent on sign, with additional missed flags and a gate. Check the entire unconditional distribution on the near side under remote choices. Include at least one broken readout that changes a timing or missing statistic. Separate any additional clock law from the source and any global sampling prescription from a local mechanism.
* Use seed 240002 for at least 64 random source/axis checks, then deterministic circuit comparisons, absolute tolerance $10^{-10}$. Use the existing numerical pins. The primary proposed laboratory comparison uses the two maximally entangled links, no postselection and one preselected network statistic. Calculate a prospective simultaneous confidence radius. Keep independent shot uncertainty apart from digital error. The geometric and quantum calculations are predicted to agree exactly for the specified apparatus. The next question is the finite-duration dynamics of the proposed selector when extended to two parties.

## Query record

Web queries except d8 (scholarly index returned no matches).

~~~text
d1  site:arxiv.org spin exchange square root SWAP partial swap Heisenberg coupling singlet preparation single qubit phase quantum dots exchange Loss DiVincenzo sqrtSWAP entangled state
d1  site:arxiv.org exchange interaction quantum dots two spins sqrt swap generating entanglement initially antiparallel spin partial SWAP singlet Bell state local phase Heisenberg time
d2  site:arxiv.org entanglement swapping two partially entangled pure states Bell measurement matrices conditional state determinant concurrence product optimal average concurrence swapping different sources 2024 2025
d2  site:arxiv.org quantum entanglement swapping nonmaximal pure states entanglement concentration singlet probability Bell outcomes one maximally entangled two states concurrence chain
d3  site:arxiv.org entanglement swapping two qubits partial entanglement concurrence average Bell basis swapping adaptive measurements bias Bloch matrix standard formulas measurement tensor network
d3  site:arxiv.org photonic entanglement swapping independent source experiment real quantum network Bell measurement complex numbers bilocal entanglement swapping experiment loophole-free 2025 2026
d4  site:arxiv.org Horodecki CHSH maximum pure state entanglement biased partial Schmidt state concurrence optimal axes Gisin 2 sqrt 1+C^2
d4  site:arxiv.org Peres Mermin magic square measurement contextuality products Pauli matrix state independent experiment inequalities Cabello noncontextuality compatibility loophole
d5  site:arxiv.org bilocal inequality network Branciard swap two independent entangled pairs Bell state measurement inequality sqrt I J 2012 experiment partial entangled pure states bilocality
d5  site:arxiv.org entanglement swapping Bell nonlocality spin exchange biased states CHSH nonbilocality exact correlation probabilities independent sources detectors efficiency no postselection
d6  site:arxiv.org no signalling local timestamps timing coincidence Bell experiments no-signalling marginal time tags remote settings local records selective detection loophole Larsson Gill
d6  site:arxiv.org entanglement swapping network Bell correlations threshold detection trial assignment postselection no-signalling coincidences time tags loophole-independent sources detection efficiency calibration
d7  site:arxiv.org biased entangled qubit exchange source singlet operation entanglement swapping Bloch concurrence swapping "partial swap" CHSH Gisin pure state network unequal interaction times correlation tensor
d7  site:arxiv.org "measurement contextuality" Mermin square projective observables noncontextuality loophole operational compatibility sequential measurements bounds disturbance Pauli Cabello experiment
d8  site:arxiv.org "partial swap" "entanglement swapping" exchange interaction entanglement generation spin qubits Heisenberg Bell pairs tilted partially entangled concurrence network 2026
d9  "Quantum Computation with Quantum Dots" exchange square-root swap Loss DiVincenzo Heisenberg site:arxiv.org
d9  site:arxiv.org spin qubits Heisenberg partial swap entanglement creating singlet using phase rotation on one qubit square root of swap operations demonstrated
~~~
