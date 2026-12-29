# 38D · The price of specifying which wave shapes the receiver sees

29 December 2026 UTC · [Source 07065fc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/07065fc2f028867613e008d7647109e9c235e209) · [38C](blank.md)

## Smallest claim

Keep the coherent-state model, fixed instrument and calibrated units of [38C](blank-proof.md). Replace exact scale symmetry by a finite list of real orthonormal pulse shapes in the past. On **all** coherent inputs require blank probability equal to a fixed vacuum factor times the exponential of minus a common sensitivity times the sum of squared real projections on the list. For sensitivity from zero to one, find the greatest allowed vacuum factor. Test dependence on the orientation of the plane of two shapes relative to the quarter turn $J$, on the clock window and on the implementation. Do not assume the effect Gaussian in the necessity argument.

## Prior work and narrowing

* [Holevo, published 2021](https://doi.org/10.1134/S0081543821020085), [preprint Proposition 1, Eqs. 9–11, types 1–3 and §4](https://arxiv.org/pdf/2007.02340#page=5), gives Gaussian measurement densities, their boundedness, norm and decomposition into commuting and canonical parts. [Dereziński and Karczmarczyk, published 2020](https://doi.org/10.1007/978-3-030-31531-3_17), [preprint Prop. 26](https://arxiv.org/pdf/1701.07297#page=20), gives the norm for real positive Gaussian Weyl symbols. See also [Holevo, 2021, §2](https://www.mdpi.com/1099-4300/23/3/377) on homodyne and heterodyne measurement channels. Treat the operator step as prior work. Translate it into a bound on **one binary event** specified by a coherent diagonal, including singular directions.
* [Hackl and Bianchi, published 2021](https://doi.org/10.21468/SciPostPhysCore.4.3.025), [Prop. 13, Eqs. 228–230](https://arxiv.org/pdf/2010.15518#page=29), gives Gaussian restrictions in terms of the restricted complex structure. [Local detector analysis, p. 17](https://arxiv.org/pdf/2103.13400#page=17), [published](https://doi.org/10.1088/1361-6382/ac1b08), and the [response, Eqs. 40–42 and Fig. 5](https://arxiv.org/pdf/2108.02794#page=16), [published](https://doi.org/10.1103/PhysRevD.104.085014), distinguish local mixedness from a uniform positive floor. The latter constructs arbitrarily pure modes using rapid oscillation. Their spatial models and entanglement objective differ. Keep this loophole explicit in time.
* [Finite-interval Hilbert operator, Prop. 3.1, Eq. 3.2](https://www.math.nagoya-u.ac.jp/~richard/papers/Singular.pdf#page=9) gives a hyperbolic tangent multiplier. Compare [33I](../ActionScale/blind-proof.md) on the half-line. The [38C sources](blank-protocol.md) address local vacuum limitations and detector tomography. Distinguish an interval of the **action coordinate** from compact support of a physical field or a finite-resource apparatus.
* Locations refer to the linked versions. Searched for subsequent applications through the date above. Coverage of paywalled texts and citations is incomplete. No priority claim. The residual question concerns a readable calibration rule for a time gate, the best second shape for a specified first and a phase test of the implementation.

## Frozen checks

1. Start with one commuting shape and one pair, then a finite list. Compute the upper envelope and exhibit the effect. Remove the prescribed diagonal, common setting, fixed shape, and time support in turn. Test whether window length alone makes a lower bound possible. In the unit gate use an ideal flat first shape and then a smooth oscillating envelope. Refine the time resolution separately from frequency or integration range.
2. Primary physical labels use $u(t)=\sqrt2\sin(\pi t)$ and $v(t)=-\sqrt2\sin(2\pi t)$ on $0<t<1$, zero elsewhere. Keep a common clock cut at 1. Compare the ideal maximizing two-shape effect at sensitivity one on coherent labels $u$ and $Ju$. Use the difference of blank rates, turned minus direct. Alternative is a whole-mode phase-insensitive counter with the same direct rate and background. Allow .005 adverse error per hypothesis in the contrast, overall risk .01, one fixed midpoint. Include a held-out angle $\pi/4$, half sensitivity, and a deliberately incorrect treatment of the two projections as the same complete optical mode. Keep every launch. No other contrast for inference.
3. Independently integrate the two-shape comparison in time and in frequency. Check blank probabilities against direct number-state sums for a displaced thermal oscillator, plus an independent commuting quadrature integral. Target $10^{-9}$ absolute agreement on resolved analytic identities. Separate cutoffs, truncation, deterministic quadrature and hypothetical finite data. Count extra calibrations and compare to standard quantum optics. A working construction still assumes the quantum noise and the readout.

## Search ledger

~~~text
n9506  site:arxiv.org Gaussian POVM classification noisy homodyne heterodyne Holevo Gaussian observables density norm Gaussian measurement operator
n9507  site:arxiv.org Gaussian Weyl quantization operator norm Gaussian kernels Hermite functions oscillator semigroup singular degenerate symbol rapid Decay eigenvalues positive
n9508  Gaussian local detector modes quantum field vacuum symplectic eigenvalue partner mode dark count efficiency local photon mode type I split local squeezing causal vacuum counts
n9509  site:arxiv.org coherent states covariant Berezin transform Gaussian effect Gaussian Wick quantization norm positive bounded gaussian reproducing kernel Fock space
n9510  Holevo 'The structure of general quantum Gaussian observable' DOI published 2021 cites Gaussian measurement homodyne 2025
n9511  Derezinski Karczmarczyk 'Quantization of Gaussians' theorem 2018 publication doi Weyl quantization Gaussian norm
n9512  site:arxiv.org local bosonic field mode vacuum detector thermal field squeezing partner purification single localized oscillator wavepacket entanglement symplectic positive frequency time
n9513  quantum detector dark count NO click probability Gaussian receiver squeezed vacuum time localization mode purification measurable wave packets Bogoliubov local detection vacuum fluctuation
n9514  Kähler angle real subspace quantum Gaussian complex structure vacuum entanglement symplectic eigenvalue reduced state fermionic bosonic Gaussian systems Hackl formula entropy
n9515  time localized bosonic modes purity single mode compact support vacuum harvesting frequency bandwidth chiral free fields local detectors 2026
n9516  site:arxiv.org detector localized single mode high purity vacuum local modes minimum energy size cavity modes pureness bandwidth Reeh localized detectors entanglement theory profiles 2025 2026
n9517  site:arxiv.org 'Structure of a General Quantum Gaussian Observable'  homodyne measurement Holevo 2024 2025 2026 covariance measurement noncommutative
n9518  site:arxiv.org photon local detection vacuum fluctuations unavoidable false positives quantum detector  modes localized Gaussian detection finite bandwidth time interval
n9519  finite Hilbert transform interval norm logit diagonalization tanh spectrum Tricomi Widom singular values 1/sqrt3 indicator rectangular pulse Hilbert transform log ratio
n9520  site:arxiv.org optimal partner modes localized interval Hilbert transform maximally pure Gaussian partner purification entanglement harvesting vacuum localized modes conjugate purity time resolution
n9521  site:arxiv.org finite Hilbert transform diagonalization tanh interval spectrum singular integral truncated two intervals Katznelson Mellin
~~~
