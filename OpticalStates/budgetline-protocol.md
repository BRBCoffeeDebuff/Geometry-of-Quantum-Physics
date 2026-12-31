# 40A · How often can a local signal leave the line empty?

29 December 2026 UTC · [Source 2dc46d2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2dc46d258905b7de051f312a2ddddc0f11068c31) · [Feasible carrier family](retune.md)

## Originality screen

For the same cubic photon let $J(d)$ be the supremum of the joint probability of a signal **and** global vacuum after a photon launch, among interval instruments with blank signal probability at most $d$. This joint rate is $pF$ in 39Z. Ask for a sharp small-$d$ equivalent and the cost of approaching it with a single retuned mode.

* [Falcone and Conti, Eq. (8)](https://arxiv.org/pdf/2509.11599#page=3) and [2026 sequel](https://arxiv.org/pdf/2601.10354) bound local signal rates by exterior approximations. [Blanco-Romero and Almenares Mendoza, Prop. 1](https://arxiv.org/pdf/2605.18640#page=2) use the identity between the norm of an adjoint on vacuum and a modular square root. [Figliolini and Guido, Thm. 1.4](https://www.numdam.org/article/AIHPA_1989__51_4_419_0.pdf#page=5) and [Lemma 3.6, Eq. (3.21)](https://arxiv.org/pdf/1511.09027#page=20) give the free-field reduction to the one-particle modular operator. Thus simultaneous weighted norm bounds on the transition amplitude are a standard tool. They do not by themselves show that a bounded local operation can approach a proposed envelope.
* Closest in the repository are [26E §§2–4](../Fields/local-proof.md) on a different packet and the signal rate alone, [26H](../Fields/sensitivity-proof.md) on frequency budgets for that packet, and [39Z](retune-proof.md) on the same cubic and a smooth single-carrier witness. Reuse the doubled oscillator geometry, the regularized mode selection idea and the one-to-zero operation. A logarithmic power in the cubic problem has to be checked separately. Neither the earlier analytic packet exponent nor the single-carrier efficiency has been shown optimal here.
* [Multimode subtraction](https://arxiv.org/abs/2108.02636) studies conditional photon removal and mode selection. [Recent work on finite energy and dead time](https://arxiv.org/abs/2606.18133) treats stochastic sensing. These use different objectives and operational restrictions. Use standard quantum probabilities and a complete outgoing vacuum test. Classical transmission-line propagation alone has no corresponding discrete probability law.
* Searched the local detector inequality and subsequent work, earlier and later modular identities, matched filtering, state discrimination and mode-selective subtraction. Public manuscripts and indexed records only. Some hits were unrelated or available as abstracts. No priority inference.

## Frozen comparison

1. Fix the state and gate exactly as in 39Z. Allow all bounded local yes operations with private independent equipment. Derive a bound valid for the entire algebra. Try a matching retuned one-mode construction. Require finite physical frequency for each member of a physical comparison, report the cost as the blank budget decreases and distinguish the energy of a normalized excitation from work on an individual trial. A construction attaining the ideal law only with infinite frequency must be identified.
2. Compare the finite envelope, a constructed joint signal, the 39Z carrier and a whole-mode control. Include the corresponding marginal $p$ and $F$ where available. Test $d=10^{-4}$ as primary, $10^{-2},10^{-8},10^{-16},10^{-32}$ as scale checks, holding out $10^{-6}$ and $10^{-24}$. Change integration range and order independently. Seek $10^{-8}$ relative agreement on positive probabilities in the main table, a second derivation or numerical method and a broken normalization check. Retain all failed variants and separate asymptotic from finite effects.
3. Price a finite test of an upper bound with calibrated uncertainty. Count every launch of both preparations. Ask what one unexplained assumption has been removed and reassess whether there is an independent geometric derivation of a photon or an individual payment.

## Searches

~~~text
1 site:arxiv.org quantum theory single photon dark counts relativistic local measurement optimal transition probability to vacuum contraction Reeh Schlieder absorption rates small noise Falcone Conti one particle
1 site:arxiv.org local operations conditional vacuum fidelity photon subtraction substate theorem Araki Masuda relative modular operator norm constraint single photon detection filtering chiral interval
2 site:arxiv.org hypothesis testing algebraic quantum field theory small alpha one shot local observable Reeh-Schlieder relative Tomita modular spectral density single particle local thermal Neyman Pearson error exponents
2 site:arxiv.org relative modular operator spectrum single shot discrimination local operation transition amplitude smoothed divergence von Neumann algebra CFT chiral field one photon
3 site:arxiv.org optimized time limited single photon absorption temporal modes detector finite time field outputs vacuum excitation probability window mean frequency dark count upper bound
3 site:arxiv.org single mode thermal noise local measurement matrix element fidelity unambiguous removal thermal photon added Gaussian wave packet quantum detector displacement
4 site:arxiv.org "transition probability" local algebra purification max fidelity Reeh Schlieder norm constraint state probability filter vacuum approximation Connes cocycle state preparation remote
4 site:arxiv.org transition probability local contraction dark count constraint Fisher information photon added thermally weighted Gaussian modes angular diamond chiral scalar single particle measurement quantum field
5 site:arxiv.org thermal covariance inverse filter matched filter Gaussian quantum optics mode-selective heralded photon subtraction SNR detection noise frequency bandwidth one photon regularized matched waveform
5 site:arxiv.org 2025 2026 Neyman Pearson Gaussian quantum receiver mode selectivity single photon quantum communications thermal spectral matched filter local operations
6 site:arxiv.org modular theory one particle real subspace standard modular group KMS relation Weyl massive scalar free quantum field Tomita adjoint projection von neumann local algebra Brunetti Guido Longo
6 site:arxiv.org "second quantization" Tomita operator standard subspace Weyl von Neumann algebra first quantization modular conjugation boson Stinespring
7 site:arxiv.org "probability" "local" Reeh Schlieder Reeh-Schlieder cost norm operations success approximation fidelity one particle modular energy Tomita quantitative postselection 2026
7 site:arxiv.org limit vacuum detection probability finite time switching chiral massless particle filter matched mode wavefunction modular one-photon vacuum dark counts theorem 2026
8 site:arxiv.org localized positive frequency wavepacket causal filter optimization exponential tails Paley Wiener truncated Hilbert transform prolate Hardy conditional dark count Fermi function
8 site:arxiv.org Slepian Gaussians positive negative frequencies operator variance optimal temporal modes derivative energy Sobolev constraint time limited wave packet localized annihilation
9 "second quantization" "Tomita operator" Weyl CCR Bosonic real subspace theorem Longo arxiv modular data Araki Figliolini Guido
9 "second quantization" "modular operator" "standard subspace" arxiv CCR Fock algebra Tomita theorem 2024
10 site:arxiv.org "single particle" "Tomita" operator CCR standard subspace local algebras second quantization real subspace current modular operator thermal
~~~
