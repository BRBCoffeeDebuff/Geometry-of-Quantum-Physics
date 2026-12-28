# 26F · Can fixed wave inputs keep up with a changing detector?

28 December 2026 UTC · Input [0e5ef14](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0e5ef14f733bbb6b5331ed03d2c14d84742681aa) · [Interval optimum](local.md)

**Smallest claim.** Fix finitely many local linear canonical pairs of a free field, with a mixed Gaussian vacuum on every independent oscillator after symplectic diagonalization. Compare that vacuum with one incident photon. At vacuum click budget $d$, can any binary readout of those fixed inputs keep up with Note 26E as $d$ tends to zero? Seek an exact coefficient of $d\log(1/d)$, including coherence between creating and removing a quantum in the accessible modes. Identify what must change to escape this law.

## Literature checkpoint

* [Ruep, CQG 2021, Lemma 14](https://arxiv.org/pdf/2103.13400) establishes mixedness of the restricted state under cyclicity. [Grimmer, Torres and Martín-Martínez, PRD 2021, Eqs. 22–26 and discussion after Eq. 26](https://arxiv.org/pdf/2108.02794) show how local modes can approach purity if one varies the smearings. [Perche et al., PRD 2024, App. B](https://arxiv.org/pdf/2310.18432) distinguish a confined probe normal mode. Varying the profiles or supplying a pure auxiliary system differs from fixing the accessible part of the input field.
* [Dragan et al., CQG 2013, Eq. 18](https://arxiv.org/pdf/1203.0655) give a localized mode counting prescription. [Bruschi et al., PRA 2010, Eqs. 15–16](https://arxiv.org/pdf/1007.4670) give the two-sided one-particle state in a squeezed pair, including both amplitudes. [Barnett et al., PRA 2018, Eq. 34 and Fig. 4](https://arxiv.org/pdf/1806.09475) give thermal subtraction and addition statistics. [Walschaers et al., PRA 2017, Eq. 50](https://arxiv.org/pdf/1708.08412) derive the multimode Wigner function for single addition or subtraction. These state formulas and the linear growth of the diagonal likelihood are prior.
* **Closest decision problems.** [Guerrini et al., IEEE JSAIT 2020, Eqs. 3 and 26, p. 473](https://doi.org/10.1109/JSAIT.2020.3012944) include a thermal versus photon-added thermal pair in their minimum error family. At zero displacement this includes a commuting limit of our problem. Its photon-number threshold and the associated rare tail are elementary. [Cohen and Wilde, Phys. Rev. Applied 2022, Fig. 2 and Eq. 7](https://arxiv.org/pdf/2109.01601) compare ranging decisions against a thermal background. [Zhuang, Zhang and Shapiro, JOSA B 2017, §1 and Eqs. 3–4](https://arxiv.org/pdf/1703.02463) study constrained testing with signal and idler. Neither the general Neyman–Pearson test nor the use of thermal tails is a new method.
* [Blanco-Romero and Almenares Mendoza, preprint Eqs. 7–11](https://arxiv.org/pdf/2605.18640) provide related modular preparation bounds. [Note 26E sources](local-protocol.md) cover local detection in the full interval, which permits retuning the input profiles. Here the question is the sharp one-use limit for fixed finite access, even allowing an arbitrary quantum readout, and its loss under number dephasing.

Checked earlier field-mode and counting derivations, title and topic follow-ups on local purity, thermal discrimination and postselection, and the neighboring quantum illumination and resource literature. Access limited to indexed public records, preprints and available manuscripts. No assertion of priority. A coefficient for coherent finite-mode access would need independent review.

## Comparison before computation

1. Keep the chiral photon and $R=\tau=1$ from 26E. Use two fixed real input smears $f(t)=(1-t^2)^3$ for $|t|<1$ and zero elsewhere, $g=tf$. Permit canonical rescaling and arbitrary downstream binary effects. Freeze the input pair. Hold out powers 2 and 5 and phase reversal of one purified amplitude. Compare against number-only decisions, a single homodyne threshold and the retuned 26E counter. Pure vacuum in a global mode and a hard photon-number truncation are broken controls. No fitted parameters.
2. Test $d=10^{-4}$ primarily and vary over $10^{-2}$ through $10^{-12}$. Derive a sharp all-effects coefficient from the weighted quadratic form in a finite thermal system. Require matching lower and upper bounds, including noncommuting signal states. Try rotated bases, degeneracy, a signal orthogonal to the accessible modes and a vanishing temperature. Test at least one two-mode coherent example. The finite result should imply an obstruction or resource requirement for 26E. Make no identification of an effective oscillator energy with the work to run a physical detector.
3. Check the smears in frequency and time, vacuum covariance, the pure-pair trace against the reduced state, commutation, and the effect of truncation independently. Compute feasible finite tests and upper bounds by spectral optimization. Require $10^{-7}$ absolute agreement for order-one input moments, $10^{-9}$ absolute on the reduced density comparison, and a final probability gap below $10^{-7}$ in the primary case. Refine frequency range, basis dimension and threshold separately. Use no stochastic sampling or empirical fits. Preserve failed approximations.
4. Distinguish a simulation of one specified mode from a built detector. For a fixed calibrated mode at the primary budget compare an explicit coherent decision with the best number-only decision. Report a precision and independent-trial requirement at simultaneous 95% coverage with a systematic allowance of $10^{-5}$ per probability. Define the narrowest rejection condition before data. Use a diagnostic phase flip with the original readout fixed. If neither access nor the required errors can be certified, report the limitation.

## Queries

28 December 2026 UTC. Scholarly search m855–857, m872–873, m895–896, m910–911, m922–923. Web otherwise.

~~~text
m838  site:arxiv.org single photon detection single copy Neyman Pearson optimal "thermal" photon added thermal state false alarm probability asymptotic quantum
m839  site:arxiv.org optimal hypothesis testing bosonic thermal background single photon excitation ROC error tradeoff dark counts asymptotic false alarm
m840  site:arxiv.org photon added subtracted coherent superposition thermal state non Gaussian density operator "discrimination" optimal measurement
m841  site:arxiv.org "photon-added" "photon-subtracted" squeezed thermal modes conditional single photon Gaussian states multimode density matrix
m842  site:arxiv.org "photon addition" "photon subtraction" coherent superposition thermal state density matrix non-Gaussian quadratures
m843  site:arxiv.org "quantum illumination" Neyman Pearson thermal optimal detection single photon signal "false alarm" receiver limit
m844  site:arxiv.org quantum signal detection "thermal noise" optimal Neyman Pearson single photon Helstrom receiver number state false positive
m845  site:arxiv.org "Rindler" "discrimination" local mode one particle single photon mixed state density matrix detectors accelerated quantum channel vacuum non single mode
m846  site:arxiv.org Unruh beyond single mode approximation single particle reduced density matrix left right single frequency thermal vacuum superposition
m847  site:arxiv.org localized detector finite mode operators single photon field Unruh vacuum local access Gaussian measurement noise discrimination
m848  site:arxiv.org local modes mixedness ground state quantum field vacuum entanglement strict localization purity minimum energy optimal smearing function weak measurement
m849  site:arxiv.org causal detector finite modes photon counting localization vacuum single oscillator lower bound efficiency temporal shape
m850  site:arxiv.org Araki Woods thermal state quantum hypothesis testing polynomial excitation low probability tail vacuum "modular"
m851  site:arxiv.org rare event power curve quantum hypothesis testing fixed dimension infinite bosonic relative submajorization quantum likelihood Neyman Pearson test
m852  site:arxiv.org quantum relative Lorenz curves asymptotics asymmetric "single copy" alpha goes to zero quantum tests effects likelihood operator
m853  site:arxiv.org "quantum hypothesis testing" one shot "modular Hamiltonian" thermal state type I error single mode bosonic
m854  site:arxiv.org "photon" "Reeh-Schlieder" "local mode" localized impurity observer detector optimum smearing energy field activation
m855  site:arxiv.org local detector single photon thermal mode "Neyman-Pearson" state discrimination false alarm asymptotics polynomial excitation local measurement
m856  localized modes Reeh Schlieder detector purity cost harmonic oscillator vacuum quantum fields Gaussian mode detector profile
m857  optimal quantum hypothesis testing one photon thermal noise single shot Neyman Pearson photon addition false positive probability ROC tradeoff
m858  "photon-added thermal state" "discrimination" photon counting thermal input optimal test photon-subtracted quantum state
m859  "photon-subtracted thermal" "hypothesis testing" signal thermal background Neyman Pearson false alarm small error limit
m860  "quantum hypothesis testing" "photon-added" bosonic rare false alarm Neyman Pearson efficiency formulas thermal light Fock
m861  "thermal" "Neyman-Pearson" "single-photon" photon number threshold signal detection quantum optics ROC thermal background number states
m862  "thermal states" "quantum detection" displaced Fock state hypothesis testing photon counting Kennedy receiver minimum error Yuen Lax Helstrom
m863  "infinite dimensional" "relative Lorenz" operator tails one shot quantum hypothesis trade off functions max relative entropy hockey stick divergence von Neumann
m864  "quantum trade-off" tail "thermal" Neyman Pearson differential privacy hypothesis testing bosonic Gaussian states one-shot asymptotic small alpha
m865  "single-particle" "local modes" "Reeh-Schlieder" vacuum detector local algebra bounded region purity optimum purification bandwidth limits
m866  "modular Hamiltonian" "photon addition" quantum field localization finite bosonic modes distinguish vacuum asymptotic
m867  "postselection" modular cost quantum oscillator vacuum photon partner entanglement thermal Rindler tiny probability bound expectation energy
m868  "localization" "purity" modes vacuum quantum field finite sets canonical pairs energy localization sonner Joao Papageorgiou optimal local modes
m869  "Unruh" particle "smeared" mixedness lower bound Gaussian oscillator local detector vacuum response pure state cost
m870  "single-mode approximation" "quantum hypothesis testing" Rindler distinguish vacuum single particle local oscillator packet mode purity photon
m871  "asymmetric" "quantum illumination" Fock state single photon normalized ROC optimum false alarm probability number dark thermal background 2026
m872  "quantum hypothesis testing" "one-shot"  bosonic thermal state low probability tail fixed number photon addition singular relative entropy
m873  "thermal states" "local modes" small dark count detector limits for local quantum fields finite number of modes entanglement purity
m874  "quantum Neyman-Pearson" "photon counting" ROC optimum Fock thermal single target threshold asymptotic low false alarm probability
m875  "photon-added" "thermal" Uhlmann fidelity trace distance photon discrimination superposition photon added and subtracted state asymptotics
m876  site:arxiv.org optimal single mode quantum field impurity "energy" detector localized Gaussian states purity "local modes"
m877  site:arxiv.org "finite" "local modes" "measurement" detect vacuum entanglement local mode thermal spectrum Gaussian field extraction
m878  site:arxiv.org one particle excitation wave packet restricted "single-mode" localized observer Rindler positive negative frequency detector density operator
m879  site:arxiv.org "quantum hypothesis testing" "Fock" "thermal" false alarm exact optimal receiver single shot bosonic channel quantum illumination
m880  site:arxiv.org "mixedness" "local modes" entanglement harvesting smearing minimizer bounds energy Agullo Papageorgiou purity local field
m881  site:arxiv.org "local mode" purity finite energy mixedness Reeh-Schlieder detector 2108.02794 partner modes localization arbitrarily pure
m882  site:arxiv.org "purity" "localized modes" "Reeh" oscillator smearings optimally pure quantum field local limit energy
m883  site:arxiv.org "statistics of photon-subtracted" photon added states Barnett threshold thermal
m884  site:arxiv.org "Quantum Discrimination of Noisy Photon-Added Coherent States" noisy photon added thermal state probabilities
m885  site:arxiv.org "unruh" localized wavepacket discrimination single photon state "quantum channel" detector Alice Rob density field annihilation
m886  site:arxiv.org "Entangled wavepackets in the vacuum" local mode purity energy spatial window
m887  site:arxiv.org "one-shot detection limits" quantum illumination discrete signals density matrix tests measurement
m888  site:arxiv.org coherent states "quadratic" Hamiltonian bosonic anti-Wick symbol upper bound Berezin Lieb Husimi thermal tail
m889  site:arxiv.org "single photon" "arbitrary" excitation local Rindler modes density matrix localized non-Gaussian wave packet discrimination noise observer
m890  "optimal" receiver operating characteristic "photon-added" "thermal" state Neyman Pearson vacuum mixedness small false positives tail 2025
m891  "Localised projective measurement" Rindler single photon mode discriminating field detector wave packet unruh vacuum optimal projective measurement citations
m892  "thermal states" photon addition coherent superposition annihilation and creation thermal density matrix photon statistics P function analytical SPACS thesis 2025
m893  "hypothesis testing" "Lorenz curves" infinite dimensions Neyman Pearson quantum states bosonic likelihood trace of positive part relative spectrum
m894  site:arxiv.org "thermal states" small type I error "Neyman" quantum illumination threshold photon counting optimum 2026
m895  "localized modes" "Reeh-Schlieder" Gaussian quantum field theory maximal purity smearing one particle how to measure local vacuum entanglement
m896  one-mode density matrix Rindler observer local mixedness single excitation false positive photon addition subtraction optimal projective discrimination
m897  "Quantum discrimination of noisy photon-added coherent states" "thermal" threshold Neyman Pearson detection optimum receiver citations Laguerre recent
m898  site:arxiv.org "photon-added thermal states" "threshold" quantum detection thermal state discrimination noisy photons exact formula
m899  "optimum discrimination" "photon-added thermal states" coherent superposition thermal non-gaussian noisy thermal Guerinni threshold 2026
m900  site:arxiv.org "one-particle" "Unruh" "Fock" reduced density matrix one mode localized field oscillator state vacuum detector Rindler modal decomposition squeezing
m901  site:arxiv.org single photon multiboson Gaussian field single photon addition "reduced state" thermal entangled Gaussian excitation polynomial photon detection
m902  site:arxiv.org finite set modes Gaussian random field ground state single excitation trace distance quantum optics "reduced density matrix" non Gaussian local excitation Wigner
m903  site:arxiv.org "finite number of modes" "Reeh-Schlieder" Gaussian field measurement local oscillator cyclic impurity detector efficiency
m904  "Measurements in QFT" "arbitrarily pure" local modes energy field coupling cost purity 2025 Grimmer detector energy constraints
m905  "Measurement" "local modes" "arbitrarily pure" Reeh Schlieder cost localization wave packets energy bound
m906  site:arxiv.org "single photon" "relative Lorenz" quantum state discrimination quantum optics detection statistics thermal threshold Neyman Pearson false alarm
m907  site:arxiv.org "unbounded" quantum hypothesis likelihood ratio operator max relative entropy bosonic thermal state error exponent lower bound Fock state cutoff
m908  site:arxiv.org bosonic multimode superposition photon addition and subtraction statistics optimal non gaussian state trace distance thermal Gaussian boson
m909  site:arxiv.org "quantum field theory" "small" dark count measurement probabilities Reeh-Schlieder false alarm thermal detector optimal one photon oscillator 2026
m910  single shot testing bosonic Neyman Pearson one photon excitation finitely many modes thermal observations false alarm optimum photon subtraction
m911  bosonic thermal mixtures type II error quantum testing Lorenz curve one shot excited Rindler single mode local energy detector postselection
m912  "single-photon added and subtracted" "Neyman" discrimination thermal Gaussian states optimal detection multimode bosonic
m913  "one photon" relative likelihood detection multimode thermal via receiver operating characteristic "number states" coherent superposition squeezed photon-added weak signal
m914  site:arxiv.org "photon-added" "thermal state" optimal discrimination threshold number states noisy photon receivers direct counting Neyman Pearson minimum error
m915  site:arxiv.org optimal measurement for hypothesis testing photon added thermal state vs thermal state discrimination quantum reading threshold weak energy boson wave packets
m916  "homodyne" "photon-subtracted" "optimal discrimination" mixed squeezed thermal state signal discrimination single mode phase sensitive
m917  site:arxiv.org vacuum "mode" local energy minimization finite support smear polynomial detector field observables wavepacket purity uncertainty canonical pair
m918  site:arxiv.org "bosonic" "conditional energy" thermal state post-selection energy cost maximum average probability tail finite oscillator mode
m919  site:arxiv.org postselection energy probability tradeoff energy-constrained steering of two mode squeezed vacuum rare high energy state conditional remote preparation boltzmann
m920  site:arxiv.org energy probability local operations postselection entanglement extraction bosonic Reeh Schlieder thermal vacuum modular cost exact
m921  "postselection" "thermal" large deviations mean energy one shot oscillator rare conditioning energy bound postselected state bosonic two-mode squeezing
m922  "one-shot" maximization quadratic Hamiltonian bosonic thermal states energy ratio Neyman Pearson cost trade off quantum relative tail excess optimal
m923  local oscillator smearing field vacuum mixedness Grimmer purity compactly supported detector modes energy physically realizable pulse photon detection
~~~
