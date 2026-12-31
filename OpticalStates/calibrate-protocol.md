# 37C · Can ordinary wave calibration replace the unknown-input displacement rule?

29 December 2026 UTC · [Source a0d39a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a0d39a15101471b0c8f8da16bb7ca22e0a75b67d) · [Why the premise matters](pairing-proof.md)

## Small claim

Suppose we calibrate that the **whole scan** translates correctly on ordinary wave labels in both directions, with specified inverse displacement matrices, and check the round trip on those waves. Keep substitution under independent displacement lotteries and joint use. Do we need to assume the same translation rule on every unknown preparation? Test Gaussian smoothing, its null sets and the effect of adding then compensating an independent reference with a continuous density. Ask separately about the unmodified device using either continuity of its response to a small shift or the stronger countable-mixture and preparation assumptions from 36X. Avoid assuming quantum states or quantum channels in the initial inference.

## Prior work and access

* [Lobino et al., 0811.2784, opening argument and Eq. 1](https://arxiv.org/pdf/0811.2784#page=1) and [Rahimi-Keshari et al., 1009.3307, Eq. 12](https://arxiv.org/pdf/1009.3307#page=5) already determine process action from coherent waves by linearity in the quantum representation. [2502.04454, Theorems 2 and 3](https://arxiv.org/pdf/2502.04454#page=5) give bounds for quantum channels on new inputs from low-energy coherent-state tests. That is a stronger domain with a trace norm from the start. We have only measured probability functions and access to a restricted set of preparations.
* [Wiener's approximation theorem, Theorem 2.1 in 2405.08678](https://arxiv.org/pdf/2405.08678#page=3) gives density of translates for a nonvanishing Fourier transform. Injectivity against bounded functions up to null sets is standard. [Sabapathy, 1412.5342, Theorem 1](https://arxiv.org/pdf/1412.5342#page=3) treats Gaussian noise sufficient for ordinary wave mixtures. [36O](attenuate-proof.md) and [36T](reverse-proof.md) already use positive random displacement exchange. [36X](mixing-protocol.md) gives the dense-domain extension precedents.
* [Randomized displacement benchmarking, 2405.15237, Fig. 1](https://arxiv.org/pdf/2405.15237#page=2) randomizes and compensates displacements before measuring return. Credit the control idea. Here a single independent offset may be arbitrarily small and the question is uniqueness of the inferred response, including fixed exceptional offsets. Searches included convolution, classical probe tomography, displacement twirling and restricted-domain extensions. Preprint locations inspected, with other searches partly limited to abstracts and snippets. No priority claim.

## Comparisons set before implementation

1. In a single optical mode take gain 2, transmission .5, a single excitation before loss, and a real diagonal stretch. Compare the recovered scan with a direct conventional squeezed-number calculation. The sole physical contrast adds an independent random reference with density $G(u)=\exp(-|u|^2)$ relative to $d^2u/\pi$ in measured displacement units. Compare subtracting its mapped value after the device with omitting subtraction. Record zero-setting quiet rate on every launch. Require independent calibration and bias at most .003 per prediction. Use a midpoint with .01 directional risk. Other settings are diagnostic. Hold out gains 1.3 and 3. Check the zero-shift case, a partial mismatch in the compensation, and independent refinement of integration grid and occupation cutoff. Absolute target $10^{-8}$ after refinement.
2. Try to evade pointwise inference by changing the response at an isolated displacement. Test whether arbitrary scan mixtures actually identify an atom on a restricted ordinary-wave and one-excitation domain. Compare finite displacement grids with smooth jitter and deliberate point mass. Make clear which joint and source closure conditions are absent in any counterexample.
3. Measure the ill-conditioning of Gaussian inversion separately by varying the frequency of bounded probability differences. Compare exact attenuation with direct quadrature. Do not turn a failure of a general inverse into an impossibility theorem for quantum channels. Distinguish pointwise conclusions, generic inputs and inference with finite data.

## Search ledger

~~~text
n9062  coherent state process tomography reconstruction nonclassical states Glauber Sudarshan representation shifted input translational covariance verification unknown process ordinary waves assumptions
n9063  operational probabilistic theories resource restricted quantum optical tomography coherent state nonclassicality substitution Gaussian convolution positive P arbitrary input coherent signal deconvolution injectivity
n9064  shift covariance Husimi Q channel coherent state tomography displaced random mixing calibration convolution measure Wiener Gaussian classical states process nonclassical
n9065  continuous variable bosonic quantum process coherent tomography generalization displacement D'Ariano generalization bound arbitrary input coherent states non classicality nonclassical probes
n9066  nonclassicality breaking optical channel unit Gaussian noise classical channel Glauber-Sudarshan representation Husimi Q displacement convolution nonclassicality depth
n9067  site:arxiv.org Gaussian convolution Husimi Q function nonclassicality breaking channel vacuum additive noise turns P into Q heterodyne random mixture Gaussian quantum channel
n9068  site:arxiv.org coherent state quantum process tomography arbitrary optical separation estimates bounded energies approximate classical input training nonlinear map displaced output channel generalization nonclassical
n9069  site:arxiv.org Wiener Tauberian theorem Gaussian convolution bounded functions injective almost everywhere quantum phase space tomography generalizations bounded operators
n9070  site:arxiv.org duality Markov kernel factorization Gaussian convolution deconvolution displacement covariance quantum reference blind equal mixtures classical tomography operational resources
n9071  site:arxiv.org Glauber Sudarshan P function vacuum noise convolution nonclassicality depth Lee Husimi function gaussian random displacement inverse
n9072  site:arxiv.org nonclassical generalization coherent state tomography energy-constrained gates bound learning channels coherent probes continuous variable small error
n9073  site:arxiv.org classical learning quantum processes nonclassical generalisation coherent states bounds photonic experimental channel testing task energy generalization error
n9074  site:arxiv.org translation invariant Markov kernel experiment comparison Blackwell Gaussian location convolution bounded completeness normally distributed statistical family transformation
n9075  site:arxiv.org Gaussian deconvolution inverse heat equation ill-posed Lipschitz high frequency minimax logarithmic sup norm supersmooth recovery Wiener
n9076  site:arxiv.org bosonic displacement twirling quantum channel covariant Gaussian random displacement undo displacement before after channel finite-energy displacement twirl continuous variable teleportation
n9077  site:arxiv.org displacement randomized benchmarking twirling non gaussian noise displacement channel oscillator quantum gates bosonic phase space Pauli twirl Gaussian finite energy control
n9078  site:arxiv.org continuous variable quantum gate randomized compiling displacement encoding decoding finite Gaussian random displacements GKP symmetrization displacement-covariant twirling real Weyl
n9079  site:arxiv.org Gaussian modulation shift covariance calibration optical displaced outputs untrusted device process tomography randomized displacement reversibility channel coherent state non Gaussian
n9080  "displacement twirling" bosonic Gaussian channel random displacement twirl logical Pauli filter Gaussian states bosonic systems finite twirling quantum channel simulation
n9081  continuous-variable randomized benchmarking displacement sampling twirl displacement covariance continuous gaussian randomization channel error mitigation optical stochastic twirling inverse
n9082  site:arxiv.org Wiener approximation translates Gaussian tensor product coefficients completeness injectivity bounded functions weak-* Gaussian convolution
n9083  site:arxiv.org continuity countably affine maps on dense subset trace class quantum state restricted preparations operational transformation instruments coherent states equivalence mixtures extension tomography
n9084  site:arxiv.org continuity positive quantum linear map dense domain extension operational theories preparing arbitrary states countable convex mixtures trace norm channels
n9085  site:arxiv.org coherent state process tomography zero probability set null exceptional displacement continuity randomization finite mixtures quantum channels measurement noncontextuality bosonic modes
n9086  site:arxiv.org bosonic random displacements averaging twirling continuous quantum error correction Gottesman Kitaev Preskill random finite phase space displacements cavity
~~~
