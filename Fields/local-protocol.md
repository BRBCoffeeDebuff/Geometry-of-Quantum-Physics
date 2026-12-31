# 26E · Can a detector confined to a time window recognize one photon?

28 December 2026 UTC · Input [49c6318](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49c6318fb78b2a3ec67aadbf0462137a3ba398df) · [Previous experiment](photon.md).

The familiar projection onto an entire wave mode is silent in vacuum. What happens when the instrument has access to only a finite interval of a traveling wave? The exact zero case is settled. The narrower target here is the **best possible single-trial hit probability at a small positive vacuum false-alarm probability**, including its leading coefficient and a local measurement attaining it to leading order.

## Nearest work

* [Gulla and Skaar, 2026, §IV D and App. A](https://arxiv.org/pdf/2610.30473) ([journal record](https://doi.org/10.1103/wxqn-hj7x)) explain the vacuum and causality problem. The Reeh–Schlieder separating property rules out a nonzero positive local effect with zero vacuum expectation. [Ryen, Gulla and Skaar, Int. J. Theor. Phys., Eqs. 45, 52–54](https://arxiv.org/pdf/2109.07998) use an exterior field observable to constrain fidelity to localized states. This helped screen an initial idea of using one exterior quadrature. With imperfect overlap the untested component can still give a finite intercept, so that estimate alone cannot settle the rate as the false alarm probability vanishes.
* **Closest detector theorem.** [Falcone and Conti, PRD, preprint Eq. 8](https://arxiv.org/pdf/2509.11599) ([DOI](https://doi.org/10.1103/ydmg-5vjm)) give $p\le(\|\psi-A\Omega\|+\|A\|\sqrt d)^2$ for exterior approximants. Their [follow-up preprint, Eq. 1 and abstract](https://arxiv.org/pdf/2601.10354) specializes to coherent inputs and finite observation. Their earlier [PRA, Eqs. 10–12](https://arxiv.org/pdf/2205.03312) concerns an excess particle density in a Rindler wedge. [Blanco-Romero and Almenares Mendoza, preprint Eqs. 7–11](https://arxiv.org/pdf/2605.18640) study the success cost of preparing an approximation. The proposed comparison optimizes the detector itself at fixed false-alarm probability for one photon.
* **Closest state calculation.** [Lashkari, JHEP 2019, preprint Eqs. 101–102](https://arxiv.org/pdf/1810.09306) treats the same chiral current excitation using sandwiched Rényi divergences. The angular singularity of the replica formula at $n\theta=\pi$ suggests the power $1-\theta/\pi$ by binary data processing. Integer moments alone do not justify continuation, a sharp logarithmic correction or attainability. See also [Lashkari, PRL 2014, Eq. 3](https://arxiv.org/pdf/1404.3216), [Zhang, Ruggiero and Calabrese, JHEP 2019, §4.2.2](https://arxiv.org/pdf/1907.04332) on interval trace distances and [de Boer et al., SciPost Phys. Core, §§2.2 and 7.3](https://arxiv.org/pdf/2007.11711) on discrimination including many copies and primary excitations. Equal-prior distance and a large number of independent copies solve different optimizations.
* **Standard machinery.** [Su and Ralph, PRD 2016, Eqs. 6–8](https://arxiv.org/pdf/1507.00423) give thermal vacuum populations in diamond modes. [Garbarz and Palau, PRD 2023, Eqs. 34–37](https://arxiv.org/pdf/2209.00035) describe the change of coordinate for a chiral interval. [Dereziński, published lecture notes, Thm. 40](https://arxiv.org/pdf/math-ph/0511030) gives both commuting Araki–Woods representations. No new thermal effect or modular flow proposed here.

Searched by physical detector, limiting law, local approximation, constrained hypothesis testing, conformal moments, time restriction and thermal packet discrimination. Followed backward to the localization, modular and representation results and forward by title and topic to the later bounds, reviews and applications. Public indexes, available preprints and abstracts only. Citation coverage and recent versions are incomplete. The precise one-copy asymptotic below remains a candidate for comparison, with no claim of priority.

## Comparison fixed before computing

1. Ideal one-way massless current on a line in vacuum or in a single normalized photon with positive-frequency amplitude $2\tau\sqrt{\omega}\exp(-\tau\omega)$, pulse centered at zero. Take $\tau=1$ as unit, mean angular frequency one. Allow any effect of the current in $(-R,R)$, no exterior reference correlated with the input. Use the same binary readout on both states. Let $d$ be its maximum vacuum probability. A global mode counter permits $(d,p)=(0,1)$. A noiseless classical field with a deterministic nonzero local waveform permits perfect discrimination against zero. With calibrated quadrature noise use the ordinary homodyne distributions. Standard local quantum field theory supplies the whole model under test.
2. Set $\alpha=1-2\arctan(R)/\pi$. Try to bracket the optimum by an upper bound from commuting thermal modes and a lower bound from counting one shaped interior mode. Target a common equivalent $K d^\alpha\log(1/d)$ with $K=\sin(\pi\alpha)/[\pi\alpha^\alpha(1-\alpha)^{1-\alpha}]$. Require an all-effects proof and an admissible witness. Failure of either leaves only a bound. Seek failure at small and large windows, zero current noise, and by confusing a global positive-frequency mode with a local one. No uniform claim as $\alpha$ approaches either endpoint.
3. Primary case $R=1$, $d=10^{-4}$. Hold out $\alpha=1/4,3/4$. Span $10^{-2}$ through $10^{-60}$, with the extreme tail a mathematical check only. Check normalization, Fourier amplitudes against direct interval integration, the hit formula against finite oscillator sums, and quadrature against a second integration rule. Vary cutoffs and resolution separately. Require absolute errors below $10^{-8}$ on order-one identities, relative agreement within $10^{-7}$ for the positive tail integrals at the finest resolution. Reject any reversed bounds beyond rounding. No randomness, parameter fits or experimental trials in these tests.
4. For a future check use randomized independent vacuum and photon gates with all trials kept. Compare simultaneous one-sided bounds on hit and false-alarm probabilities with a **finite** envelope, allowing an independently certified additive probability error $10^{-5}$ per preparation. Design for 95% family coverage on the primary pair. Calculate how many vacuum gates are needed if zero click. Include preparation impurity, timing, bandwidth, access outside the window, gain, memory and loss in assessing feasibility. A violation challenges the specified state or accessibility assumptions. Neither the exact photon nor a physical counter follows from the earlier geometry.

## Search log

28 December 2026 UTC. Scholarly search m722–723, m751–752, m766–767, m773, m777, m783, m789, m810–811, m822–823, m836–837. Web otherwise.

~~~text
m714  site:arxiv.org Reeh Schlieder local detector false positives vacuum dark counts single photon probability upper bound localization detection efficiency 2026
m715  site:arxiv.org dark counts relativistic photodetection quantitative "Reeh-Schlieder" upper bound efficiency vacuum local click photon Skaar Gulla
m716  site:arxiv.org "dark counts" "local" photon detection efficiency unavoidable locality bounded detectors field observable probability Gulla
m717  site:arxiv.org causality imposes fundamental limits photodetector dark count vacuum efficiency local detector Reeh Schlieder quantitative probability bounds
m718  site:arxiv.org Skaar "local" "vacuum" photon distinguish exact single photon dark counts upper bounds detection probability close states localized
m719  site:arxiv.org relativistic quantum measurement local detection false positives single particles localization fidelity bounded click probability Alice vacuum Reeh-Schlieder dark counts
m720  site:arxiv.org local quantum field theory "dark counts" local measurement detectors vacuum relative entropy discriminating vacuum photon detection trade-off
m721  site:arxiv.org local detection single photon "vacuum" "Reeh" Sorkin impossible measurements quantitative lower tolerance POVM effect finite region
m722  "dark count" "Reeh-Schlieder theorem" photon detector lower bound noise vacuum click 2026 single photon probability
m723  "relative probability" localized field detector vacuum photon upper bound Cauchy Schwarz bounds dark counts 2026 relativistic dark clicks
m724  site:arxiv.org vacuum bounded region exterior observable approximation state one photon efficiency fidelity upper bound E-field wavefunction localization Gulla Skaar Licht
m725  site:arxiv.org localized particle detection vacuum quantum field "effect" distant detector theorem photons one photon response vacuum noise spatial resolution
m726  site:arxiv.org "photodetection" "Reeh-Schlieder" tradeoff efficiency false alarms quantitative single photon local state vacuum probability 2025 2026
m727  site:arxiv.org detecting particles quantum fields "vacuum" "theorem" strict locality detector finite time optimal discrimination vacuum single photon relativistic error detector mode
m728  site:arxiv.org no local operators annihilate vacuum photons Reeh quantified finite-energy analytic vectors POVM dark counts bounds superconducting detector
m729  site:arxiv.org Reeh-Schlieder quantitative restricted state distinguishability estimates local algebra generalized free field vacuum Gaussian field distribution number states
m730  site:arxiv.org Knight "localization" one-photon "upper bounds" causality fundamental limits finite photon state local measurement Hardy spectrum
m731  site:arxiv.org single photon detection quantum field local click rates "dark counts" weak measurement wave function microcausality detector efficiency locality photocounting
m732  site:arxiv.org universal limits quantum detector "dark counts" single photon detection efficiency response time trade-off locality detection Skaar 2026
m733  site:arxiv.org Gulla "vacuum" probability of a click outside wavepacket quantum optics strict localization measurement dark probabilities
m734  "An inequality for relativistic local quantum measurements" Falcone Conti single photon locality dark count citations follow up 2026
m735  "2509.11599" local detector probability single photon dark counts bound "quantum measurements" 2026
m736  "2601.10354" single particle optimal trade-off vacuum false positives photon quantum detectors Reeh 2026
m737  "relativistic local quantum measurements" "one-particle" dark counts Falcone bound optimal vacuum photons Fock
m738  site:arxiv.org Falcone Conti alternative bound detection frequency field vacuum local click optimal dark count efficiency single photon
m739  site:arxiv.org "Falcone" "local quantum measurement inequality" photon single particle local probability dark counts 2026 comments
m740  site:arxiv.org Skaar Gulla complementary region photon one photon localization overlap upper bound outside fidelity mode projective measurement photon quadrature
m741  site:arxiv.org "strictly localized" photon fidelity quadrature optimal operator Helstrom singles outside region measurement overlap Skaar photodetection
m742  site:arxiv.org "quantum Neyman-Pearson" symmetry restricted POVM classical quantum state conditional hypothesis testing Helstrom tradeoff fixed false positive commuting measurement signal coherent
m743  site:arxiv.org "vacuum" "single photon" homodyne discrimination threshold Neyman Pearson optimal detection general homodyne receiver discrimination Fock states zero one Gaussian measurement
m744  site:arxiv.org photon detection receiver operating characteristic single photon vacuum homodyne optimal threshold quadrature hypothesis test false positive probability loss
m745  site:arxiv.org one photon vacuum state discrimination homodyne Gaussian measurements optimal on-off threshold tails quadrature Fock 2026
m746  site:arxiv.org "vacuum" "single photon" discrimination quantum hypothesis testing under restricted measurements homodyne conditional photon projections receiver side information auxiliary mode
m747  site:arxiv.org "local detector" single photon detection false positives Reeh Schlieder "efficiency" Gaussian field commutant Neyman-Pearson
m748  site:arxiv.org relativistic local measurement inequality Reeh-Schlieder commutant discrimination upper bound norm POVM Neyman Pearson modular theory normal states
m749  site:arxiv.org "one particle" "relative entropy" vacuum restriction algebra photon wave packet localized state dark count von Neumann algebra detection
m750  site:arxiv.org "upper bounds" "Licht" single photon spacelike detector local probability maximal fidelity exterior field strength Skaar 2026
m751  vacuum false alarm one photon field spacelike commuting quadrature detector tradeoff optimal bound ROC probability number state
m752  one photon outside region same wave packet vacuum homodyne mode effect discrimination optimum conditional measurement quantum detection Neyman Pearson derivative Neyman Pearson
m753  site:arxiv.org optical single photon detection "false alarm" homodyne distinguish vacuum Fock ROC Neyman Pearson heralded photon 2026
m754  site:arxiv.org commutant vacuum discrimination one photon local detector "quantum Neyman-Pearson" hypothesis testing restricted observables local quantum field theory Poincare Reeh
m755  site:arxiv.org "POVM" "Falcone" single photon detector local bound one particle Fock vacuum upper bound efficiency dark counts probability real test functions 2026
m756  site:arxiv.org "Gaussian" Reeh-Schlieder approximation non Hermitian linear localized operators one particle energy vacuum norm detector error Fock statistics
m757  site:arxiv.org relative entropy hypothesis test on subalgebra yes no Neyman Pearson commutant localization quantum field dark photon measurement probability vacuum 2026
m758  site:arxiv.org quantum hypothesis testing von Neumann algebras positive part Helstrom test threshold effect commutative output states direct integral classical quantum Neyman Pearson lemma
m759  site:arxiv.org single photon signal hybrid homodyne projection sequential discrimination vacuum photon displaced mode homodyne auxiliary continuous feedback side information optimum classical quantum receiver
m760  site:arxiv.org local discrimination single photon quadrature measurement one mode homodyne conditional detection threshold receiver optimal vacuum Fock quantum hypothesis testing asymmetric error
m761  site:arxiv.org "single-photon" "vacuum" discrimination Gaussian measurements homodyne threshold measurement decision tails probability Fock classical receiver Neyman Pearson optimization
m762  site:arxiv.org "Licht" "photon" upper bound fidelity support homodyne trace distance complement region quadrature Skaar measurement postselection
m763  site:arxiv.org "relative entropy" "one particle" Fock state local vs vacuum dark count wedge Araki free Bose field discrimination single particle localized field state
m764  site:arxiv.org "detector" "one particle" localized measurement effect dark count hypothesis testing Reeh independent vacuum efficiency bound operator commutant 2026 Gulla
m765  site:arxiv.org "local" detection efficiency Reeh Schlieder localized particle vacuum number state commutant one photon exterior quadrature projection conditional POVM quantitative probability inequality
m766  "local measurement" "dark counts" "Reeh" upper bound probability detector response locality strictly localized photon "Falcone" vacuum follow-up comments approach
m767  "relativistic local measurement inequality" false positive single particle states optical homodyne commutation tradeoff quantum Neyman Pearson
m768  site:arxiv.org Klein Gordon local observable expectation value Gaussian one particle "Reeh" quantitative bound relative entropy for single particles unbounded creator operator norm wedge rare events
m769  site:arxiv.org "Reeh-Schlieder" "probability" density theorem free one-particle states explicit constructive functions smearing field operator finite norm approximation outside
m770  site:arxiv.org Helstrom test asymmetric conditional optimum "classical-quantum" tradeoff "positive part" Neyman Pearson qubit pure subnormalized states Bayesian hypothesis
m771  site:arxiv.org Gaussian probability normal field upper tail detection bound photon state local measurement Neyman Pearson energy threshold one-photon homodyne
m772  "homodyne" "Neyman-Pearson" single photon Fock number states vacuum acceptance efficiency receiver operating characteristic density likelihood ratio
m773  "two-mode" one photon vacuum measurement homodyne conditional projective coherent superposition states discrimination Helstrom sequential hybrid receiver probability optimal
m774  site:arxiv.org Reeh Schlieder approximation "one-particle" free field approximation localized vectors quantitative singular values complex linear combination local algebra energy bounds conditioning 2026
m775  site:arxiv.org "Reeh-Schlieder" approximation distant region remote state preparation one particle detector probability superoscillation bound energy analytic functions
m776  site:arxiv.org one particle local field subspace vacuum probability upper bound unbounded operator CCR square Gaussian click detection exterior mode dark counts local POVM Cauchy Schwarz
m777  site:arxiv.org quantitative Reeh Schlieder analytic continuation one particle approximate localized wave state commutant norm general inequality modular spectrum powers
m778  site:arxiv.org "relative entropy" "current" single particle state vacuum chiral boson interval conformal maps current mode entanglement discrimination Renyi trace distance
m779  site:arxiv.org "chiral" current state reduced density matrix trace distance vacuum first excited mode free massless boson CFT relative entropy interval U(1) derivative state single particle
m780  site:arxiv.org "subsystem trace distance" vacuum current state free bosonic CFT finite interval excited state distinguishability harmonic chain
m781  site:arxiv.org "Rényi" relative entropy vacuum "current" free boson excited states "interval" divergence modular Hamiltonian Rényi order primary max relative entropy bounds
m782  site:arxiv.org sandwiched Renyi relative entropy CFT primary states vacuum local operator wedge region maximal order divergence Lashkari modular frequency dark count
m783  site:arxiv.org exterior local quantum hypothesis testing modular spectrum vacuum and one particle state current conformal wedge power law photon detection inequality
m784  site:arxiv.org type III hypothesis testing "relative entropy" local measurement vacuum POVM detection dark counts operator norm one-particle states modular Hamiltonian Rényi
m785  site:arxiv.org vacuum modular theory "one particle" Reeh expectation "Cauchy" detector localized excitations CCR chiral current tail positive energy fields
m786  site:arxiv.org chiral current modular Hamiltonian single interval one particle map Cayley standard subspace derivative logarithm wave function modular flow relative entropy
m787  site:arxiv.org Reeh-Schlieder vacuum inequalities POVM dark count rate log locality field gaussian commutation zero false positive one-particle state coherent bound Falcone
m788  site:arxiv.org analyticity local QFT response bound energy measurement vacuum probability one particle field norms Paley Wiener time compact chiral wave excited detection finite sampling
m789  site:arxiv.org "Falcone" dark counts unified measurement inequality modular operators Reeh Schlieder local excitations quantum field response
m790  site:arxiv.org "Reeh-Schlieder" estimates exponent interpolation modular operator bounded functional vacuum norm scaling detection quantitative polar decomposition
m791  site:arxiv.org single particle photon exterior field "strictly localized" inequality one particle norm testing quantum likelihood effect projection vacuum time and frequency
m792  site:arxiv.org distinguishability reduced density excited state interval current oscillator free boson charged vertex critical spin chain vacuum state correlation matrices 2025 2026
m793  site:arxiv.org single-photon detection "local algebra" trade-off false positive commutant local quantum measurement power inequality vacuum excited modular operator modular flow araki
m794  site:arxiv.org "quantum hypothesis testing" "conformal field theory" single interval free boson relative entropy NP test excitation vacuum error exponent asymmetric hypothesis testing local measurements CFT
m795  site:arxiv.org "hypothesis testing" "modular Hamiltonian" one shot CFT quantum fields current vacuum discrimination relative entropy interval small type I error
m796  site:arxiv.org "hypothesis testing" "interval" free boson vacuum state descendants derivative current CFT error hypothesis testing one copy
m797  site:arxiv.org "sandwiched Renyi" CFT free boson current primary interval vacuum alpha bound geometric angle relative entropy replica derivative excited states
m798  site:arxiv.org "quantum Rényi" Lashkari primary free boson interval sandwiched relative entropy ratio vacuum one particle CFT power law measurement
m799  site:arxiv.org modular frequencies chiral U(1) current interval vacuum spectrum Bogoliubov Rindler modes thermofield double occupation number two point
m800  site:arxiv.org interval Rindler "single photon" Minkowski vacuum wave packet disturbance distinguishability particle local Rindler observers dark count exact click probability Unruh
m801  site:arxiv.org "Rindler" "detector" "false" signal quantum hypothesis testing Minkowski single particle vacuum photon Unruh thermal photon number measurement wave packet probability
m802  site:arxiv.org "Rindler" "distinguishability" "single particle" Minkowski wave packet relative entropy occupation information single photon observer excitation
m803  site:arxiv.org "Minkowski" one-particle wavepacket Rindler distribution thermal number particles single particle probability Falcone Conti
m804  site:arxiv.org finite lifetime detector diamond temperature light cone local mode diamond observer Unruh Davies vacuum particle detection energy wave packet localised Mellin modes Bogoliubov
m805  site:arxiv.org "diamond" modes entanglement causal diamonds vacuum scalar field conformal double cone thermal single photon information teleporation finite time
m806  site:arxiv.org "diamond modes" Rindler positive negative frequency coefficients massless scalar squeezer local interval detectors thermal
m807  site:arxiv.org "single-photon" "diamond modes" local photodetection vacuum discrimination frequency detection efficiency one particle wave packet dark count power law
m808  site:arxiv.org single-copy local distinguishability of vacuum single-particle Fock states bounded region time band tradeoff error modular frequency thermality Reeh Schlieder photon wavepacket vacuum
m809  site:arxiv.org "dark counts" detection efficiency Rindler observer detector mode frequency localized region upper bound entanglement discrimination 2026
m810  "hypothesis testing" "quantum field theory" single copy small error exponent modular energy small interval local measurement CFT free boson
m811  "optimal" "one-particle" Rindler particles Reeh Schlieder detector thermal dark counts detection efficiency Minkowski vacuum state wavepacket localized double cone measuring photon
m812  site:arxiv.org "Modular Lower Bounds" Reeh "Falcone" optimization detectors dark count response 2026 wedge modular Hamiltonian estimates
m813  site:arxiv.org "Reeh" "dark" quantum measurement inequality modular one-particle local operator vacuum correlations probability click bounds Falcone Skaar
m814  "hypothesis testing" "CFT" single shot vacuum local operator modular interval low type I error density
m815  "quantum field theory" "hypothesis testing" false positive one particle detection vacuum power law restricted wedge algebra
m816  "Reeh-Schlieder" "efficiency" local detector bounds "dark counts" Falcone Skaar citations
m817  "relative entropies" "current" sandwiched alpha divergence CFT single interval excitation divergence Lashkari analytic continuation
m818  "quantum Neyman Pearson" single photon thermal noise quantum illumination false alarms single copy vacuum
m819  quantum field local algebra vacuum ROC detection "one-particle" Rindler modular localization Reeh Schlieder quantitative bound
m820  "chiral" "modular" CFT vacuum primary field "Rényi divergence" interval maximum index
m821  "modular" vacuum detection local measurements error probability one photon spacetime diamond false clicks nonsignaling
m822  Reeh Schlieder local measurement vacuum hypothesis testing one particle quantum field theory dark count inequalities
m823  sandwiched Rényi divergence CFT local primary critical alpha subsystem one shot discrimination
m824  "Araki-Woods" thermofield quasifree bosonic representation von Neumann doubled field commutant theorem
m825  "local measurement" dark count probability photon detector bounds "Falcone" 2026 arxiv citing inequality
m826  "diamond" modes localized particle Rindler detection efficiency frequency entanglement finite lifetime Su Ralph single packet
m827  "distribution" "modular operator" chiral conformal field theory vacuum local excitations Fourier spectrum two point interval
m828  Toeplitz Hardy space time band concentration quantum optimal localization false positive rates positive frequency one photon Skaar
m829  relative modular operator Neyman Pearson bound ROC asymptotics small error type III von Neumann algebras tails quantum hypothesis testing
m830  "Constraining Quantum Fields using Modular Theory" "sandwiched" CFT chiral primary divergence hypothesis testing local operator interval close to critical
m831  "chiral primary" Lashkari "Rényi" divergence relative entropy one photon hypothesis testing 2026 local algebra
m832  "local quantum measurements" "Reeh-Schlieder" "dark" bounds tradeoff sharp asymptotics vacuum current CFT Falcone
m833  "Rindler" quantum Neyman-Pearson optimal receiver detect Unruh vacuum Minkowski single-particle signal packet spacetime diamond modes false alarms
m834  "Spacetime diamonds" "single" particle detection Unruh diamond modes wavepacket follow ups optimization fidelity quantum communications
m835  "vacuum" "Neyman-Pearson" free boson interval entanglement relative modular one-shot critical Rényi quantum likelihood ratio
m836  "Reeh-Schlieder" "trade-off" vacuum detection bound single photon quantitative vacuum local quantum field theory power law
m837  "Conformal field theory" error tradeoff type I II quantum hypothesis testing one copy sandwiched Renyi chiral primary
~~~
