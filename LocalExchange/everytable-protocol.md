# 90J · Can one fixed counter rule reproduce every count table?

2 January 2027 UTC · [Source 1ff8874a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ff8874a3ba47b27b8298cd1c3744c67e4f12124) · [Plan](../RESEARCH_PLAN.md)

## Can a detector rule explain everything and predict nothing?

For a finite list of two-input optical transformations with distinct output row directions, try to reproduce **any** table of two binary outcomes, including misses, singles and doubles. Choose the source independently of the actual setting. Require the same positive-definite integrated two-path coherence matrix on every history. Try a single fixed response shared by both ports that requires every time bin to exceed one common power threshold. This is a mathematical test of identifiability. No claim is made that a particular counter uses that rule.

* [Septembre, Kleinmann and Plávala, September 2026 preprint, Eq. (19) and Fig. 4](https://arxiv.org/pdf/2609.37628#page=4) study coincidence as two energy threshold events in an operational treatment of classical and quantum interference. Our 90G bound includes integrated-energy thresholds. Here each port can resolve multiple windows within a gate. [90F](pulsearcs.md) makes one double-count inequality fail. The question is whether **every** table can be matched at one fixed response and fixed coherence.
* [Abramsky and Brandenburger, New J. Phys. 13, 113036 (2011), §3 and Theorem 8.1](https://arxiv.org/pdf/1102.0264#page=9) relate joint assignments to factorizable models. Taking a product over disjoint setting contexts is elementary prior work. A free assignment alone does not tell us whether actual waves and a single monotone power rule implement it. [Jenssen, Malekshahian and Park, introduction](https://arxiv.org/pdf/2411.03400#page=1) recall the classical antichain correspondence for monotone Boolean functions. We will try to avoid fitting an arbitrary Boolean function.
* [Fickus, Marks and Poteet, Definition 1 and Theorem 1](https://arxiv.org/pdf/1408.2882#page=3), [journal version](https://www.sciencedirect.com/science/article/pii/S1063520315000433), study frame completion with prescribed vector lengths and spectrum. Our elementary positive-matrix remainder has no prescribed lengths. The additional constraint is strictly positive energy at each of finitely many readouts in both completing windows. Searched earlier and later work under optical simulations, interference, monotone rules, context assignments and frame completion. Access limited to public texts and indexed summaries. No claim of novelty.

## Decide in advance

Use one possible cancellation bin per row direction and two bins to restore the integrated matrix. Check all 256 binary assignments at all eight rows of the [90G](threequiet.md) and [90I](silentgaps.md) nominal mixer, counting output rotations as equivalent for a power-only response. Try unit input energies and real coherence 0, 0.9 and 0.9999, and a held-out nonreal positive-definite matrix. Seek one common threshold over all assignments at each matrix, explicit error tolerance and cost near rank one. Keep the source distribution separate from the optical solver. Mix the assignments to reproduce the full matched photon table and a generic probability table. Compare with an independent linear feasibility check. Check integrated detection, a repeated row, exact rank one and a deliberately insufficient response sensitivity. Seed 90010, tolerance $10^{-9}$ for probabilities, direct complex propagation and relative margin checks for weak bins.

This is a proposed impossibility result about inferring a mechanism from counts. The comparison uses the exact four-outcome probabilities of [90G](threequiet-records.csv), including dark events and losses. No finite count threshold can identify the mechanism if these entire laws agree. State explicitly whether the result also covers time stamps, different source characterizations, independent preparations and remote choices. No data collection or extra significance allocation.

## Search log

~~~text
"monotone boolean" "antichain" extension any labeling middle layer shattering monotone classification positive margins VC dimension monotone functions posets finite set representation theorem
Sperner theorem VC dimension of monotone boolean functions antichain any dichotomy monotonicity shatter most concept classes minimum true vectors monotone DNF
order preserving extension monotone boolean functions antichain Boolean lattice every subset VC dimension poset partial order extension theorem indicator up-set
classical light threshold detectors simulate arbitrary quantum distributions time bins response detection loophole waves counterfeiting all quantum statistics hidden variable model finite measurement settings preassigned detection outcomes pulse shaping
classical wave fields faking arbitrary measurement results detector control optical pulse classical coincidence interference time bins counter response visibility no postselection trigger fields arbitrary outcomes fixed energy
site:arxiv.org classical wave model simulation quantum measurement arbitrary detector response all outcomes Hong Ou Mandel effect doubles threshold time coincidence post selection hidden variable deterministic simulation source encoded measurement settings
site:arxiv.org "classical" "Hong-Ou-Mandel" detector threshold model simulation click phase hidden classical model time tags bunching anticorrelation arbitrary settings post-selection 2026
"Hong-Ou-Mandel" classical light reproduce threshold coincidence classical wave model temporal detection detectors classical simulation quantum optics interference effect classical correlations without postselection threshold nonlinearity
optical detector temporal pulse shaping wave interference arbitrary probability outcome faked states coherent field local amplitude detector response classical optical test nonclassicality threshold detector hidden model
"monotone Boolean functions" "antichains" "minimal" theorem bijection antichains Lemma positive DNF all minimal positive sets arxiv
site:arxiv.org enumerating monotone Boolean functions minimal true antichain monotone representation definition Korshunov Dedekind monotone equivalence positive prime implicants
noncontextuality scenario disjoint measurement contexts always global section deterministic assignments disconnected empirical model Fine Abramsky Brandenburger acyclic theorem Vorobev independent product
site:arxiv.org "On Dedekind's problem" antichains equivalent boolean functions
site:arxiv.org "minimal true" "antichain" monotone Boolean functions equivalence DNF theorem monotone minimal true vectors
"Operational theory for photonic circuits" Septembre classical optics click threshold model linear circuits coincidence temporal response detector 2026 simulations time bins subsequent work
"classical" "Hong-Ou-Mandel" basis-independent phase measurement pulse reshaping time dependent coincidences input modes nonclassicality arbitrary threshold detection conditional singlet local model pulses linear optics
classical wave theory general measurements arbitrary probability outcomes lookup table maximal psi epistemic interferometer detector contextuality simulation ontological models prepare measure finite settings fixed wave optical response
frame completion prescribed frame operator tight frames add vectors positive semidefinite matrix remainder finite signal reconstruction completion spectrum prescribed norms Casazza Kutyniok Scirica add vectors Hermitian
classical polarization coherency matrix positive semidefinite factor Jones decomposition polarized fields time bins synthesizing unpolarized light deterministic signals many ensembles fixed coherency matrix rank one polarization Poincare sphere ensemble
site:arxiv.org pure state decomposition every ensemble HJW theorem arbitrary rank two coherence matrix unitary equivalence Hughston Jozsa Wootters unitary ensemble Theorem 2.6
site:arxiv.org deterministic classical polarization synthesizing coherency matrix multiple ensembles Jones vector coherency matrix same Stokes distinguishability temporal decomposition nonstationary temporal structure
site:arxiv.org "characterizing completions of finite frames" matrix frame operator frame spectrum Fickus Marks Poteet
site:arxiv.org prescribed frame operator finite frames completion frame eigenvalues positive semidefinite synthesis matrix frame operator
~~~
