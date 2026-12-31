# 25B · Can watching one wave diagnose a ladder?

28 December 2026 UTC · Starting point 57e7caa1593240a7a563738e101322b72f0a6acf · [Scale problem in Note 21](../TemporalPaths/action.md) · [Free motion](free.md)

**Claim to test.** One well resolved circular orbit of a minimum-uncertainty packet may determine the generator of *autonomous unitary* motion up to a scalar. Can imperfect data give a quantitative conclusion about energy intervals without assuming a polynomial generator or a hard mode cutoff? Distinguish phase-space rotation, a half quantum of energy, a transition and a detector count.

## Screen before extending the mathematics

* [Lin, Huang and Hsiung, preprint, Eqs. 50–51](https://arxiv.org/pdf/0809.4105) discuss the harmonic motion of nonspreading packets under a specified Schrödinger form. We ask a converse for arbitrary generators on the scalar line.
* [Janszky, Domokos and Adam, PRA 48, 2213 (1993), abstract](https://doi.org/10.1103/PhysRevA.48.2213). Backward and forward check via [López-Saldívar, Physica Scripta (2020), §5.2 Eqs. 19–20 and Ref. 23](https://arxiv.org/pdf/2004.02645). A coherent circle spans all number states. Exact completeness and finite angular superpositions are prior work.
* [Mayer and Knill, PRA 98 (2018), Theorems 1 and 2](https://arxiv.org/pdf/1805.04491). A spanning family with connected overlap graph identifies unitaries in finite dimension, with a general error analysis. The exact circle argument uses the same idea. [Zhu and Zhang, PRA 101 (2020), §IV, Prop. 3, Eq. 31](https://arxiv.org/pdf/1910.14032) use a spectral gap for balanced strategies. A single coherent circle has nonuniform Poisson weights in infinite dimension.
* [Pereira, Zhuang and Banchi, PRX Quantum 6 (2025), Lemma 1, Theorems 2–3, Cor. 3.1](https://arxiv.org/pdf/2502.04454). Closest generalization result located. Two arbitrary channels tested throughout a low-energy disk in trace distance, then extrapolation. Here the target is unitary, the device assumed unitary, and we ask about mean squared overlap at one radius, including a sharp constant and a single orbit.
* [Aolita et al., Nat. Commun. 6 (2015), Theorem 2](https://arxiv.org/pdf/1407.4817) and [Wu and Sanders, NJP (2019), Eqs. 26–28](https://arxiv.org/pdf/1904.10682). The bound by mean displaced occupation for a pure Gaussian target is established. Only the inequality is needed. Equality of the lower bound and the fidelity can occur also for a one-excitation error.
* [Yu, preprint, Eqs. 4–5](https://arxiv.org/pdf/1302.5311) uses the harmonic weighting of eigenvalues for the convex roof of variance. A fixed phase ensemble and a finite unitary comparison have different objectives.
* [Talkner, Lutz and Hänggi, PRE 75 (2007), Eq. 3](https://doi.org/10.1103/PhysRevE.75.050102) gives the work characteristic function from two energies. We use the sudden-change algebra with a diagonal Poisson state in place of initial thermal weights. [Kallenberg, Foundations of Modern Probability, 2nd ed., Ch. 4 Lemma 4.1, tail estimates](https://doi.org/10.1007/978-1-4757-4015-8) uses the integrated characteristic function and the sinc bound. These steps are prior.
* [Kirchmair et al., Nature 495 (2013), Eq. 1 and Figs. 2–3](https://arxiv.org/pdf/1211.2228) measured collapse and revival under Kerr evolution. [Pletyukhov, J. Math. Phys. (2004), discussion after Eq. 36](https://arxiv.org/pdf/cond-mat/0304114) discusses the oscillator half-step phase correction. No inference of absolute energy from rays.

These were web and scholarly-index searches, including backward sources and forward title and author searches. Some journal articles were available only as abstracts or preprints. No comprehensive citation export. Treat the remaining quantitative implications as candidate deductions with priority open.

## Frozen design

Work in angular time, $[Q,P]=i$, ordinary generator $N$ or $N+1/2$ in the Hermite basis. Start at the displaced vacuum with mean occupation $\lambda=2$ and real amplitude. A classical oscillator center follows the same circle. A classical Gaussian ensemble with the specified variance keeps its shape. The conventional coherent wave predicts unit return to the appropriate displaced mode at every time. These comparisons use the same calibrated length, momentum, orbit radius, frequency, phase origin and scalar unitary representation. No fitting from the tested trajectory.

1. Compare a uniform circle of input phases with the weighted trace fidelity. Seek the worst possible ratio of trace infidelity to mean probe infidelity. Check single-diagonal perturbations at angles 0.2, 0.02 and 0.002, an isolated high mode, diagonal Kerr evolution, and 24 Haar matrices per dimension 8, 16 and 32 (seed 250002). Compare direct angular integrations with a separate diagonal sum. Vary mode cutoff and angular resolution independently. Hold out Poisson means 0.5 and 8. For sharply truncated models use normalized truncated weights. Require agreement at the final resolutions to $10^{-9}$ in absolute infidelities and no bound violation beyond $10^{-9}$. Verify any claimed sharp ratio to relative $10^{-4}$ at the smallest angle or log failure. Apply pure loss as a deliberately invalid control.
2. Use the *same* initial wave at every shot. Independently randomize reference time on $[0,2\pi]$ and lag on $[0,8\pi]$. Observe one or the other endpoint, chosen by a fair coin. The primary observable is the unconditional probability of failure to recover the predicted mode, with a separate instrument error allowance. Seek a common offset for spectral weight in half-width $1/8$ of the frequency around each ideal integer. Compare the lag integral with the characteristic-function calculation. Test an offset $1/2$, a Kerr shift $0.002n(n-1)$, shift of level 12 by $1/2$, a mixing term $0.03(|1\rangle\langle 3|+\mathrm{h.c.})$, and a level-2 shift of 16 designed to evade 16 regular samples per turn. Keep sparse-grid aliasing.
3. Check a non-diagonal case by exponential propagation and eigendecomposition. For the fast case resolve integer periods analytically or refine the time grid until convergence. Keep overlap, moment and norm errors separate, absolute tolerance $10^{-9}$ on final probability comparisons. An unchanged path with arbitrary time-dependent dynamics on its orthogonal complement is a theoretical negative control.
4. Preselect 100,000 independent randomized endpoint trials, one one-sided 95% exact binomial upper limit with combined systematic allowance $10^{-5}$ on the failure probability. Ask which low modes could then have at least 95% weight in the proposed intervals if zero misses occurred. Use the same confidence event for all modes. No extra hypothesis tests on the simulated variants. State when unitarity, continuous time sampling, calibration or unobserved losses make that conclusion inapplicable.

## Exact searches

28 December 2026 UTC. Scholarly search for m67, m75, m88, m102 and m110. Web search otherwise. Empty and tangential results kept in the query list.

~~~text
m60  "coherent states" "circle" "complete" harmonic oscillator unitary evolution single coherent state determine Hamiltonian cyclic eigenvectors overcomplete orbit
m60  site:arxiv.org coherent states complete on circle accumulation point sets total coherent states harmonic oscillator circle eigenstate representation
m61  site:arxiv.org determine Hamiltonian from single state trajectory cyclic orbit quantum process tomography single coherent state oscillator unknown Hamiltonian reconstruction
m61  site:arxiv.org inverse problem Hamiltonian single initial state trajectory cyclic vector full rank quantum tomography continuous time
m62  site:arxiv.org temporal stability canonical coherent states characterize oscillator hamiltonian maps coherent states into coherent states unitary rotation theorem stable coherent packet
m62  Glauber coherent states remain coherent states only harmonic oscillator general Hamiltonian inverse temporal stability single trajectory
m63  site:arxiv.org harmonic oscillator equidistant spectrum derived from stable nonspreading coherent states trajectory wave packet converse Hamiltonian potential periodic
m63  "coherent state" "harmonic oscillator" Hamiltonian "preserves" non dispersive packets centroid Ehrenfest trajectory inverse theorem coherent
m64  site:arxiv.org coherent states operator tomography ring fixed radius reconstruction single radius Fock superpositions process error bounds completeness
m64  site:arxiv.org quantum process identification unitary gate fidelity nonorthogonal input probes robust error bound unitarity graph states
m65  site:arxiv.org coherent state characterization coherent states circle single radius quantum process tomography fidelity quantum channels energy constrained bounds error oscillator superpositions
m65  site:arxiv.org continuous variable process tomography coherent states trace distance bound channel coherent inputs nonclassical outputs recent bounds
m66  site:arxiv.org harmonic oscillator rotation zero point energy metaplectic phase geometric oscillator spectrum inhomogeneous symplectic group quantum origin half spinor experimental observations Maslov light
m66  site:arxiv.org harmonic oscillator rigid phase space rotation Wigner oscillator uniqueness metaplectic sign energy phase displacement ladder canonical commutation
m67  coherent state unitary Hamiltonian single orbit rigid rotation characterize generator coherent oscillator cyclic tomography quantum process complete circle overcomplete identical dynamics
m68  site:arxiv.org exact identification Hamiltonian time evolved orbit single state dynamics spectrum cyclic subspace phase ambiguity density matrix trajectory theorem
m68  site:arxiv.org learn Hamiltonian from quantum trajectory single initial state density operator time snapshots Krylov span identifiability relative phases
m69  site:arxiv.org quantum channel fidelity bounds graph connected overlaps non-orthogonal probes inputs optimized unitaries arbitrary dimension Mayer Knill Reich Goerz
m70  site:arxiv.org coherent state ring tomography number states finite superposition coherent states Riemann sum circle radius alias Poisson eigenstates Janszky Adam circle
m70  site:arxiv.org fixed radius coherent probes tomography process unitary process bounds gate certification coherent states on a circle channels fidelity average circle
m71  site:arxiv.org coherent state rotation one period quantum dynamics robust certification coherent probes energy constrained norm trace distance harmonic oscillator Fock states process characterization
m71  site:arxiv.org bosonic channel coherent states classical inputs general bound prediction nonclassical channel transformation spiral 2026
m72  "nonspreading" "harmonic" "wave packets" inverse problem moving Gaussian potential exact equation spreading wavepacket constant shape inverse Schrödinger moving Gaussian
m72  site:arxiv.org nonspreading wave packet Hamiltonian potential forms harmonic motion Lin time independent potentials packet potential determining
m73  site:arxiv.org "Hamiltonian" "coherent states" "stable" quantum oscillator Hamiltonians leave manifold invariant temporal stability eigenvalues lowering operators Klauder
m73  site:arxiv.org quantum Hamiltonians coherent states evolve into coherent states classification linear systems converse preserve coherence attenuator
m74  site:arxiv.org bosonic benchmark oscillator Hamiltonian certification using low order moments coherent input states self testing harmonic oscillator coherent evolution energy gap fidelity lower bound homodyne witness
m75  single coherent state circular orbit unitary evolution harmonic oscillator tomography bounds gate certification process trace distance Fock states coherent trajectory
m76  site:arxiv.org Fock basis representation harmonic oscillator coherent states continuous circle theorem frame completeness Janszky circular representation number states coherent
m77  site:arxiv.org learning quantum Hamiltonian from one state time evolution cyclicity generic initial condition identifiability arbitrary state trajectory robust uniqueness density operator mixed state time measurements
m78  "coherent states" "on a circle" completeness resolution identity Janszky Fock states Fourier circle quantum optics overcompleteness circle coherent states complete
m78  "coherent states" "any circle" complete overcomplete coherent states uniqueness entire functions Glauber phase circle
m79  "coherent states" "nonclassical" "generalisation" learn quantum process approximate closeness coherent probes arbitrarily out of distribution quantum processes Fock state bounds
m79  site:arxiv.org "coherent states" "generalization" tomography bosonic channels bound trace distance coherent state inputs prediction arbitrary states extrapolate
m80  site:arxiv.org worst case bound "coherent states" "process" average output fidelity entanglement fidelity benchmark quantum certification Gaussian channels average gate fidelity operator frame coherent states circle
m80  site:arxiv.org "process fidelity" "spectral gap" quantum gates verification general nonorthogonal probes pure states unitary channels
m81  site:arxiv.org "coherent states" "circle" benchmark classical fidelity phase covariant ensemble coherent states fixed amplitude quantum benchmark probabilistic phase measurement Poisson distributed
m82  site:arxiv.org quantum variance assisted Fisher information bound variance coherent states random pure ensemble quantum Fisher information convex roof purification decomposition generator harmonic mean p_i p_j
m82  site:arxiv.org quantum Fisher information variance lower bound phase random coherent states generator phase ensemble number ladder unitary variance Fisher symmetry group orbit
m83  site:arxiv.org unitary certification state design random diagonal phases circle group twirling phase states unitary fidelity bound state-dependent process fidelity average fidelity unitary relative spectrum gap
m84  site:arxiv.org quantum verifier approximate fidelity general channel operator average ensemble nonuniform target state entanglement fidelity lower bound maximum eigenvalue quantum benchmark Choi second singular value weighted input probes
m85  site:arxiv.org Hamiltonian learning one initial state dynamics Krylov inverse unique Hamiltonian cyclic orbit reconstruct single trajectory quantum system identification unitary channel single time trace identifiability
m86  site:arxiv.org finite superposition coherent states circle basis roots of unity approximate Fock state coherent states circle Fourier representation circle sampling initial preparation approximation error
m87  site:arxiv.org oscillator coherent states on a circle eigenstates angular momentum radial representation "circle" expansion Fock states constructive weighted superposition Janszky Schleich
m88  unitary verification random coherent states fixed radius energy constrained quantum gate fidelity entanglement fidelity harmonic mean bound spectral gap coherent states oscillator
m89  site:arxiv.org harmonic oscillator coherent states temporal evolution stable for arbitrary Hamiltonian Klauder Perelomov coherent ground state rigid rotation coherent states invariance Hamiltonian displacement Schrodinger basis
m90  site:arxiv.org classical verification quantum computation single mode bosonic testing non-Gaussian bosonic circuits analytic energy constrained norm coherent state tomography trace distance
m91  site:arxiv.org fidelity bound classical coherent state beamsplitter channels distance classical states coherent state learning out-of-distribution generalization quantum continuous variables 2025 2026
m92  site:arxiv.org coherent oscillator state evolution Kerr collapse periodic revivals experimental first quantum Kerr oscillator Kirchmair 2013
m92  site:arxiv.org symplectic harmonic oscillator 2pi metaplectic group sign Gouy phase half harmonic oscillator interferometer phase ambiguity vacuum half rotation
m93  site:arxiv.org first two moments fidelity witness certification Gaussian coherent states bound displacement photon number Aolita Gaussian verification bosonic certification oscillator
m94  "Out-of-distribution generalisation" coherent states Pereira Banchi 2026 bosonic bounds continuous variable channels 2026 new result phase gate states trace distance
m94  site:arxiv.org 2026 "low energy coherent states" Pereira learning channels generalization bounds unitary Gaussian
m95  "quantum gates" "spectral gap" "balanced strategies" nonuniform operator fidelity average ensemble verification entanglement process group orbit upper bound 2026
m95  site:arxiv.org quantum certification approximate process fidelity entanglement fidelity set input states tight unbalanced group covariant nonorthogonal Mayer Knill random phase ensemble
m96  "quantum Fisher" "harmonic mean" phase orbit ensemble variance average phase states phase matrix shift Poissonian distribution Fisher information fidelity phase reference
m96  site:arxiv.org quantum orbit phase states covariance maximum phase harmonic mean clock states fidelity shift time phase measurement p_n fidelity covariant harmonic mean
m97  site:arxiv.org quantum information asymmetry resource theory quantum clocks covariant shift phase reference transformations harmonic modes bounds Poisson distribution overlap adjacent coherence approximate unitary
m98  site:arxiv.org metaplectic harmonic oscillator rotation phase 2pi Fourier transform Lagrangian plane operator harmonic oscillator rotation sign Gouy phase
m98  site:arxiv.org harmonic oscillator coherent states phase rotation Hamiltonian normal ordering metaplectic energy shift zero point oscillator
m99  site:arxiv.org "coherent states on a circle and quantum interference" ring Janszky continuous coherent state decomposition orthogonal discrete phase circle series continuous superposition 2025 2026
m99  site:arxiv.org "Janszky" "coherent states on a circle" photon number states optical quantum 2016 beam splitter
m100  site:arxiv.org "Hamiltonian" "single trajectory" initial state cyclic vector quantum dynamics inverse time autonomous identifiability pure density matrix Krylov generic Hamiltonian 2026
m100  site:arxiv.org "learning" reconstruct unknown Hamiltonian state orbit Holevo single initial pure state time trace uniqueness Hamiltonian full measurements
m101  site:arxiv.org unitary verification minimal input states maximal eigenvalue process entanglement fidelity arbitrary unbalanced ensemble Schur weak tomography unitary channel certifying average state fidelity
m102  quantum gate characterization unbalanced ensemble quantum process fidelity nonuniform coherent probe phase states low energy circles oscillator process learning entanglement fidelity spectral gap weighted trace distance
m103  site:arxiv.org "Loschmidt echo" "work distribution" characteristic function quantum sudden quench interferometry two energy measurements finite time fidelity bound concentration intervals
m103  site:arxiv.org characteristic function quantum work distributions two time measurements finite window energy differences coherence concentrate bound quench survival probability
m104  site:arxiv.org characteristic function small ball inequality concentration probability tail integral 1-Re phi Feller Levy time bandwidth random waiting spectral gaps quantum certification
m104  Fourier probability inequality tail bound integral characteristic function one minus sinc inequality proof Feller smoothing lemma probability outside interval
m105  site:arxiv.org spectral concentration Hamiltonian certification variance time averaged survival probability bound quantum eigenstate verification concentration energy distribution characteristic function random time evolution phase estimation gap unknown
m106  site:arxiv.org certification of quantum Hamiltonians time domain quantum gate fidelity spectral concentration work distribution verification trace unitary weighted average fidelity bound scrambling spectral statistics randomized time distribution
m107  site:arxiv.org "work" "characteristic function" Talkner Lutz Hanggi Silva quenches measurement interferometric measurement energy changes work distribution Dorner Mazzola 2007
m108  site:arxiv.org probability tail bound characteristic function Levy "1 −" 1-sin integral probability distribution Fourier smoothing inequality probability complementary cdf
m109  site:arxiv.org "phase" "oscillator" Haar phase states average fidelity unitary sharp random probes variance off diagonal entanglement fidelity weighted Hilbert Schmidt Fisher information channel Hamiltonian verification work distribution bound
m110  site:arxiv.org verification Hamiltonian energy intervals random time evolution echo trace distance gap concentration spectral width work distribution Schrödinger learning arbitrary Hamiltonian diagonal states
~~~
