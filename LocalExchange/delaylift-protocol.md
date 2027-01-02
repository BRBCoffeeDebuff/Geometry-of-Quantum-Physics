# 89A · Can a delay and a frequency lift certify an empty channel without an energy gap?

2 January 2027 UTC · [Source 9ff9ff16](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9ff9ff16ab40ed76b6f4e0a47050e1e0cddcbbc8) · [Plan](../RESEARCH_PLAN.md)

## Claim to try to break

Start from [88Z](quietspace.md). Observe the real part of the controlled return amplitude averaged over positive delays. First test an unobserved static label and an occupied continuous spectrum arbitrarily close to zero. Next replace the energy-gap assumption by one optical intervention that fixes the vacuum and shifts every occupied wave upward in angular frequency by $\Omega>0$ per excitation. On each run compare **one** of the two operations against identity. Can the best mixture of delay times and lift tests guarantee a positive warning rate on every occupied state? Find the minimax value over all positive delay distributions, for unrestricted occupation and bandwidth if possible. Compare with a coherent comparison of the two orders. Work with a genuinely positive frequency axis, an isometry including the shifted output and a separate interferometric control. Review precision and control energy. No assumption that a click already measures a fixed action is justified by this test.

## Prior work

* [Logan, SIAM J. Math. Anal. II](https://doi.org/10.1137/0514023), as summarized with the explicit extremal kernel in [Gorbachev, Ivanov and Tikhonov, §1.1 Problem A](https://arxiv.org/pdf/1904.11328#page=1), [published](https://doi.org/10.1137/20M131566X), gives a positive half-sine time distribution whose cosine transform stays nonpositive above the cutoff and the sharp duration for **that sign condition**. Use it as established prior work. Do not transfer duration optimality to a weaker criterion.
* [Massar and Spindel, Theorem 1](https://arxiv.org/pdf/0710.0723#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.100.190401), bound simultaneous spreads for two phase-commuting unitaries. [Phase-like states, Eqs. (2.17)–(2.18)](https://arxiv.org/pdf/quant-ph/9504008#page=6), [published](https://doi.org/10.1088/1355-5111/7/5/004), already give geometric eigenvectors of a lowering shift. [Short and Farrelly, Theorem 1](https://arxiv.org/pdf/1110.5759#page=2), [NJP](https://doi.org/10.1088/1367-2630/14/1/013063), address finite-time equilibration under spectral assumptions. Here measure a signed average of delays and a separate upward isometry with no lower cutoff on the occupied wave.
* [Vutha et al., temporal displacements on pp. 5–6 and Fig. 2](https://arxiv.org/pdf/1702.01833#page=6), [Eur. J. Phys.](https://doi.org/10.1088/1361-6404/aa9ca5), already give the relative phase $\Omega T$ of the two orders and a classical experiment. [Time and frequency shift estimation by generalized HOM interference](https://doi.org/10.1103/PhysRevA.104.022208) provides a further comparison. Counting by Fourier averaging under a known number-dependent phase is standard. The distinct target is a guarantee when only one operation is compared with identity on each trial.
* Searched equilibration, gapless phase tests, sharp Fourier sign windows, number-phase uncertainty, ladder eigenstates, optical frequency translation and two order comparisons. Public texts and selected citation links only. No conclusion of priority.

## Checks

Require proof of the guarantee and an adversarial family against arbitrary menus before claiming minimax. Include mixtures and spectral multiplicities. Independently integrate the delay kernel, diagonalize finite ladders, check a sequence converging to any sharp bound, and compare independent path amplitudes for the order experiment. Require $10^{-9}$ agreement on fixed test points and report truncation separately. Retain a broken frequency conversion and a finite-grid resonance. Give failure conditions with calibrated errors. State whether the occupation hypothesis has reintroduced the quantum input we sought to explain.

## Search log

~~~text
site:arxiv.org characteristic function magnitude spectral autocorrelation purity orthogonality quantum time averaged survival probability degenerate eigenvalues inverse participation ratio
site:arxiv.org quantum equilibration effective dimension degenerate energies probability concentration inverse participation ratio finite time gap Reimann Short Farrelly
site:arxiv.org quantum estimation phase randomized delays survival probability no gap project ground eigenstate overlap gap filter finite duration sample
site:arxiv.org quantum time average survival probability distribution distinguishability lack spectral gap phase estimation purity hidden labels degeneracy
site:arxiv.org quantum phase estimation no spectral gap impossibility ground state projector time energy bound fundamental distinguishability eigenvalue resolution filter windows
site:arxiv.org purity lower bound coherence characteristic function time evolution overlap average inverse participation ratio 2026
site:arxiv.org finite duration discrete spectral measure characteristic function bounds probability atoms Esseen inequality sharp concentration Fourier transform time average
site:arxiv.org probability concentration characteristic functions sharp Esseen inequality positive definite band limited Fourier kernel lower bound interval atom concentration measure
site:arxiv.org return probability time average localized energy concentration inverse participation under degeneracies survival amplitude time average finite time Lorentzian
site:arxiv.org verification quantum state ground space random time evolution energy gap confidence filter projective measurement unknown Hamiltonian arbitrary coherent method
"time" "frequency" shift uncertainty relation time translations frequency displacement Weyl unitary operators Massar Spindel sharp anticommuting visibility half-line pulse
site:arxiv.org quantum optics "frequency shift" "time delay" commutator photon number frequency translation phase Weyl operators optical quantum time frequency displacement
site:arxiv.org time frequency "chronocyclic" phase space displacement operators commutator frequency modes photon number Fabre time delay positive frequencies
site:arxiv.org photon frequency translation linear optics positive-frequency single photon time frequency shift commutation relations many photons delay quantum pulse
site:arxiv.org Weyl pair unitary uncertainty principle translation and modulation Breitenberger time energy variance uncertainty Massar Spindel Harper operators
site:arxiv.org uncertainty relation unilateral shift positive energy vacuum nonunitary number phase complementarity adjacent coherence Cauchy Schwarz ground state population
site:arxiv.org covariant phase measurement maximal sharpness given vacuum probability geometric states phase eigenstates Susskind Glogower unilateral shift coherent
"vacuum probability" "Susskind" phase operator geometric phase state maximum adjacent coherence quantum optics Palph
site:arxiv.org uncertainty "phase" "geometric states" quantum optics canonical phase coherent states shift eigenstate maximum sharpness
site:arxiv.org photon detection nondestructive vacuum certification coherent control phase delay controlled shift Ramsey number parity energy gap phase kick
site:arxiv.org bandlimited "Logan" extremal problem positive definite function sign uncertainty sinc squared (1-x^2) double zeros optimal type
site:arxiv.org "Logan's problem" exponential type positive definite functions uncertainty sign change sinc Gorbachev Bessel cosine time compact support
site:arxiv.org "sinc" "Logan" "sign" extremal functions Fourier positive bandlimited rational 1-x^2 Selberg Delsarte
site:arxiv.org "1-x^2" "sinc" bandlimited minorant interval continuous interpolation Fourier transform positive definite nonpositive outside interval
site:arxiv.org Fourier minorant interval Poisson sinc squared 1/(1-x^2) sign uncertainty principle bandlimited functions extremizers
site:arxiv.org band-limited extremal functions minorant indicator rectangle Beurling Selberg support interval zeros Fourier interpolation half circle double zeros Logan
"sign uncertainty" sinc^2(x)/(1-x^2) Fourier nonnegative sphere packing 1 dimension Viazovska Cohn Elkies
site:arxiv.org optimal sphere packing one dimension auxiliary function sinc squared 1/(1 − x²) E8 1D Cohn Elkies function
site:arxiv.org Cohn Elkies linear programming bound sphere packing dimension one explicit function "sin" "x2" auxiliary function
site:arxiv.org phase estimation time evolution filter nonpositive Fourier window Hamiltonian minimum eigenvalue measurement arbitrary unknown ground low energy phase
"one dimension" "auxiliary function" "Cohn" "sinc" sphere packing x^2 1-x Cohn elkies dimension one sharp f(t)
site:arxiv.org sphere packing one dimension optimal functions "sin" Cohn Elkies sinc auxiliary d=1 linear programming bound proof dimension 1
site:arxiv.org "dimension 1" "sin(π" Cohn Elkies Delsarte linear programming one-dimensional auxiliary explicit interpolation
site:arxiv.org photon number quantum nondemolition "frequency translation" time delay commutator coherent control order induced phase vacuum optical photon shift Ramsey
site:arxiv.org commutation time frequency displacement interferometer phase delay optical quantum switch Weyl Heisenberg displacement geometric order photonic shifts
site:arxiv.org indefinite order optical quantum switch "displacements" geometric phase measurement commutator energy time-frequency
site:arxiv.org phase-sensitive measurements Susskind Glogower coherent phase states eigenstates annihilation exponential phase eigenstates geometric normalized visibility
site:arxiv.org optical quantum measurements project vacuum random phase shift parity controlled no photon vacuum detection random controlled phase Fock state
site:arxiv.org optical phase displacement photon counting vacuum photon number controlled phase shift project vacuum nondemolition filtering without photon loss vacuum projector
site:arxiv.org "time-frequency" "Weyl" "displacement" single photon phase group generator translation operators noncommuting frequency delay Fabre 2026
"Uncertainty principles for eventually constant sign bandlimited functions" DOI Gorbachev Logan
"Logan" "positive-definite" function bandlimited last sign change problem 1983 Bell System phase minimization doi cos
site:arxiv.org "phase states" "geometric" Susskind Glogower normalizable eigenstates canonical phase exponential probability
site:arxiv.org SU(1,1) phase states Susskind-Glogower eigenvectors geometric series photon number states Phil Gilmore canonical
site:arxiv.org quantum optics geometric states "Susskind-Glogower" phase states eigenstates lowering shifts probabilities
"Massar" "Spindel" uncertainty pair unitary operators sharp Harper commutation Weyl 2025 2026
site:arxiv.org quantum optics measuring photon vacuum probability by controlled phase random Fourier delay average vacuum overlap interferometric
site:arxiv.org quantum optics witness vacuum occupation time delay frequency translation uncertainty bound minimax frequency shift measurement
~~~
