# 33Z · Does a complete symmetry and local calibration force straightness?

29 December 2026 UTC · [Source 88e5431](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/88e54312e13dc15206caaab2bd5ce021c5e5e056)

**Claim to challenge.** On the action-normalized real time history, impose all time translations and positive Doppler dilations, common-offset invariance of pair probabilities, smooth pure rays, a nonnegative translating clock with a unique vacuum, and the ordinary infinitesimal distance everywhere. Must finite probabilities be Gaussian, or does energy equality still add something? Test uniform differentiability in $L^2$ and the full observable probability law, including a check that time translations and scale changes are implemented together.

## Overlap

* [Continuous wavelet reconstruction, Eq. 2](https://arxiv.org/pdf/0804.3254#page=3) gives the classical isometry when the analyzing function is admissible, in conventions specified there. [Bacry and Muzy §2.1](https://arxiv.org/pdf/cond-mat/0207094#page=4) use the invariant area element of the time-scale half-plane for infinitely divisible processes.
* [Mallat, Group Invariant Scattering](https://doi.org/10.1002/cpa.21413), [Prop. 2.5](https://arxiv.org/pdf/1101.2286#page=14) combines a norm-preserving wavelet analysis with nonexpanding nonlinearities. [33T](pulse-proof.md) uses a circular transformation with Lévy exponent on the time axis. Its weak calibration is nonuniform, and it has a preferred amplitude. The candidate control applies the same circle to normalized coefficients on the whole time-scale half-plane. No claim of a new wavelet transform or scattering method.
* Searched scale-covariant analysis, probability kernels, nonlinear embeddings, wavelet networks, earlier and later work on affine representations. Selected texts and index results. No priority claim. [33U](height-proof.md) already gives an upper bound on the generator. Check the strict case separately.

## Fixed comparison

Try $Wx(t,s)=2s^{3/2}|D|e^{-s|D|}x(t)$ with area $dt\,ds/s^2$ for $s>0$. After it use [33T](pulse-proof.md)'s three coordinates, with $\pi$ replaced by $2\pi$. Preserve any failure of the first construction. Compare the same unit packet of [33U](height-checks.md), the packet at half amplitude and a Doppler factor 3. Hold out .25 and 2 amplitudes. Test partial and full scale coverage, two independent integrations of the finite cost, and mean clock energy separately from both speeds. Target $10^{-8}$ at final quadrature refinement, quantify any residual error. Check a broken measure.

Primary comparison is the unit packet vacuum probability with the supplied action calibration. Count every launch, systematic .005 per predicted mean, one-sided .01 risk under the two fixed models. Reassess whether any extra premise is hidden in the positive route. Fold the findings into one short repository guide.

## Search ledger

~~~text
n7451  continuous wavelet transform affine group equivariant nonlinear feature embedding L2 Lipschitz isometry admissibility Calderon formula scale translation covariant scattering wavelet
n7452  Poisson wavelet transform harmonic extension vertical derivative L2 isometry Littlewood Paley g-function scale covariant wavelets
n7453  negative definite translation invariant distances on Hilbert space scale invariant wavelet coefficients sine cosine non gaussian infinitely divisible Levy embedding
n7454  scale invariant compound Poisson wavelet fields continuous multiplicative cone construction random measures affine group Levy noise selfsimilarity
n7455  positive energy affine group wavelet coherent states nonlinear equivariant map wave packet fock space massless fields dilation symmetry unique vacuum
n7456  site:arxiv.org continuous wavelet transform upper half plane square integrable admissibility constant Plancherel formula Grossmann Morlet Paul measures
n7457  site:arxiv.org Poisson kernel real line Littlewood Paley G function derivative vertical Poisson semigroup equality L2 norm harmonic extension function
n7458  site:arxiv.org translation and dilation invariant wavelet transform kernels nonlinear wavelet transform sine cosine Hilbert metrics Mallat scattering nonlinear contractions
n7459  site:arxiv.org stochastic processes Poisson wavelet control measure upper half plane scale translation invariant infinitely divisible process Bacry Muzy log infinitely divisible field
n7460  site:arxiv.org nonlinear isometric feature maps scale invariance hyperbolic Haar wavelet embedding random Fourier features affine equivariant scale group convolutional networks
n7461  site:arxiv.org Calderon continuous wavelet transform isometry admissible wavelet irreducible representation affine group admissibility wavelet formula upper half plane recent 2024
n7462  site:arxiv.org Poisson wavelets Calderón Plancherel isometry formula square integrable representation half plane 2023 time frequency concentration
n7463  Group invariant scattering Mallat 2012 publication doi Proposition 2.5 Log infinitely divisible multifractal processes DOI Bacry Muzy 2003
~~~
