# 38J · What an independent clock costs

29 December 2026 UTC · [Source d440e1a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d440e1a047c4b8b4613ff86b0e346a04ab8b8062) · [Compact gate obstruction](windows-proof.md)

## Smallest question and prior work

Can one **past-supported** real voltage weight, repeated at a fixed period, give commuting quadratures with independent coherent fluctuations at all distinct ticks? No compact start is required. Test compact, exponentially fading and unlimited memory separately. Determine the least mean angular frequency of a normalized one-particle mode, its attainability, and whether this suffices for an executable sequence of measurements. Consider extension of the memory obstruction to a bounded event with sufficiently regular vacuum correlation.

* [Pfister course notes, Thm. 7.2.2 and Eq. 7.5](https://pfister.ee.duke.edu/courses/ecen455/digicomm.pdf#page=129), [Cioffi, chapter 3 §3.3, Eq. 3.71](https://cioffi-group.stanford.edu/doc/book/chap3.pdf#page=24), and [30G](../Absorption/roll-protocol.md) cover the Nyquist spectral sum, orthogonal shifts and smoothing the flat spectrum by convolution. The sampling condition and flat-band construction are prior. Here only the positive-frequency sum is relevant and the weight must be a real past voltage filter for the current. [Margolus, preprint, Eq. 4 and discussion of Prop. 7](https://arxiv.org/pdf/2111.00297#page=2) treats rates of distinct states and energy width. Treat the energetic speed limit as established. Look for what causality does to equality.
* [Kulczycki et al., published in Proc. LMS](https://doi.org/10.1112/plms/pdq010), [§2, Eq. 2.4](https://arxiv.org/pdf/0906.3113#page=6) recall half-plane support and Hardy space equivalence. [WPI lecture 12, slides 43–44](https://spinlab.wpi.edu/courses/ece531_2009/12linearestimation.pdf#page=43) gives the discrete spectral factorization theorem. Use the continuous outer-function construction, checking its logarithmic integrability and reality explicitly. [Gulla and Skaar, PRL 2021](https://doi.org/10.1103/PhysRevLett.126.073601), [Eqs. 16–21, 32](https://arxiv.org/pdf/2008.07483#page=3), distinguish restrictions on positive-frequency amplitudes from preparation of causal light. A past quadrature is a weaker request than a localized photon or a complete causal oscillator.
* [Chaudhury and Unser, manuscript, Theorem 3.2](https://arxiv.org/pdf/1107.4619#page=10), [published version Thm. III.2](https://bigwww.epfl.ch/publications/chaudhury1102.pdf#page=4), relate vanishing moments to Hilbert transform decay. [Raczyńska and Urbanowski, published 2018](https://doi.org/10.5506/APhysPolB.49.1683), [Eqs. 39–44](https://arxiv.org/pdf/1802.01441#page=12) study power tails in a particular unstable-state spectrum. A ban on exponential decay of an entire survival amplitude alone would not exclude isolated zeros at ticks. Check what follows from exponential decay of the commutator and finite mean energy, using the [38I analytic precedent](windows-protocol.md).
* Searched signal processing, wavelets, asymptotic decay, photon localization and time bases through the date above, with related prior references and subsequent applications. Available text, metadata and preprints only. No priority claim. Preserve the distinction between ordinary pulse design and a derivation of physical records.

## Frozen tests

1. Set the tick to one. In cycles per tick try the positive-frequency density given by a unit uniform convolved with a positive delay in frequency having survival $(1+v/a)^{-4}$, primarily $a=1$, held out $.1$ and $2$. Compare a flat positive band, a two-sided white-envelope model, and the raw weight $(-t)e^{kt}$ on $t\le0$ with $k$ chosen to match the mean frequency. Derive the actual raw filter and try to disprove its time support. Refine bandwidth, temporal wrap, and finite lookback separately. Check periodization, direct complex overlaps, the first moment and residual future mass. Target $10^{-8}$ absolute agreement on resolved spectral identities. Finite transforms and time cuts get separate errors. Report the failure of hard cuts if they spoil the form norm.
2. Primary observable uses a coherent label equal to the quarter turn of the first unit mode of each design. Read **only** the next translated quadrature with the [38I blank rule](windows.md). Compare with vacuum using independent launches. No conditional selection or intermediate measurement. Both the preparation and receiver must be independently characterized for each design. Use the absolute predicted blank drop of the matched exponential model versus zero to set a midpoint if the difference exceeds .004. Allow .002 adverse contrast bias per hypothesis and risk .01. A classical Gaussian calculation must use the same covariance and calibrated means. No other comparison for rejection.
3. Test a smooth finite-memory truncation and an incorrect zero-phase factor. Distinguish a joint spectral measure from local time-ordered hardware. Check if a normalized mean-frequency bound says anything about an actual energy payment per record. Keep probability, an individual record and an action unit separate.

## Search ledger

~~~text
n9606  Nyquist sampling positive frequency temporal modes orthogonal translates compact support one sided photodetection analytic signal quantum optics train
n9607  orthogonal translates strictly positive frequencies pulse train causal time localized single photon positive frequency periodically spaced power spectrum
n9608  Nyquist criteria orthogonal translates with causal impulse response spectral factorization square root raised cosine exponential tail exact
n9609  chiral current vacuum orthogonal smearing disjoint separated time discretization positive frequency temporal modes Nyquist sampling photodetection
n9610  causal spectral factorization lower bound differentiability alias one sided orthonormal translates positive frequency Balian Low time localization wavelets
n9611  orthogonal temporal modes positive frequencies quantum optics temporal localization orthogonal shifts Nyquist pulse
n9612  positive energy photon time localized pulse Hilbert transform orthogonal translates wave packet pulse trains detection
n9613  one sided Fourier spectrum integer shifts orthonormal periodization positive axis wavelet time Hardy orthonormal translates
n9614  Paley Wiener continuous time causal spectral factorization Szego Kolmogorov integrable log minimum phase outer real line causal filter energy
n9615  real wavelets analytic Hilbert transform pair perfect orthogonality integer shifts no exponential decay
n9616  orthonormal integer translates periodization squared modulus fourier transform theorem Meyer wavelet lecture notes proposition
n9617  logarithmic integral condition Paley Wiener modulus Fourier transform supported half line sufficiency theorem  causal filter L2 spectral factorization real
n9618  Nyquist pulse spectral shape density convolution rectangular Nyquist criterion root pulse orthogonal translation equations pdf
n9619  quantum mechanics orthogonal states equally spaced times minimum energy positive frequencies Margolus Levitin periodic spectrum infinite number distinct states
n9620  Floquet orthogonal wave packets periodic positive energy shape translated wavefunction single electron levitons sinc time bins quantum Hall
n9621  quantum field Huygens principle vacuum correlations long time tails exponential commutator decay positive energy spectral density zero temperature power law Khalfin theorem inverse moments survival amplitude zeros discrete times
n9622  power law late time autocorrelation analytic spectral density endpoint positive spectrum unstable state survival amplitude nonexponential decay positive energy Khalfin Paley Wiener Watson lemma
n9623  causal Nyquist pulses Hilbert transform orthogonality well localized shifts orthogonal analytic wavelets exponential decay exact
n9624  site:arxiv.org positive-frequency Nyquist pulses mutually orthogonal shifts quantum state modes temporal levitons orthogonal atoms
n9625  site:arxiv.org "Paley-Wiener" "spectral factorization" real line continuous time density matrix log integral Hardy H2 outer theorem
n9626  site:arxiv.org causal functions Paley Wiener half line prescribed modulus logarithmic integral positive theorem causal filters Paley Wiener condition
n9627  Hilbert transform and wavelets from non local to local Chaudhury Unser DOI published decay
n9628  site:arxiv.org positive energy survival amplitude power law asymptotic threshold Khalfin large time spectral density analytic
~~~
