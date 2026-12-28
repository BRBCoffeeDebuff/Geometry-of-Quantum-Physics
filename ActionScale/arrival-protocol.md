# 33F · Before asking a sharp excitation to send a signal

28 December 2026 UTC · [Source 1f66697](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f66697b9a94f0fce491c6d8ebebca5d6901d49a) · [Local energy test](local-proof.md)

**Question.** Under conventional autonomous evolution $U(t)=\exp(-itH/\alpha)$, can the local thermal test for a fixed energy change bound the change in a later record? Use the same Hamiltonian and an independently supplied action $\alpha$. Separate the stationary response on a successful branch, the unconditional influence of a complete source operation on a remote receiver, and changes already present from conditioning. Compare a direct commutator bound and one using a local thermal residual and only an upper estimate on the affected interactions.

## Closest statements

* Lostaglio et al., [PRX 5, 021001 (2015)](https://doi.org/10.1103/PhysRevX.5.021001), [Eqs. (4)–(7)](https://arxiv.org/pdf/1410.4572), give the established time-translation mode argument. A transition of definite frequency defines a covariant branch. The zero-mode conclusion follows immediately. See also [dynamical symmetries Eq. (9)](https://arxiv.org/pdf/2003.01035). No claim that the exact obstruction is new.
* Kim et al., [PRE 92, 012128 (2015)](https://doi.org/10.1103/PhysRevE.92.012128), [Eqs. (11), (15)–(16)](https://arxiv.org/pdf/1410.4186), bound slow local changes via a small commutator. [Thermal quantum speed limit, PRA 103, 062204 (2021), Eq. (8)](https://arxiv.org/pdf/2005.06416), treats a perturbation of the Gibbs Hamiltonian. [Quantum 6, 884 (2022), Eqs. (17)–(18)](https://arxiv.org/pdf/2207.05769), uses an operator overlap weighted by a stationary state. [Recent thermal-time preprint Eq. (5)](https://arxiv.org/pdf/2612.36988) uses a modular energy variance. Compare to a bound in terms of the measured gap mismatch after a local filter.
* Christandl et al., [PRL 92, 187902 (2004)](https://doi.org/10.1103/PhysRevLett.92.187902), [Eq. (8) and paragraph below](https://arxiv.org/pdf/quant-ph/0309131), give perfect one-excitation transfer on three sites. Use the same exchange as a moving control and check finite temperature and an incoherent local flip.
* Searched symmetry, operator spreading, thermal speed limits, work fluctuations, and spin transfer. Indexed literature and named sections. The possible added value is an explicit relation from the small local state in 33E to a later probability despite a large exterior. No priority claim.

## Test before calculation

On three qubits take $H=\sum n_i+g\sum(\sigma_i^+\sigma_{i+1}^-+\mathrm{h.c.})$, with $g=0,.02,.1,.3$, $\beta=\log4$, $\alpha=1$. Apply the local channel with separate raising and lowering outcomes at the first spin, with proposed changes $d=+1,-1$. Compare the last occupation to a no-operation control at the same time. No feedback. Check both branches, their mixture, local mismatch, full transition distribution and trace distances for times 0 to 12 and the first transfer time. Hold out a nonuniform four-spin chain with site fields and complex hopping. Include a correlated Gibbs input, a source with only one certified branch and a switched Hamiltonian after certification. Seek a finite-time bound independent of the spectrum of the exterior. Fail it on any distance violation above $10^{-10}$.

Independently compare direct matrix exponentiation, energy-basis evolution and exact three-site exchange at the transfer time. At $g=.3$ compare the unconditional occupation for the source and no source, one predeclared positive difference above .20 at the first transfer time with .02 per-arm bias and 4,096 independent attempts per setting, seed 3306001. Include missed detections in the bias budget. This tests a zero-influence null. Do not claim that a nonzero coupling passed an exact gap test. Estimate the error from separately calibrated local scores and assess a finite-resolution failure. No speed-of-light claim.

## Search ledger

~~~text
n7128  quantum speed limits thermal state energy change transition operator two-time correlation functions finite temperature bounded dissipated work operator quantum speed limit Kubo commutator
n7129  local quench quantum speed limit thermal state Gibbs energy increase relative entropy work commutator logarithmic growth quench time evolution distinguishability
n7130  quantum resource theory modes of asymmetry fixed Bohr frequency Kraus operator covariance stationary states preserve stationary systems energy shifts
n7131  strictly local dynamical symmetries eigenoperators operator spreading quantum many-body localized oscillations no propagation fragmentation eigenoperator quantum scars
n7132  quantum fluctuation theorem thermodynamic quantum speed limit Jarzynski protocol energy work distribution characteristic function cosine dissipated work bounds fidelity
n7133  quantum speed limit thermal correlation functions Kubo Mori local operator bound inequality cosh sinh excitation spectrum dissipated work Bogoliubov Harris Falk Bruch
n7134  quantum speed limits from non-equilibrium energy shifts thermal quantum state local operator imaginary time quantum Fisher information double commutator Hamiltonian time derivative
n7135  site:arxiv.org approximate eigenoperator inequality quantum scar relaxation thermalization lifetime slow operators commutator prethermalization quantum speed limit
n7136  site:arxiv.org thermal quantum speed limit local perturbation temperature Shiraishi Il'in Lychkovskiy commutator Gibbs state speed limit
n7137  site:arxiv.org quantum speed limits operator flows response functions sum rule thermal quantum speed limit commutator linear response time correlation spin
n7138  site:arxiv.org time translation covariance Kraus operators definite energy shift modes of asymmetry Marvian Spekkens thermal operations eigenoperators
n7139  site:arxiv.org quantum speed limit postselected state thermal quench local probe fluctuation theorem energy change distribution
n7140  site:arxiv.org speed limits thermal state observable quantum Fisher information commutator double commutator bound response energy speed limit recent 2026
n7141  site:arxiv.org slow operators commutator norm thermalization spatial support operator spreading dynamical symmetries local no information eigenoperators
n7142  "Quantum speed limits on operator flows and correlation functions" doi
n7143  "Slowest local operators" 1410.4186 doi physical review
n7144  "quantum coherence, time-translation symmetry and thermodynamics" 1410.4572 doi
n7145  "quantum speed limit for thermal states" 2005.06416 doi
n7146  "quantum speed limit" "dissipated work" characteristic function thermal state Jarzynski trace distance speed limit operator local quench heralded state
n7147  site:arxiv.org local detector instruments no signalling initial steering conditional updates trace preserving spacelike causality Lüders detectors non-selective outcomes propagation
n7148  site:arxiv.org perfect state transfer 3 spin chain XX nearest neighbours uniform chain P3 transfer mirroring Christandl equation
n7149  site:arxiv.org Gibbs local quench XX spin chain propagating signal response local flip at finite temperature
n7150  quantum operations energy shifts strong symmetries Kraus operators fixed nonzero Bohr energy Gibbs eigenoperator local signaling time covariant operations instrument
~~~
