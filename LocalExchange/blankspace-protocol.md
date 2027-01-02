# 73E · What can a blank output guarantee about the quantum information left in a receiver?

1 January 2027 UTC · [Source 6af0230d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6af0230d8846509c30405a2c46d8093a15291b85) · [Plan](../RESEARCH_PLAN.md)

## Originality screen

Assume a fixed unitary from a d-dimensional code with an independent, possibly mixed receiver to an outgoing probe and a full receiver. Accept a b-dimensional outgoing subspace, record only success and discard the outgoing probe. Compare which-order storage, coherent storage and the record in just an accessible part of the receiver. Seek a sharp bound on mean success when the accepted channel into the full receiver can retain at most Schmidt number k with an untouched reference. Include subnormalized probabilities. Relate inverse decoding to a real Bell test and to [73D's pair prediction](pairprediction.md).

* [Braunstein and Pati, perfect and imperfect hiding](https://arxiv.org/pdf/gr-qc/0603046#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.98.080502), show that hiding from a subsystem has a complementary cost. Here we know average probability of falling in a specified subspace. The receiver may start mixed. Its purification need never be controlled by the decoder.
* [Terhal and Horodecki, Lemma 1](https://arxiv.org/pdf/quant-ph/9911117#page=2), [PRA](https://doi.org/10.1103/PhysRevA.61.040301), and [Namiki and Tokunaga, Schmidt benchmark](https://arxiv.org/pdf/1202.0346#page=3), [PRA](https://doi.org/10.1103/PhysRevA.85.010305), give the standard entanglement overlap bound. Using the rank of a discarded system and reversing a successful projection are conventional tools. Distinguish this conditional test from an unconditional benchmark.
* [Boes et al., Lemma 1](https://arxiv.org/pdf/1804.03027#page=3), [PRX](https://doi.org/10.1103/PhysRevX.8.041016), already show catalytic dephasing with a mixed ancilla of dimension about the square root of the input dimension. Use the known orthogonal unitaries as a control. Compare the project's [dephasing train](trainpurity.md), [unseen phase](hiddenphase.md) and [visible records](separatereaders.md). Exact hiding, dephasing and the square-root dimension cost are prior work.
* Residual comparison — the optimal accepted fraction for a prescribed blank rank and Schmidt-number cap, including incomplete transfers, a Gibbs mixed receiver and an energy-preserving implementation. Compare a coherent inverse with a genuinely unavailable record. Search also covered erasure, conditional benchmarks, optical memories, approximate reversibility and mixed ancillas. Indexed excerpts only for some papers. No priority claim.

## Predeclared comparison

Use symbols d=2 or 4, hidden blank dimensions b=1 or 2. Keep all trial denominators. A receiver at thermal equilibrium has a degenerate random register of dimension b and a storage ladder. Check full word storage and grouping labels with Pauli operations. Compare reduced channels on the retained memory, on the outgoing blank and on a detached label register. At four labels choose gap $\log8$ in thermal units. Check truncations through depth 12 by summing sectors and direct unitary dynamics at small sizes. Include an exactly energy-conserving implementation, a pure random register in place of the mixed one and partial dephasing after capture. Verify a direct inverse with fresh blank against the Choi calculation on independent random unitaries, changing the mixed receiver rank. Check all operator identities to $10^{-9}$. Test whether the record can be localized or shown durable by successful population measurements.

Primary experiment uses the [73D](pairprediction.md) pair of inputs 12 and 21 on the depth-eight ordered memory at gap $\log4$. Test recovery of a reference entangled with these two orders after two successful blanks. The first arm is a separate one-way calibration at .025 true tolerance, .00002 missed flag budget. Measure accepted **and** Bell recovery in the second arm, counting failed writes as zero. Allow .002 additional absolute bias for state preparation and inverse readout. Compare with a copied order in an inaccessible register. One-sided binomial bounds at .0005 per arm, 5,000 pilot and 100,000 primary trials, independent seed 73005 and five standard errors plus .0001. Reject the assumed full coherent reversal if even the upper bound on joint recovery falls below the prediction. Report sensitivity to incomplete copying. Include a simpler benchmark when no thermal assumption is used. No claim on which physical outcome is realized.

## Search log

~~~text
site:arxiv.org which path distinguishability mixed detector Englert visibility accessible information purification mixed states fidelity quantum eraser
site:arxiv.org interferometry "distinguishability" mixed detectors hidden phase memory complementarity environment entanglement which way quality trail
site:arxiv.org "record" "visibility" mixed states environmental which path objectivity dephasing state discrimination quantum Darwinism
site:arxiv.org high probability postselection undoes capture two labels Kraus reversible measurement success conditional state discrimination orthogonality unitary postselected erasure
site:arxiv.org "unambiguous" "deterministic" reversible erase output blank state orthogonality information transfer no hiding theorem approximate trace-norm
site:arxiv.org "no hiding" "approximate" no-hiding theorem mixed ancillary bath information localization Braunstein Pati quantum eraser channel state restoration
site:arxiv.org Helstrom trace distance field detector coherent perfect absorption unitary which order heralding success failure two paths apparatus memory channels complementarity
site:arxiv.org recovery guarantee "entanglement fidelity" postselection unitaries SWAP probability output register blank reversible measurement contraction gentle recovery
site:arxiv.org quantum unmeasurement reversal fidelity probability postselection conditional CP operations trace distinguishability measurement bound equivalent unambiguous erasure
quantum memory "entanglement breaking" probabilistic success benchmark Choi fidelity heralded losses average bound qubit 2/3 conditional erasure
site:arxiv.org "entanglement-breaking" benchmark "probabilistic" quantum memory fidelity postselected qubit erasure measure and prepare trace non increasing
site:arxiv.org "no-hiding theorem" erasure mixed state original unitary recoverability information transfer heat bath probability quantum hiding theorem
site:arxiv.org "no-deleting" "no-hiding" Landauer erasure environment initial state mixed thermalization quantum forgetfulness coherent information recovery
site:arxiv.org "quantum memory" writing reading time reversal adjoint efficiency entanglement fidelity bound absorption photon retrieval Gorshkov control
site:arxiv.org "Kraus" "reverse operation" entanglement fidelity projection success recovery probability inverse Stinespring U adjoint
site:arxiv.org "Schmidt number" quantum channel "benchmark" entanglement-breaking average fidelity entanglement success conditional trace subchannels Namiki Schmidt number witness
site:arxiv.org "thermal" erasure "no hiding" accessible information transfer information to environment memory unitary apparatus heat bath independent degrees
site:arxiv.org entanglement breaking probability rank one post selection unitary erasure "quantum memory" maximum success pure output conditional environment no hiding
site:arxiv.org Helstrom fidelity trace distance lower bound Fuchs van de Graaf subnormalized states postselecting quantum discrimination
site:arxiv.org majorization spectrum broadcast "no information" mixed environment records decoherence visibility fidelity
site:arxiv.org "sequential" spin wave quantum memory time reversal efficiency phase conjugate reversal universal fidelity single photon quantum memory retrieval
"no-hiding" approximate quantum theorem fidelity Braunstein Pati state closeness epsilon purification environment quantum Phys Rev Lett 2007
site:arxiv.org "no-hiding" "approximate" theorem erasure transfer operation distinguishability environment information
site:arxiv.org "postselection" quantum computation rewind unitary U† success squared Marriott Watrous in-place amplification witness projection acceptance squared Jensen
site:arxiv.org "gentle" "undo" measurement return probability reverse projection conditioned input witness pure joint quantum rewind
site:arxiv.org postselection reversal overlap entanglement fidelity purification success squared "Petz" recovery maps Knill Laflamme Barnum Knill
site:arxiv.org "Schmidt number" conditional benchmark "success probability" quantum gate qudit Schmidt-number witness maximally entangled states trace decreasing fidelity
site:arxiv.org "entanglement breaking" "probabilistic" channel Choi state conditional quantum benchmark success probability amplification heralded measure prepare storage
site:arxiv.org "no-hiding" "mixed" hidden correlation randomization quantum secret sharing classical key which path environment mixed reversible hiding
site:arxiv.org "absorption" memory qubit single photon "readout" partial reversal efficiency entangled states optical memory unitarity quantum interference heat bath
site:arxiv.org "mixed environment" minimal dimension dephasing channel b squared fully decohering controlled Weyl operators reservoir dense coding catalyst
site:arxiv.org "dephasing" "sqrt" catalyst dimension mixed environment catalytic erasure randomness dephasing "Kraus" Boes Lie Jeong
site:arxiv.org decohering channels minimal mixed ancilla dephasing Kraus rank sqrt d quantum masking amount of randomness hidden key
site:arxiv.org minimum environment dimension entanglement breaking channels "mixed" ancilla Schmidt rank d Kraus rank lower bound unitary factorization
site:arxiv.org "Schmidt number" small environment dimension bound partial trace initially mixed unitary entanglement breaking success subspace postselection memory
site:arxiv.org "entanglement-breaking" "mixed environment" channel minimum dimension d lower bound unital mixed ancillary states masking catalytic channels
site:arxiv.org quantum channels "mixed environment" minimal rank Choi conditional reset Schmidt fidelity hidden dimension quantum code overhead erasure channel
site:arxiv.org "probabilistic" "Schmidt-number" benchmark success probability partially entanglement breaking trace non preserving heralded conditional singlet
site:arxiv.org "catalytic" "dephasing" "maximally mixed" dephasing dimension work masking 2026
site:arxiv.org "minimum" "entanglement breaking rank" "Kraus rank" channel linear dimension Schmidt projection
Quantum versus classical randomness in general quantum channels dephasing dimension square root Boes Wilming Gallego Eisert Catalytic randomness arxiv
Optimal randomness cost of quantum transitions very noisy dephasing catalyst dimension theorem Boes Arxiv d square root
"dephasing" "catalytic randomness" dephasing map ancilla dimension von Neumann entropy Lie Jeong site:arxiv.org
"dephasing" "catalytic" "Boes" masking quantum system dimension entropy ancilla black holes arxiv catalytic entropy
site:arxiv.org Schmidt number witnesses maximal overlap maximally entangled state Terhal Horodecki Lemma 1 Schmidt number maximally entangled
site:arxiv.org erasure Landauer no-hiding controlled dephasing thermalization quantum information state erasure environment channel
probabilistic perfect measurement entanglement breaking reservoir purity postselected subchannels Choi ratio lower bound entanglement rank
"maximally mixed" Schmidt number channel low rank "mixed ancilla" approximate subchannel dimension unitary mixed bath 2026
~~~
