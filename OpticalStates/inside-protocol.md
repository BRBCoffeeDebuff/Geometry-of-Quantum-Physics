# 42F · How much must stay within two windows?

29 December 2026 UTC · [Source a082422](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a0824225a51cfe18d7afc300c5ce0ff17292b6f4) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Fix bounded nonempty arrival and positive spectral intervals. On independently prepared copies measure the mean fraction per incident photon in each interval. With a normalized symmetric pair promised, does a lower bound on their **sum** guarantee a strictly positive uniform double-capture probability on a fixed finite rectangle of continuously varied chamber settings? Seek the exact threshold even for general mixed states. Separately, require a usable finite-trial rule where possible.

* [40P](pairtime-proof.md) used a concentration operator for delay and frequency share on fixed-total fibers. Here we work on the whole positive half-line, on the marginal of a symmetric pair. [Miyadera and Imai, Corollary 4](https://arxiv.org/pdf/0707.4450#page=6) bound the sum of probabilities of two effects by one plus the norm of the product of square roots. [Landau and Pollak, 1961](https://www.math.ucdavis.edu/~saito/data/ONR15/PSWF-II.pdf) is the classical projection antecedent. The scanned original was not searchable. Preserve the positive-frequency compression of the time effect.
* [Li and Poon, Theorem 2.1](https://cklixx.people.wm.edu/jwess.pdf#page=4) and the [journal version](https://www.impan.pl/shop/publication/transaction/download/product/89511#page=4) characterize the joint essential numerical range via sequences escaping finite-dimensional subspaces. [Lewin, Lemma 2.1 and Example 2.6](https://arxiv.org/pdf/1009.2836#page=16) study weak limits of particle sectors and escape. [Lewin et al., Theorem 2.1(ii)](https://arxiv.org/pdf/1211.2778#page=9) give an essential spectrum formula in a different Bogoliubov setting. The noninteracting two-body edge follows by elementary spectral calculus here. Treat the mechanisms as established mathematics.
* [42B](randtime-proof.md) proves injectivity of the pooled double effect, [42E](twopoles-proof.md) gives a finite-aperture estimate with rms promises. The remaining task is the application of the spectral edge to the optical observables, including equality, finite apertures and experimental uncertainty. Searched both web and indexed preprints, then checked open texts and related papers. No claim of priority or comprehensive citation coverage.

## Frozen checks

1. Use times $[-1,1]$, band $[9,11]$ and the positive frequency edge at zero for numerical sharpness checks. Compute upper and lower estimates for the edge. Do not treat a finite matrix as a continuum upper bound. Try to hide one photon while keeping the other highly concentrated. Compare product, symmetrized and mixed inputs. Seek a direct double-readout computation independent of spectral estimates. Test temporal shifts both within and beyond the observation interval. Check normalization and vary integration order separately from the escape parameter. Target $10^{-7}$ on refined probabilities. Include failure of artificially fixing a finite spectral dimension.
2. For a quantitative two-arm test keep the [42E](twopoles-check.md) primary apparatus and binary promise. Replace the two rms promises with a sum at least 1.80 for the wider windows $[-3,3]$ and $[6,14]$. Give an independent calibration rule and a conservative trial count accounting for calibration and testing. Use seed 4205 if sampling. Compare direct wide collection and the single-chamber existence result. Do not treat a strictly positive infimum as a feasible effect size without a bound. No distinction from ordinary optics is sought.

## Search limits

The web results include unrelated particle and signal models. Citation checks focused on the mathematical tools actually needed. No experimental record or subscription-only text was used.

## Queries

~~~text
1 time and frequency limiting spectral theorem sum of projections signals time band concentration Donoho Stark Pollak Slepian
1 sharp threshold uniform compactness wave packets energy concentration sum time frequency projections essential spectrum
2 sum projections time bandwidth operator Landau Pollak sum squared norm prolate eigenvalues theorem uncertainty
2 positive frequency two projection compressed time bandwidth generalized prolate half line essential spectrum
3 spectrum essential symmetric self-adjoint tensor sum two body Hamiltonian compact perturbations HVZ second quantization noninteracting bosonic essential values theorem
3 boson one particle reduced density escape compactness energy observable indefinite spectrum weak criterion
4 photon pair capture in finite time bandwidth filter efficiency lower bound marginal frequency time concentration coincidence unknown wavepackets entangled spectral tails
4 finite detector time band quantum optics two photon concentration uniform threshold missing mass detection
5 sharp uncertainty Landau Pollak projection sum eigenvalue 1+ norm PQ positive contractions two effects time band limiting uncertainty
5 two positive operator effects inequality Landau Pollak generalized Miyadera Imai arxiv
6 bosonic second quantization essential spectrum tensor sum theorem infinite dimensional two particle bounded self adjoint hamiltonian essential spectrum cluster ionization noninteracting
6 joint numerical range compact measurement constrained essential numerical range quantum states support bound measurement minimization
7 tightness of quantum states compactness criteria position momentum distributions Fourier compact strong topology density matrices Holevo Shirokov
7 Two photon time frequency marginals finite windows sum concentration bounds double detection no coincidence
8 "essential numerical range" "compact" simultaneous tuple joint convex set singular states Li Poon finite rank closure spectrum theorem
8 observable energy constrained minimal overlap compact positive injective state energy threshold essential spectrum weak compactness expectation
9 Landau Pollak extremal function time-band energy concentration projection largest eigenvalue angle inequality theorem positive frequencies Slepian sums
9 arxiv extension Landau Pollak sum norms of positive contractions Imai Miyadera projections
10 Landau Pollak theorem concentration sum 1+ prolate eigenvalue approximate time band limiting uncertainty second operator full proof positive Fourier domain
10 Hardy space compressed time frequency localization sum Toeplitz prolate Slepian singular values concentration analytic signals time interval
11 weighted support function essential joint numerical range tensor sum compact detector expectation bosonic weak convergence two particle escape bound
11 quantum many body weak limits mixed reduced density matrices geometric convergence loss of particles Lewin Theorem
12 geometric convergence many body quantum loss of particles weak trace class Lewin lemma lower sectors one particle density matrix arxiv
12 joint essential numerical range criterion Li Poon weakly null orthonormal tuple theorem 2.1 operator
13 prolate spheroidal concentration 1 + sqrt lambda time band limiting positive energy spectral edge uncertainty latest Landau Pollak inequality two positive operators saturation physics
13 finite time frequency gates concentration detection efficiency lower bound coincidence fiber photon pair finite marginal windows probability ratio uniform detection time frequency quantum
~~~
