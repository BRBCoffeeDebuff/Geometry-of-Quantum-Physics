# 42S · Can independent Gaussian noise make paired readings physical?

29 December 2026 UTC · [Source 5e295c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5e295c0f2bd68b9dee96c18b33d38f033a7e89f5) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Add a centered independent Gaussian process of covariance $s A$ to the unit-covariance paired law of [42P](chords-proof.md), before interpreting any physical meter. Keep $2i\kappa\sigma$ as in [42R](pairweyl-proof.md). Compare three questions separately. Is the new law a quantum state on the abstract Weyl algebra? Does it look like an ordinary vacuum-representation state inside every bounded interval? What would be required in a finite apparatus?

* [Bastos, Dias and Prata, Theorem 2.8, Lemma 2.9](https://arxiv.org/pdf/0907.4438#page=7) recall the established addition rule for the Narcowich–Wigner spectrum of a convolution and the Gaussian criterion. [Holevo, pp. 4–5](https://arxiv.org/pdf/1111.3552#page=4) treats positivity and noise for bosonic linear channels. The product of a classical characteristic function with a valid quantum one gives a sufficient condition. This does not assert necessity.
* [Uncertainty relations for characteristic functions, Theorem 1, Eqs. (5)–(6)](https://arxiv.org/pdf/1505.04638#page=2) bounds the sum of two squared characteristic values. This is a further antecedent for the two-cosine test in [42R](pairweyl-protocol.md). For a sharper noise floor try a shift inequality from Cauchy–Schwarz with a real exponential weight on one observable. Check all exponential moments used. Do not assume a quantum jump generator exists simply because the classical process is infinitely divisible.
* [Buchholz and Verch, Lemma 4.1](https://arxiv.org/pdf/hep-th/9501063#page=21) establish small-region local indistinguishability of physical states in their scaling framework. Give the direct current argument for fixed shrinking tests. Check finite energy separately using the standard annihilation operator bound. [42M](reflection-proof.md) supplies the energy convention.
* Searched open papers and references on Weyl positivity, smoothing, quantum channels, scaling limits, Lévy statistics and translation uncertainty. Coverage is incomplete. The proposed synthesis is a bound for the specific paired exponent combining a long flat test and a logarithmic weight with a test of local normality.

## Frozen comparison

1. At commutator scale one, bracket $s$ with sufficient and necessary conditions. Scale the probes with jump amplitude. Try a test with one flat plateau with a transition of fixed width and an outer cutoff of width proportional to $R$. Compare against a logarithm on $1<|t|<R$. Determine the leading rate per $\log R$ in the exponents. Verify constants and give explicit finite inequalities when possible. Keep any unresolved gap.
2. Test the coefficient integrals independently by summation, analytic limits and deterministic quadrature. Compare $\log R=2,4,8,16,32,64$ with held-out 128 and 256. Target 2% agreement in the last leading log rates. Compare fixed dimensionless trial points $aF=2\pi$ and $\pi a\lambda=1,1.5,2$, and explore better rates separately. Include the case $s=1$, a vanishing commutator and the clean Gaussian control. State the consequence for an ordinary attenuation channel.
3. For a finite-energy check use a unit-height triangular gate at variable half-width $r$ with a fixed dimensionless cosine argument chosen to give vacuum expectation $e^{-1}$. Fix the jump size at one, $s=1$, $\kappa=1$. Compare the paired prediction with any state of energy at most $\hbar/(1000 r)$, score bias at most .005, directional error .01. Compare both to a classical signal added to a vacuum reading. Do not estimate a real exponential tail from unverified finite data.

## Queries

~~~text
1 site:arxiv.org quantum Bochner necessary gaussian part infinitely divisible characteristic functions canonical commutation relations levy noise Wigner distribution quantum probability
1 site:arxiv.org infinitely divisible states CCR algebras Poisson gaussian part factorization gaussian characteristic function convolution quantum harmonic analysis Levy
2 site:arxiv.org Wigner spectrum Gaussian convolution functions Narcowich Wigner quantum smoothing Planck constant convolution positivity dominated Fourier transform gaussian lower bound
2 site:arxiv.org Gaussian smoothing Wigner functions necessary positivity criterion mixed states Gaussian white noise trace class quantum admissibility Kastler Loupias
3 site:arxiv.org photon number distribution radial Wigner function Laguerre characteristic positive type boson non Gaussian infinitely divisible quantum state poisson noise thresholds attenuators half vacuum
3 site:arxiv.org radial Wigner function positivity Laguerre Bernstein function compound Poisson orthogonal mode symplectic Fourier trace class phase space state characterization
4 site:arxiv.org Weyl covariance quantum channel complete positivity linear bosons noise factor residual gaussian noise attenuator classical additive displacement random noise Weyl CCR construction
4 site:arxiv.org CCR states local normality thermal conformal invariance clustering covariance finite energy scaling limit Gaussian singular quasi-free states U(1) current coherent displacement smoothness
5 site:arxiv.org current algebra representations thermal KMS loop infinite temperature nonregular locally normal logarithmic divergence U(1) Weyl current Gaussian noise equilibrium state diffeomorphism invariant vacuum uniqueness
5 site:arxiv.org ultraviolet Wigner function singularities locally normal current algebra scale invariant thermal KMS state chiral current free constant occupation
6 quantum infinitely divisible states Weyl canonical commutation relations infinitely divisible Gaussian part positive definite characteristic function Klauder Streater Parthasarathy infinitely divisible non gaussian CCR probability
6 quantum characteristic functions Wigner functions convolution positivity classical Levy noise infinitely divisible quantum state bosons Gaussian necessary component theorem
7 site:arxiv.org Lévy white noise quantum fields current algebra positive Hilbert metric cumulants CCR Gaussian laws factorization Poisson vacuum quantum Lévy processes
7 site:arxiv.org Parthasarathy quantum infinitely divisible probability Bloch bosonic Gaussian channel noise CCR quasi-free semigroups conditionally positive processes
8 site:arxiv.org gaussian convolution quantum Bochner Schur product noise nonclassical depth quantum linear bosonic channels Holevo Werner positivity symplectic multiplier lemma
8 site:arxiv.org Gaussian attenuator channel action on characteristic functions quantum-limited loss positivity beam splitter Holevo
9 site:arxiv.org regularity of states Weyl translation dilations irreducible stress conformal net locally normal extension positive energy vacuum locally normal dilation-invariant state chiral QFT
9 site:arxiv.org dilation invariant locally normal vacuum short distance scaling limits conformal nets uniqueness scaling algebra Buchholz Verch chiral
10 site:arxiv.org localized difference vacuum energy bound Bose field localized wave packet number inequality annihilation form relative bound arbitrary states energy constraint Wightman Weyl operators smoothness free spectra dGamma
10 site:arxiv.org quantum energy inequalities localized states deviation vacuum modular energy distinguishability Bekenstein localized entropy energy coherent state chiral current
11 site:arxiv.org number operator bound smeared annihilation operator energy inequality boson massless free hamiltonian estimate norm a(f) Hf^1/2 pull-through formula Nelson models
11 site:arxiv.org effective wavepacket modes energy bound free field finite energy mode occupation frequency packet wavelet Plancherel
12 site:arxiv.org scaling limit independent state vacuum local normal states Buchholz Verch scaling limit algebra Lemma pointlike intersection vacuum algebra current dilation chiral
13 site:arxiv.org uncertainty relation characteristic function wave function overlap shifted momentum Bhattacharyya fidelity quantum translation Gaussian tails finite position distribution inequalities Weyl operators
13 site:arxiv.org covariant shift expectation overlap position probability Cauchy Schwartz displaced wave function momentum distribution fidelity pure state bounds coherence uncertainty Bhattacharyya
14 site:arxiv.org CCR Weyl Schwinger moment generating functions positive Wigner matrix finite transitions covariance complex argument kernels bound factorial growth quantum Bochner Cauchy Schwarz
14 site:arxiv.org quantum spectral positive type tempered probability entropic uncertainty characteristic functions kernel Wigner function Pound Prata Weyl chord overlap
15 site:arxiv.org large deviations log correlated Gaussian field thickness non Gaussian shot noise scale invariant intervals radial logarithmic annuli Poisson jumps increment Levy
15 site:arxiv.org Poisson Levy hyperbolic boundary logarithmic scale integrals GFF logarithmic process multiplicative chaos increments sphere average random ball model
~~~
