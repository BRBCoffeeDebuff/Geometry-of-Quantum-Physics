# 62J · What energy spectrum is left after the source has emptied?

31 December 2026 UTC · [Source 3d76a228](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3d76a2280bc5f55d51bc200d98b513523708d07d) · [Plan](../RESEARCH_PLAN.md)

## Question and nearest prior work

For one pure preparation, static self-adjoint evolution and the [62F compression](spectrum.md), assume the return probability goes to zero at long times. Does the outgoing **total** energy law approach the full initial spectral measure? Can a narrowing interval, even one moving in energy, retain finite mass? What finite comparison would use actual observations instead of the asymptotic assumption? Seek a bound using the return amplitude at a lag and source probabilities in a later time interval. Separate the total from a local meter and distinguish pointwise escape from vanishing time averages.

* **The main limiting idea is prior.** [Giacosa, PRA 88 (2013), Eq. 13 and next paragraph](https://arxiv.org/pdf/1305.4467#page=3), [DOI](https://doi.org/10.1103/PhysRevA.88.052131), explicitly identifies the asymptotic emitted spectrum with the initial spectral density and discusses the extension beyond exponential decay. Its reference 28 is [Berman and Ford, PRA 82 (2010)](https://doi.org/10.1103/PhysRevA.82.023818), abstract checked. The [Friedrichs–Lee spectral treatment, §4.2](https://arxiv.org/pdf/1910.05957#page=17) uses cyclic subspaces. We will give a short proof requiring no density and no assumed rate of decay. Infinite-variance exponential idealizations do not satisfy the finite-coupling hypothesis.
* [Lampart and Lewin, opening formulation of RAGE](https://arxiv.org/pdf/1503.00496#page=1) and [40K](../OpticalStates/persist-protocol.md) cover vanishing time-averaged compact tests. [62I](trapped.md) covers point masses. Standard Fourier continuity, propagation by Duhamel, weak stability on a cyclic subspace, uniform convergence of distribution functions at continuous limits and compact approximation are used as prior. The remaining useful comparisons concern finite data, moving intervals and identifiable local records. The literature check was selective, with some full texts inaccessible. No priority claim.

## Fixed design

With $K=\hbar=1$ use the half-line of 62F at $t=20$ and lag $u=2$. Compare an energy-dependent reference phase on the receiver with the return amplitude at the lag. Count all missing receiver outcomes as zero in the joint complex average. Compare with a single common outgoing energy, which gives modulus equal to the total departure. Include a resonant pair at the instant of complete transfer, random dense systems, and the effect of reading a local coordinate instead of the whole spectral energy. Refine the continuum by an independent finite chain and sine transform. Check ideal identities to $10^{-9}$. Distinguish ensemble integrations from experiments.

Use 10,000 launches in each of seven groups measuring two source quadratures at the lag, two joint receiver quadratures, and return frequencies at the two endpoints and at an independent time uniform in the late interval. Include bias 0.005 and sampling tolerances 0.05 for signed readings and 0.025 for binary rates. Reject only with a strict interval separation. Check whether an ordinary single receiver contrast already suffices to reject one common total energy. This comparison may add value as a model consistency test even when that rejection is easier.

## Search log

~~~text
site:arxiv.org Friedrichs Lee model energy distribution decay products long time limit survival amplitude spectral density equality initial final state spectrum energy
site:arxiv.org scattered wave energy distribution asymptotic free Hamiltonian energy spectral measure local decay wave operators compact perturbations conservation Kato Rosenblum RAGE
site:arxiv.org asymptotic conservation of energy distribution for decaying quantum states outgoing particle spectrum Giacosa finite time Lee model
site:arxiv.org rank one perturbation Rajchman measure weak stability Fourier transform tends to zero hereditary spectral measure RAGE compact observable
site:arxiv.org quantum decay spectrum photon initial spectral density emission far field energy distribution conservation spontaneous decay Friedrichs spectral function 2026
site:arxiv.org compact perturbation scattering RAGE asymptotic expectation free observables compact difference functional calculus time average quantum dynamics
site:arxiv.org long time decay "energy distribution" decay quench final state spectrum characteristic function amplitude asymptotic survival particles
site:arxiv.org convergence distribution energy release open systems emitted photons quantum energy distribution spectral measures weak limits disappearing discrete states
site:arxiv.org "convergence" "RAGE theorem" "compact" orbit operator weak stability continuous measures escape finite dimensional dynamics
site:arxiv.org atomless measures uniform concentration small intervals weak convergence Levy concentration function weak convergence distribution function theorem Polya
site:arxiv.org "asymptotic" "energy distribution" unstable states decay Lee long time "spectral function" Giacosa
site:arxiv.org "energy distribution" "survival amplitude" spontaneous emission asymptotic "Lee" nonexponential decay outgoing 2025
site:arxiv.org convergence uniformly probability measures intervals weak convergence atomless Polya theorem cumulative distribution Wasserstein moments
site:arxiv.org "Rajchman" "weakly stable" unitary individual orbits reducing cyclic spectrum
site:arxiv.org Duhamel survival amplitude outgoing energy characteristic function spectral distribution late times transition final energy decay unstable state
site:arxiv.org "asymptotic" "spectral density" "decay products" energy distribution Lee model decay probability QFT asymptotic distribution mass unstable particles
site:arxiv.org Lee decay model exact energy distribution decay products asymptotic Giacosa spontaneous emission long time limit 2026
site:arxiv.org "A many-body RAGE theorem" particle loss energy compact observables Lampart Lewin
site:arxiv.org free compact perturbation "scattering" Rajchman spectral measures asymptotic observables energy distribution quantum Lévy characteristic function
"023818" "Berman" Ford spectrum spontaneous emission 2010 spectral function result
"spontaneous emission" "Berman" "Ford" 2010 spectral distribution exact eq PDF
~~~
