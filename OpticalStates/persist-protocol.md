# 40K · A pulse that fades and a line that stays

29 December 2026 UTC · [Source 3481c35](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3481c35ecf261c8e3d304207231edb1e75d82129) · [Independent timing](wait.md)

## Question before calculation

With fixed channel and free generator, repeat the cycle using independent waits uniform on an interval of increasing length. Does a persistent signal force actual point levels? What is the largest finite contrast if the output is a freely translating pulse with a known bound on duration or spectral density? Seek a sharp power and leading constant. Test narrow bands, mixtures and finite observation. Compare the easily measurable timing of the basis inputs with an assertion about their unseen phase transfer.

## Closest results

* [Theorems 3.16 and 3.17 in these lecture notes](https://math.stanford.edu/~ryzhik/STANF272-12/lect-notes-12.pdf#page=108) state RAGE and Wiener's theorem. Time averages and compact probes already separate continuous and point components. [The Liouville spectrum paper](https://pure.qub.ac.uk/en/publications/the-spectrum-of-the-liouville-von-neumann-operator-in-the-hilbert/) was accessible at abstract level here. Use the standard Hilbert–Schmidt spectral representation of [40J](wait-protocol.md), treating the mean ergodic projection as prior work. The desired statistic tests a product of successive transfers.
* [Malabarba et al., Eq. (8) and following discussion](https://arxiv.org/pdf/1402.1093#page=3) bound the purity of a Lorentzian time-averaged state by maximal spectral concentration. [Kato smoothing Eq. (2.3) in this account](https://arxiv.org/pdf/1403.2537#page=3) is the relevant general time-integrated estimate. Here we can work directly with Parseval, a positive channel block and the trace norm.
* [Shchesnovich and Bezerra, Eqs. (11)–(12)](https://arxiv.org/pdf/2003.01273#page=4) express permutation visibility in terms of higher purities for independently jittered photons. This covers an important special case where timing is a product factor. The open comparison is an arbitrary cross term of a physical channel, without a common pulse shape. Standard block positivity and Schatten inequalities apply.
* [Karnik, Romberg and Davenport, p. 7](https://arxiv.org/pdf/2006.00427#page=7) discuss the Landau–Widom transition region for time and band limiting. The trace estimates used for wide rectangular bands are classical. Check if a family of disjoint bands can approach the optimum **under input orthogonality**.
* A strict time support for a single positive-frequency photon is problematic. Compare [the introduction on strictly localized pulses](https://arxiv.org/pdf/2110.01483#page=1) and [a later review, p. 2](https://arxiv.org/pdf/2610.30473#page=2). Distinguish a two-sided envelope model from a literal physical state. Seek a finite bound with leakage from a measured window.
* Public manuscripts, lecture notes and search results, no comprehensive citation index. Followed the return-probability results toward finite-time equilibration and the classical concentration results into later nonasymptotic estimates. No priority inference.

## Fixed comparison

Uniform delays on $[0,S]$, angular reference 1, target $t=0.5$ from 40I with exactly matched frequencies. Use the 40J tag readout. For a continuum test flat densities of width $2\pi/10$, a band much narrower than the observation resolution, and multiple bands with orthogonal inputs. Primary $S=100$ with independently bounded maximum spectral probability density $10/(2\pi)$ for each basis input, alternative effective envelope width 10. Hold out $S=75,150$ and nonmatching basis waveforms. Try to break any uniform rate with changing source and long tails. Estimate one primary cut with 600,000 independent blocks, 0.0005 absolute readout budget and 1% size. Compare a time-domain calculation with independent spectral quadrature and direct block propagation where feasible. Require $10^{-8}$ absolute agreement after refining both integrations. Test finite recurrence, unresolved features and phase drift. Charge time, calibration and repeated uses separately. Ordinary unitary quantum mechanics on the same inputs is the comparator.

## Additional screen for the leakage comparison

The [POVM Landau–Pollak extension, Theorems 1 and 2](https://arxiv.org/pdf/1406.3537#page=3) uses probability angles to express overlap uncertainty. Treat angle bounds and translation-covariant time observables as existing tools. Check the averaged overlap with an arbitrary output vector for a translating gate of width 10, without assuming a strictly supported positive-frequency photon. For a diagnostic alternative require both initial gates to miss at most 0.002 in probability, with separate basis launches. Include a simple gate-only control. Keep the density comparison as the primary numerical design.

## Queries

~~~text
1 site:arxiv.org point spectrum characterizing Hilbert Schmidt time averages unitary conjugation continuous group ergodic theorem pure point projection mean ergodic Liouvillian point spectrum continuous spectrum
1 site:arxiv.org point spectrum of Liouville operator Hilbert Schmidt eigenvalues differences zero eigenvectors continuous operators Césaro time averages trace class Wiener von Neumann
2 site:arxiv.org RAGE theorem confinement decay wavepacket finite time bounds autocorrelation quantum dynamics Hausdorff dimension return characteristic function Wiener compactness quantitative
2 site:arxiv.org continuous time quantum walks return probability pure point measure long time average RAGE theorem quantum ergodicity bounded energy survival
3 site:arxiv.org randomized time translation photon pulse wavepacket purity jitter HOM indistinguishability time interval overlap analytic bound coherence length finite duration compact temporal support Fredholm integral operator correlation
3 site:arxiv.org averaged time translated rank one operators convolution Schatten inequalities bounded support Wigner spectrogram purity random translations photons temporal spread
4 site:arxiv.org time averaging density operator effective dimension quantum equilibration bounds finite time average purity operator norm energy window maximum probability short Farrelly García Pintos
4 site:arxiv.org Schatten norm bound time averaged channel continuous spectrum energy window concentration maximum time energy purity Husimi time bandwidth uncertainty
5 "Liouvillian" "point spectrum" Hilbert Schmidt selfadjoint difference eigenvalues continuous noninteracting quantum system eigenvectors operators theorem
5 "Liouville" point spectrum kernel Hilbert Schmidt operators quantum statistical mechanics eigenvalue difference Liouville space spectral decomposition
6 Wiener von Neumann mean ergodic Hilbert Schmidt compact operator conjugation weak mixing rank one time average eigenvectors pure point RAGE theorem lecture notes continuous time
6 site:arxiv.org quantitative RAGE theorem time averaged compact operator continuous spectrum Strichartz local decay measure Hausdorff dimension Last autocorrelation
7 site:arxiv.org photon random emission time jitter overlap purity temporal mixed states photon distinguishability Gaussian single photon source temporal density matrix jitter time translation purity
7 site:arxiv.org positive energy time localized photon pulse compact temporal support impossibility localization photons strictly finite duration optical mode
8 site:arxiv.org time averaged density matrix entropy purity Toeplitz operator convolution coherent states Fourier transform random time shifts clock asymmetry discrimination time energy support compact width eigenvalue bound finite dimension Salecker Wigner
8 site:arxiv.org decoherence time translated pure state uniform random time finite interval operator norm Hilbert Schmidt trace purity autocorrelation distinguishability quantum clock geometry time frequency measurement
9 site:arxiv.org quantum time evolution effective dimension energy window concentration largest eigenvalue average density matrix bound operator norm time average state García Pintos Malabarba purity Lorentzian
9 site:arxiv.org operator norm time averaged state energy interval maximal probability time purity equilibration time distribution coarse energy uncertainty
10 site:arxiv.org prolate spheroidal trace powers sinc kernel Landau Pollak Widom trace eigenvalue plunge trace time bandwidth Shannon number theorem bounds nonasymptotic eigenvalues
10 site:arxiv.org trace of powers sine kernel asymptotic time band limiting Toeplitz Szego weighted sinc kernel trace eigenvalues
11 site:arxiv.org random time delay twirl single photon purity time frequency randomised emission times jitter inverse participation entropy maximum eigenvalue coherent fraction
11 site:arxiv.org quantum clock accuracy duration timing concentration energy spectral density norm maximum random time ensembles bound time eigenvalue average
12 site:arxiv.org temporal localization strict time bounded extent positive frequency single photons causality Bjerve Skaar wavepackets
12 site:arxiv.org point spectrum of Liouville operator selfadjoint difference point spectra Hilbert Schmidt Liouvillian rank one operator kernel RAGE quantum mechanics
13 site:arxiv.org quantum channel off diagonal block positive Cauchy Schwarz operator norm contraction factorization positive block Douglas Ando theorem norm inequalities
13 site:arxiv.org phase covariant quantum channel coherences bound matrix norm transition frequency density square root states degenerate singular values
14 site:arxiv.org largest eigenvalue time averaged quantum density state spectral concentration bound spectral measure operator norm finite infinite time energy density Kato smooth vector H smoothness
14 site:arxiv.org Kato smoothness spectral density square estimate uniform self adjoint projection operator time integrated bound 2pi theorem
15 site:arxiv.org time averaged Hamiltonian wave packet time delay density matrix entropy trace powers Szego energy density asymptotic von Neumann entropy quantum clock purity 2025
15 site:arxiv.org quantum time-averaged density matrix effective rank Tsallis entropy scaling time energy distribution Loschmidt time average state Rényi
16 site:arxiv.org time averaged quantum density operator off diagonal channel Renyi entropy Schatten positive block bounds coherence maximum higher order purity operator norm
16 site:arxiv.org Bhatia positive block matrices off diagonal Schatten Holder norm inequality contraction factorization theory operator inequalities
17 site:arxiv.org conditional expectation time averaged translated pulses time frequency concentration shift powers product projections time band limiting frequency bands comb Szego sharp asymptotic bound Schatten Norm
17 site:arxiv.org spectral lines comb time limited kernel compressed shift multiplication projection discontinuous symbols trace asymptotic time frequency Widom

18 site:arxiv.org quantum speed limit two projections Landau Pollak uncertainty generalized POVM concentration time localisation overlap fidelity measurement maximal probability Mixtures
18 site:arxiv.org covariant time observable clock translation invariant POVM time duration localization Landau Pollak bounds probability leakage window detection time energy joint uncertainty
19 site:arxiv.org time averaged states fidelity bound leakage local probability operator norm clock translation localization survival dwell time purity average state quantum speed limit measurement projection duration
19 site:arxiv.org time average state maximum eigenvalue fidelity clock precision concentration temporal POVM bound time energy distribution distinguishability effective dimension
20 site:arxiv.org generalized Landau Pollak uncertainty relation POVM fidelity angle Bosyk 2014
20 site:arxiv.org time translation covariant positive operator measure quantum time of occurrence arrival time observables Holevo
~~~
