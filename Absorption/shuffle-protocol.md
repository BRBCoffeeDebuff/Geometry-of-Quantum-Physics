# 30O · Can a receiving surface remove the partner tag?

28 December 2026 UTC · [Source ebc5a95](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ebc5a954f3ecf25fc0f101d3f186026ad2330678) · [30N timing counterexample](locality-proof.md#conventional-predictions-and-where-the-hypothesis-fails)

## Screen and smallest claim

Keep the four-station score of 30N. Allow the local classical field, conditional on the common detector variables, to depend on the chosen partner. At each station suppose the complete incident field available for the response is a single nonzero vector in a fixed finite complex mode space when illuminated. Try an independent local random unitary followed by a random attenuator, with those controls inaccessible to the downstream response. Can a uniform bound on conditional log-energy differences suffice for an observable gap even for discontinuous decisions? Test separately finite controls and other accessible modes.

* [Volkoff, J. Russian Laser Research 2021](https://arxiv.org/abs/2008.09173), proof following Eq. (9), uses uniform sphere averaging of an optical input. [Leverrier and Cerf, PRA](https://doi.org/10.1103/PhysRevA.80.010102), [pp. 2–3](https://arxiv.org/abs/0904.4862), use passive linear optics, phase-space invariance and total photon number conservation. [Mezzadri, Notices of the AMS 54, 592–604](https://arxiv.org/abs/math-ph/0609050), §5, Eq. (5.12) and following algorithm, supplies the QR sampler. Treat both fixed-norm randomization and passive number preservation as prior work.
* [Makur and Singh, IEEE Trans. Information Theory](https://doi.org/10.1109/TIT.2024.3367856), [Definition 1, Theorems 1–2](https://arxiv.org/abs/2309.08475), give the minimum-density common part, products and simultaneous maximal coupling in the finite channel setting. Use the same elementary construction with continuous interval densities. [Geng and Viswanath](https://arxiv.org/abs/1305.1330) study neighboring noise-cost tradeoffs. No optimality of the random attenuation law is presumed.
* [Prior optical tests](locality-protocol.md) give the classical threshold alternative and triangle. [30N](locality.md) gave the count bound and a failure of timing histograms. The distinction here is between controlling a field distribution **conditional on the shared seed** and matching any finite collection of optical moments. Exact randomization, finite quadrature designs, measured indistinguishability and physical isolation are different assumptions.

Search included random optical networks, symmetry, finite random designs, detector mode response, timing shifts, coupling and attenuation. Citation follow-up included later optical randomization work. Some hits were only indexed summaries. No claim of priority. Use only the optical and elementary probability statements above.

## Frozen comparison

* Active pairs, 30N number mixture (.03,.96,.01), all four flags, dark probability .0001 per detector and base efficiency .75. Add an ideal independent number-preserving rotation over equivalent modes at each station and power transmission $\exp(-Z)$ with Z uniform from 0 to L. Use L = .08 for the test. Count loss, including variation of the two-photon survival probability. Require all admitted modes to be counted with the same efficiency. Competing local fields may have arbitrary partner-dependent directions at each site. At fixed hidden variables the range of log active energy per site over partners is at most .004. Controller seeds must be independent of each other, all prior variables and the setting. The detector receives only the transformed field. Compare ordinary particle allocation, conventional quantum optics and the 30N field hypothesis with the stated extra information.
* Check common interval overlap by direct partitions, independently optimize local click patterns on those partitions and compare to any derived bound. Test zero attenuation spread, large spread, hidden rotation alone, finite rotations, a bypass and a revealed control. Verify angular sampling in dimensions 1, 2 and 4 with 7 held out and spreads .01, .04, .08, .2 and 1, with .137 held out. Cross-check detector counts by quadrature versus analytic averages. Probability and matrix targets $10^{-9}$, optimization and refinement $10^{-6}$, sampling separately with 99% simultaneous coverage.
* One planned test with independent launches. Use 4,096 randomized pairs. A sole active flag earns one point, silence zero and all other records −1. Reject the characterized local field model at a sum of at least 2,560 with .02 additional adverse mean-score uncertainty on each side. Require size below .01 and power above .95. Withdraw if either fails or physical isolation and calibration cannot be justified. No other setting is a confirmatory test.

## Search ledger

~~~text
m5547  optical mode scrambling Haar random unitary coherent state fixed energy distinguishability hidden tags uniform sphere twirling photon number passive linear optics
m5548  symmetrization phase space Haar passive linear optics invariance Fock block isotropic sphere Gaussian quantum states Leverrier optical unitary invariants
m5549  random optical polarization scrambling active random attenuation countermeasure incoming light indistinguishability detector side channel hiding information efficiency mode mismatch phase randomization
m5550  homogenize spatial temporal mode scrambling unknown electromagnetic light field intensity fluctuations random optical attenuator log scale probability variation concealment deterministic hidden variables
m5551  randomization timing side channels padding uniform delays total variation privacy blanket interval uniform mechanism maximizing common support probability total variation geometric noise
m5552  minimal total variation distributions under shift uniform additive dither privacy optimal noise cost bounded support total variation (0 delta) differential privacy uniform
m5553  independent scrambling local shared random detectors optical contextuality energy anti-correlation quantum classical distinction Haar random unitary optical modes conditional input tags finite design exact distinguishability
m5554  input scrambling detector side channel photon detector efficiency mismatch mode randomization spatial frequency arrival time attenuation experiments 2026 quantum optics random scrambling light
m5555  fixed norm indistinguishability Haar and finite designs distinguish arbitrary nonlinear detectors randomizing bases coherent state mixtures photon number polarization randomization passive linear optics
m5556  convolution hiding small shifts timing channels uniform jitter optimum total variation overlap maximal coupling secret optical random attenuator log intensity
m5557  local hidden variable model photon polarization laser randomized phase wave field distribution Haar unit sphere anticorrelation independent detector outcome single photon threshold detection visibility
m5558  uniform random photonics scattering unitary mode mixing sphere distribution amplitudes speckle optical fiber matrix unitary Haar received intensity discrimination photon number preserving
m5559  scrambling direction by Haar random rotation uniform on sphere exact random transformations quantum optics fixed photon number passive orthogonal invariance de Finetti Leverrier Cerf Fock states
m5560  common part decomposition total variation over family probability kernels minimum density common overlap maximal coupling Doeblin coefficient product of channels probability theory
m5561  multivariate coupling maximal probability all equal product overlap common part density lower envelope coupling theorem total variation Doeblin coefficient independent outputs
m5562  worst-case detector responses random attenuator optical indistinguishability uniform log intensity variation insertion loss filters photon number transmission coherent states variable optical attenuator random distribution lognormal
m5563  unitary 1-design finite support arbitrary test functions versus polynomials Haar randomness approximate bosonic coherent states weak metrics Wasserstein projection detector quadrature t-design
m5564  experimental optical Haar random unitary interferometer finite polarization states high-dimensional optical modes sampling uniform unitary Mezzadri photonic chip universal transformations Reck
m5565  approximation Haar random projection optical statistical discrimination randomized pulse cross-talk using local temporal jitter uniform energy tags total variation optics 2026
~~~
