# 71Z · Can a delayed wave and its energy reading check one another on a coherent input?

1 January 2027 UTC · [Source c15ce266](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c15ce266c41a49e1821a19405b538dd34c34c995) · [Plan](../RESEARCH_PLAN.md)

## What is already known

Compare physical time translation with a phase supplied by the reported energy divided by an independently fixed action. Count failures of phase cancellation unconditionally. Treat controlled evolution and measurement feedback as prior work.

* [Emori and Tajima, arXiv:2309.14172v5](https://arxiv.org/abs/2309.14172), and especially [arXiv:2512.22643v3, Fig. 3, Theorem 2, (22)–(23) and text after (24)](https://arxiv.org/pdf/2512.22643#page=7), both preprints as accessed, describe recovery by exactly this kind of recorded-value phase and derive the Ozawa–Hall error via the weak-coupling susceptibility. See also [Mazzola et al., (3) and Fig. 1](https://arxiv.org/pdf/1301.7030#page=2), [PRL (2013)](https://doi.org/10.1103/PhysRevLett.110.230602), on ancilla interferometry for work. The two branches in our convention are identity and forward evolution, which for coherent inputs need not have the same common evolution as opposite kicks.
* [Ozawa, Theorem 3.2](https://arxiv.org/pdf/quant-ph/0501081#page=9), [Annals of Physics (2006)](https://doi.org/10.1016/j.aop.2005.08.007), already identifies perfect correlations with equality of functions on the generated subspace. [Hegerfeldt, Theorem 2](https://arxiv.org/pdf/quant-ph/9809030#page=6), Annalen der Physik (1998), supplies the semibounded time uniqueness argument. See [71X](quietoperator-protocol.md) for the noise-operator issue.
* [Boixo, Knill and Somma, (6), Lemma 2 and §II C.1](https://arxiv.org/pdf/0903.1652#page=4), arXiv version of [Eigenpath Traversal by Phase Randomization (2009)](https://www.nist.gov/publications/eigenpath-traversal-phase-randomization), give characteristic-function multiplication and a known-gap random time.
* Narrow question after these precedents. What does a **finite** time interval of exact cancellations imply? What uniform bin accuracy follows at finite precision from one coherent input, including the single half-period comparison for two levels? Compare with [71Y](binerror.md). No priority claim for the protocol, dephasing or cyclic-subspace criterion.

## Prior decision rule

Keep one independently calibrated generator $K$ in inverse seconds, an action $J_0$ and a meter measuring energy in joules. For a two-level code choose frequencies $1,3$ in reference units and equal amplitudes, meter labels $J_0,3J_0$ times the reference frequency. Use one delay $\pi/2$ in inverse reference frequency. As in 71Y, certify worst bin error below .20 only for zero failures in 400 trials, now without input labels. Aim for false certification below .001, inclusive mean bias .0001 from independently tested phase, coherent control, reference level populations, loss, dead time, detector stability and dark events. All attempts must supply a flag and a bin or be charged as failures. No claims of power for secondary variants.

Compare a direct two-arm evolution including feedback with its squared norm, a full-period blind spot, a rotated meter including the false zero of 71X, incorrect phase sign, missing support, a hidden control phase, and a held-out noncommensurate three-level spectrum. Compare timing grids with exact integration at two resolutions. Test independent phase variation of coherent inputs and an actual continuous scale mismatch. Matrix and analytic checks to $10^{-10}$. Seed 71026, sample 400 and 40,000 binary trials for diagnosis within five predicted standard errors plus one count. Keep the primary decision at 400. Separate a bin label from an unrounded energy measurement.

## Search log

~~~text
quantum measurement error distribution full counting statistics Ozawa noise characteristic function interferometer conditional measurement outcome Ramsey energy POVM tester
interferometric protocol quantum measurement error ancillary qubit controlled time evolution compare energy measurement outcomes feedforward dark probability
quantum phase estimation verifying energy measurement with controlled time evolution measurement outcomes validation eigenvalue estimation soundness POVM
Ozawa measurement error locally uniform phase average characteristic function noise operator quantum tests POVM neutron
Ramsey interferometry characteristic function work distribution energy measurement POVM ancilla controlled time evolution Dorner Mazzola
quantum clock calorimeter test photon energy relation phase time delayed pulse measurement in eraser interference phase compensation
quantum eraser energy resolving detector temporal double slit spectral resolution time delay interference which time delayed photon
"measurement" "error" "Ozawa" quantum measurement characteristic function disturbance coherence loss ancilla qubit operational measure controlled phase
"operational" quantum measurement error "coherence" ancillary qubit disturbance Ozawa measure Lee Tsutsui 2025 controlled
"irreversibility" Ozawa quantum measurement error coherence qubit disturbance Tajima quantum 2024
"measurement error" "irreversibility" Tajima error controlled unitary quantum Fisher information error
"controlled" "error" Ozawa dephasing Ancilla weak measurements joint probabilities Lund Wiseman error disturbance
quantum measurement verification Ramsey interferometry fractional query energy phase kicked feedback measured eigenvalue phase estimation energy readout
"Ramsey" arbitrary measurements characteristic function work generalized energy measurements interferometer Talkner
Fourier transform spectrometer photon energy resolution relation dark port postselection erasing quantum time delays detector
quantum verification measurement error unitary intertwining observable Naimark dilation Ozawa measurement accuracy projectors state-dependent
"Emori" "Tajima" "finite" recovery "error" measurement irreversibility Ozawa ancilla measurement error finite coupling accuracy sound complete
"Error and Disturbance as Irreversibility" measurement errors finite precision protocol 2026 "Ozawa" ancilla
controlled time evolution verification quantum measurement observable certification phase estimation energy measurement finite spectrum random times phase feedback eigenvalues
Ozawa perfect correlation accuracy observable cyclic subspace measurement probability reproducibility functions relation spectral projectors theorem
self-adjoint semibounded operator positive frequencies boundary uniqueness time interval spectral measure Hegerfeldt theorem vacuum analyticity
finite time energy measurement operator measurement verification random time energy spectrum dephasing gap quantum Fourier phase feedback discrimination
randomized time evolution eigenstate filtering quantum algorithm spectroscopy triangular time distribution sinc phase estimation energy measurement verification
measurement accuracy error Fourier transform phase detection "Ozawa" Naimark controlled measurement correlation quantum computing
randomization method quantum dephasing exact eigenbasis product cosines Boixo Knill Somma random time known gap
random time evolution "exact dephasing" eigenpath traversal energy gap characteristic function quantum channels phase estimation Boixo
site:arxiv.org Ozawa quantum perfect correlations 2006 cyclic subspace measurements
site:arxiv.org Hegerfeldt positive energy theorem intervals instantaneous spreading localization analyticity lower half plane
site:arxiv.org Dorner Mazzola Ramsey work characteristic function measurement 2013
site:arxiv.org verification "phase estimation" detector measurements certification interferometry Ramsey readout relative phase quantum energy
~~~
