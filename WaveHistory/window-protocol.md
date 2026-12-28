# 27V · Can a bound on boundary information determine an action payment?

28 December 2026 UTC · [Starting revision 60c2728](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/60c2728886b66589a6ee041aae4df7d8e73c4f08) · [Holography plan](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) · [Earlier light-ray conventions](../Fields/local-proof.md)

## Small claim and nearest prior results

Test the inference from a light-sheet or communication bound to one amount of action per retained bit. Use an exactly specified comparison on a chiral light ray. Can reparametrizing the same observation interval preserve the available information yet change ordinary energy times the duration? Is the ordinary energy minimized by a particular placement on that orbit? Compare with the mean number and with a fixed receiver.

* [Bousso et al., PRD (2014), Eqs. (1.1)–(1.2)](https://arxiv.org/pdf/1404.5635#page=2) prove a vacuum-subtracted light-sheet bound under free-field, weak-gravity hypotheses. [Bousso, PRL (2017), Eqs. (17)–(20)](https://arxiv.org/pdf/1611.05821#page=4) bounds accessible information. Eq. (17) is an order estimate for a thin shell. Eq. (19) retains an individual signal entropy correction, dropped in (20) under additional conditions. [Hayden and Wang, Quantum (2025), Eqs. (2.3)–(2.4) and footnote 5](https://arxiv.org/pdf/2309.07436#page=6) give the precise general Holevo comparison using average relative entropy. Their Unruh channel and distinction between tasks matter. The result below uses a finite classical alphabet and ordinary classical decoding.
* **Closest exact theorem.** [Garbarz and Palau, PRD (2023), Eqs. (3), (5), (27)–(31), (41)–(44)](https://arxiv.org/pdf/2209.00035#page=9), [DOI](https://doi.org/10.1103/PhysRevD.107.125016), give the symplectic form, vacuum, interval transformation, coherent relative entropy and the $\pi L/2$ energy bound used here. [Bostelmann, Cadamuro and Del Vecchio, CMP (2022)](https://doi.org/10.1007/s00220-021-04249-x) treat general CCR algebras. Compare [Longo (2019)](https://doi.org/10.1007/s00220-019-03332-8) on localized states, [Hollands (2020)](https://doi.org/10.1007/s11005-020-01296-8) on chiral transformations and [Braunstein and Wang (2026), preprint, abstract](https://arxiv.org/abs/2609.27830) on optimizing **modular** energy over a wider family. Do not generalize a pointwise-positive energy-density estimate to arbitrary quantum states.
* [Jaekel and Reynaud, PRL (1996), Eqs. (4)–(9)](https://arxiv.org/pdf/quant-ph/9602004#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.76.2407), explicitly preserve particle number while the conformal generators redistribute frequencies. Compare their [1995 account](https://arxiv.org/abs/quant-ph/9510030) and [localization follow-up](https://doi.org/10.1016/0375-9601(96)00496-3). [Jonsson (2016)](https://doi.org/10.1088/1751-8113/49/44/445402) studies another information and energy separation, with timelike signalling in a massless scalar model. The present signal and receiver use the same interval of a right-moving current.
* The geometric orbit, invariance under transport, relative entropy bound, Gaussian readout and Holevo inequality are prior. The specific minimum over the interval-preserving orbit and held-fixed response are calculations with those inputs. Search included earlier and later papers on entropy bounds, modular flow, pulse energy, quantum communication and number invariance. Some material was available only as preprints or abstracts. No priority claim. The optical screen and broader holography references are in [27U](hologram-protocol.md).

## Frozen comparisons

1. Use $x\in(-1,1)$ in a window of physical duration $L$. The map $y=(x+\tanh r)/(1+x\tanh r)$ moves both sender and receiver profiles by composition with its inverse. Check fixed endpoints, derivatives, units, relative entropy, occupation and energy on the orbit. Find a minimum using the first three moments of the energy distribution. Remove receiver transport and check measurable failure. Separate bounds on means from per-launch claims. Test any inference of a quantum scale against the normalization used to define the theory.
2. Use a smooth bump $w(x)=\exp[-4x^2/(1-4x^2)]$ inside $|x|<1/2$ and zero elsewhere. Send equally likely displacements $\pm a w$ and use an ideal sign reading of the smeared current with profile $xw$. Fix the amplitude once by requiring a 10% ideal error at $r=0$. For $r=0,0.25,0.5,0.75,1,1.25,1.5$ and reflected shifts check fixed and transported readings. Test a pulse shifted initially by $-0.5$ to challenge the presumption of zero optimal shift. Compare a lower and an upper amplitude and a blocked control.
3. Check direct integrals against predicted energies, a separate real-space computation of the vacuum variance against Fourier computation, and the stationary point against numerical minimization. Refine real mesh and Fourier resolution separately. Target $10^{-7}$ relative accuracy for energies, $10^{-5}$ for nonzero variances and absolute $10^{-6}$ for error probabilities. Record inadequate resolutions.
4. Simulate a Gaussian readout with two waveforms at $r=1.25$ primary and $0,0.5,1$ checks. Use 40,000 independent launches per case, seed 272200, plus a nested half-sample and 2% flagged independent erasure scored as an independent fair guess. Before analysis designate the primary comparison as the difference of all-launch error probabilities between fixed and transported receivers at $1.25$ with erasure. Compute a one-sided 1% threshold and 95% power for 0.01 adverse bias per receiver under either hypothesis. This is a test of temporal mode matching. State which inferences need actual gravitational physics.

## Query record

~~~text
m3486  "Universal Limit on Communication" Bousso critique energy duration vacuum subtracted entropy Holevo 2026 rigorous coherent states energy information transmission bounds time
m3487  "Universal Limit on Communication" Bousso subsequent bound quantum channel energy duration Holevo counterexamples negative entropy pulse interval
m3488  "Universal limit on communication" coherent pulses relative entropy chiral fields energy time bound information null intervals quantum scalar current
m3489  Bousso light-sheet communication bound capacity finite time relative entropy right moving chiral CFT coherent states modular flow energy signal Holevo squeezed vacuum
m3490  conformal chiral current coherent state relative entropy interval vacuum energy exact integral Longo Hollands Casini modular operator chiral free boson
m3491  "relative entropy" "coherent states" chiral U(1) current conformal field theory bounded intervals modular Hamiltonian explicit formula energy half line conformal net derivative 2026
m3492  Bekenstein bound signal communication coherent state CFT modular Hamiltonian interval massless chiral U(1) current Araki information Holevo relative entropy ensemble
m3493  "communication" "modular Hamiltonian" optimal signals energy cost finite-time bound Bousso modular flow communication time signaling detection pulse interval symmetry
m3494  "modular flow" "Bekenstein bound" energy minimization wavepacket conformal orbit fixed relative entropy interval conformal transformation chiral current energy generator
m3495  "modular flow" "Holevo" information energy optimization relative entropy energy cost modular Hamiltonian interval encoding holography unitary symmetry bound
m3496  "communication" "quantum field theory" Holevo bound localized transmission energy-time detector conformal field theory bounds energy signaling null 2026
m3497  Bousso "Universal limit on communication" finite light sheets Holevo local energy Bekenstein bound modular energy distinguishability quantum channel capacity 2017 followup 2026 PRL
m3498  conformal transformation Möbius coherent light pulse energy changes photon number conformal invariance single photon chiral current vacuum preserving spectral shifts interval dispersion
m3499  Möbius "relative entropy" chiral U(1) current displacement coherent state modular automorphism bounded interval information asymptotics energy signal duration symplectic CFT
m3500  "relativistic communication" energy cost conformal symmetry exact receiver observer uncertainty energy local operations free chiral Gaussian signal amplitude coherent state
m3501  "information" "Bekenstein" chiral CFT binary coherent messages spacetime ball quantum channel Holevo entropy energy capacity localized bounded region
m3502  "coherent states" "relative entropy" quantum Bousso bound averaged null energy conformal ball entropy of coherent states Casini Testé Torroba free current 2026
m3503  Bousso Flanagan Marolf Wald relative entropy conformal field theory entropy bounds action quantization Planck constant information one bit photon duration detection geometry
m3504  "Universal Limit on Communication" 2017 PRL followup loophole source error modular hamiltonian "Bousso" Holevo entropy soft photons signals quantum relativistic communication
m3505  "energy" "modular flow" conformal transformations mean energy of states chiral current minimizing conformal boost orbit entropy bound wave packet Bekenstein relative entropy
m3506  "information" conformal transformations vacuum modular flow chiral current interval measurement signal detection energy number capacity modular operator coherent pulses
m3507  "Holevo" "modular energy" Bousso communciation relative entropy convexity Donald identity classical information infinity null planes free field radiation
m3508  "Universal Limit on Communication" "Holevo" modular energy Bousso criticisms limits entropy bound finite signals E delta t channel capacity vacuum relative entropy follow-up 2026 entropy localization
m3509  "modular energy" "communication" asymptotically flat future null infinity null surface Casini free field velocities energy average entropy channel Bousso information
m3510  "Donald identity" von Neumann algebra ensembles Araki relative entropy Holevo bound normal states infinite dimensional quantum field theory
m3511  Holevo quantity local algebras relative entropy accessible information conditional expectation finite ensemble Uhlmann Donald identity Petz operator algebras signal communication bound
m3512  "coherent states" "modular flow" relative entropy interval chiral U(1) current Longo Morinelli explicit energy dilation formula half line boson interval finite temperature Garbarz
m3513  Bekenstein bound "coherent" chiral scalar wavepacket relative entropy massless energy localized interval area modular free CFT bound sharpness rotated interval
m3514  coherent states right-moving massless chiral current symplectic form boost Möbius conformal interval unitary modular flow transformations field covariance thermal time
m3515  "modular flow" invariance relative entropy unitary transformation stress tensor average energy under modular flow interval CFT boost PSL conserved energy variance
m3516  "modular flow" "energy" conformal symmetry entropy modular time conserved energy boosted states minimization product conformal transformations stress tensor vacuum intervals geometry
m3517  "modular flow" modular theory relative entropy coherent light packet observer signal distinguishability information conservation translation chiral algebra
m3518  "area" "action quantization" Bekenstein holographic principle one bit information Planck constant minimum action quantum postulate reduced action emergent quantum gravity energy time 2026
m3519  "bound" "quantum of action" "information" Bekenstein Bremermann energy time holographic principle Planck action per bit time measurement
m3520  light sheet information bound minimum energy to transmit a bit one photon Holevo Casini entropy bound finite time communication Bekenstein channel capacity vacuum entropy finite pulses 2025 2026
m3521  "modular" "Unruh" wavepacket information-energy transport massless scalar interval light-ray chiral energy coherent states distortions 2026
m3522  "relative entropy" "Holevo information" QFT local algebras conformal field theories finite ensemble communication channels Donald's identity entropy inequalities energy
m3523  "relativistic quantum communication" "capacity" "Bousso" Landauer principle Yamaguchi Unruh DeWitt field channels speed distance time energy 2026
m3524  "Möbius" chiral conformal quantum optics finite interval pulse "energy" invariance number photons generator moment special conformal Jaekel Reynaud
m3525  "Time-frequency transfer" quantum fields "energy" conformal generator photon number accelerating light pulse "invariant" Jaekel Reynaud 1996
m3526  "light pulses" "conformal" "photon number" conformal acceleration energy distribution time dispersion invariants massless wavepacket quantum optics
m3527  "conformal transformations" time energy generator light pulse massless field Casimir energy mean time frequency distribution invariance number photons Möbius
m3528  "energy" "relative entropy" conformal transformation fixed interval modular flow variation expectation energy cosh generator chiral boson signal discrimination Holevo equivalent
m3529  "relative entropy" "modular flow" "chiral" information preserved coherent states chiral net mean physical energy optimal minimum along modular orbit CFT communication bound
m3530  "modular Hamiltonian" "coherent states" "Bekenstein bound" chiral interval 2026 Garbarz Palau Longo optimization displacement capacity pulse energy
m3531  "Chiral" "Garbarz" "Palau" interval vacuum relative entropy formula Bostelmann Cadamuro Del Vecchio followup 2025 2026 minimum energy
m3532  "CFT" modular conjugation shift states energy exponential growth boost universal time energy inequalities coherent signals conformal generator chiral E+K cost relative entropy
m3533  "quantum communication" coherent states binary error Helstrom homodyne BPSK weak pulse minimum photons information energy bound overlap receiver equal priors photon number
m3534  "modular energy range" Braunstein Wang chiral conformal field interval sharp bounded energy preprint 2026 follow-up communication bound
m3535  "information" "energy" massless field a pulse localized Dirichlet smear Gaussian receiver conformal transformations Möbius receiver energy amplitude detection coherent matched temporal observation
m3536  minimum action per bit information transfer photon detection uncertainty time energy communicated bits mean photon number multiple rates bound Bekenstein quantum coherence lower bound
m3537  "conformal" finite bandwidth universal limit communication capacity Holevo bound 2026 Bousso Hayden Wang photons pulse duration time energy Bekenstein hypothesis
~~~
