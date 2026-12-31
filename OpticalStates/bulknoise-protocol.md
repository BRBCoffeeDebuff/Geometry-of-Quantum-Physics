# 42N · Does conformal noise on the filling give a quantum vacuum?

29 December 2026 UTC · [Source 46bc348](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/46bc3486c889b70b591e0b2bf5709f6f68707925) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42M](reflection.md) used dependence of an entire distribution on a single cost. The symmetries of the half-plane act on fewer pairs of tests than all rotations of an abstract Hilbert space. Test the remaining difference with independently scattered isotropic noise coupled locally to the hyperbolic gradient of the harmonic extension. Can it give the correct covariance, full Möbius invariance and clustering? If so, does derivative reflection still give positive lengths?

* [Bacry and Muzy, Eqs. (11)–(13)](https://arxiv.org/pdf/cond-mat/0206202#page=4) use independently scattered infinitely divisible measures on the time-scale half-plane and conical sets. [Pickrell, p. 8 and Proposition (1.16)](https://arxiv.org/pdf/math/0702672#page=13) discusses invariant Poisson configurations and the Gaussian limit under repeated convolution for invariant laws on holomorphic differentials with finite variance. See also the [2026 preprint, Theorem 1.1](https://arxiv.org/pdf/2610.40057#page=2) on invariant measures on holomorphic functions. The random object and the growth question there differ from the current tests here.
* [Albeverio, Gottschalk and Wu, Proposition 5.11](https://arxiv.org/pdf/math-ph/0409056#page=31) already show failure of reflection positivity at sufficiently small intensity in a class of Euclidean convolutions. [Gottschalk, Theorem 1](https://arxiv.org/pdf/1506.01329#page=5) excludes positive metric in the specified non-Gaussian fractional Klein–Gordon models. The present field uses a boundary test harmonically continued before integration, with two bulk coordinates and one boundary coordinate. Check all finite intensities, including a Gaussian background.
* Compare the [hyperbolic boundary limit and reflection discussion](https://arxiv.org/pdf/math-ph/0611006#page=13) and [Mellin amplitudes for 1d CFT, §4 around Eq. (4.18)](https://arxiv.org/pdf/2106.00689#page=22). A term with four gradients integrated over the hyperbolic plane is familiar from contact interactions. An exact fourth moment has different constraints from a finite order of perturbation theory. Do not treat a negative result for a probability model as a refutation of interacting holography.
* Checked indexed open texts and related references across random analytic functions, wavelets, conformal random fields, hyperbolic probability and positive-metric reconstruction. No comprehensive citation coverage. The proposed comparison is among these hypotheses on one field. No priority claim.

## Frozen test

1. Construct the candidate with uniform angular marks and Poisson intensity per hyperbolic area. Normalize to unit coefficient of the exact minimum covariance. Check all integrals, translation clustering, conformal invariance, Gaussian limit and reflection including products. Seek an all-intensity obstruction from the two by two matrix of reflected **centered squares** of probes at different widths near the same point. A negative determinant at positive diagonal entries rejects reflection positivity. Distinguish ordinary positivity from this extra condition.
2. Map the reflection to inversion in the unit circle. Use unit-area $(1-x^2)_+^{3/2}$ shapes rescaled to radii $e^{-u}$ for $u=.5,1,2,4,8,16$ and held-out 24, 32. Check the reflected covariance in two ways. Refine the bulk integral independently and check the large separation logarithmic coefficient within 1% on the held-out scale differences. Target $10^{-5}$ absolute stability in the moment matrix at intensity one. Include a Gaussian control and weak non-Gaussian perturbation. Grid outputs are deterministic.
3. Use one scalar amplitude and its cosine at frequency two after independent standardization as in 42M to test the Poisson alternative at intensity .2 against a Gaussian. Budget .005 mean bias and one-sided .01 error. If insufficient use a narrower bias budget with explicit new calibration cost or retain the unresolved test. No interpretation as individual photon counts.

## Queries

~~~text
1 conformally invariant non Gaussian random field shot noise Poisson hyperbolic upper half plane boundary PSL2R Möbius invariant Levy noise wavelet field
1 conformal invariance infinitely divisible non gaussian random fields disk conformal Poisson point process hyperbolic disk boundary field kernel Poisson white noise
2 site:arxiv.org conformally invariant non-Gaussian log-correlated field boundary infinitely divisible Möbius invariant conformal noise compound Poisson
2 conformal stochastic processes hyperbolic invariant random fields non-Gaussian Poisson kernel wavelet boundary random Fourier Möbius circle Poisson points
3 site:arxiv.org infinitely divisible fields reflection positivity connected four point negative norm Albeverio GottSchalk Wu convoluted white noise Poisson non Gaussian Euclidean fields
3 site:arxiv.org conformal Euclidean stochastic field non-Gaussian reflection positivity counterexample Levy measure AdS boundary interacting
4 site:arxiv.org random analytic functions hyperbolic invariance non-Gaussian Poisson wavelets disk Bergman kernels random analytic functions gradients hyperbolic Gaussian analytic function non-Gaussian examples
4 site:arxiv.org non-Gaussian conformal invariant Poisson kernel PSL(2) invariant random distributions random holomorphic forms Hardy space wavelet
5 site:arxiv.org real valued conformally invariant non Gaussian fields with Gaussian free field covariance soup Poisson disk multiplicities nesting characterization log correlated loop field non Gaussian
5 site:arxiv.org randomly marked Poisson point processes field hyperbolic circle conformal log correlated random distribution conformal invariance PSL2(R) boundary fields
6 site:arxiv.org random fields wavelet representation Poisson point process white noise fractional Poisson fields self similar stationary increments wavelet Calderón shot noise
6 site:arxiv.org conformal shot noise Euclidean AdS boundary Poisson stochastic field non Gaussian Witten diagram reflection positivity
7 site:arxiv.org Gottschalk Thaler hyperbolic spaces Poisson fields boundary AdS reflection positivity non-Gaussian Laplace transforms Euclidean invariant measure noise
7 site:arxiv.org constructive AdS CFT triviality reflection positivity non-Gaussian Euclidean hyperbolic space Wick powers functional boundary Laplace
8 site:arxiv.org conformal invariant Levy noise non Gaussian fields kernel boundary of hyperbolic group Poisson embedding principal series representations invariant measure distributions
8 site:arxiv.org invariant measures representations SU(1,1) Bergman space Levy white noise non gaussian probability holomorphic functions Pickrell
9 site:arxiv.org shot noise random field Poisson wavelet synthesis scale translation invariant random fields stable poisson wavelet kernels Calderon
9 site:arxiv.org log correlated Levy fields cones half space continuous wavelet cascades Bacry Muzy Gaussian infinitely divisible fields
10 site:arxiv.org non-Gaussian hyperbolic invariant random holomorphic form distribution disk Pickrell invariant measure Moebius invariance non Gaussian weighted Bergman spaces
10 site:arxiv.org conformally invariant random functions holomorphic differential Pickrell probabilistic construction invariant probability measures PSU(1,1)
11 site:arxiv.org reflection positivity log divergences four point connected Schwinger function 1d conformal bootstrap scalar dimension one conformal block logarithmic term violates reflection positivity contact Witten diagrams
11 site:arxiv.org AdS2 massless derivative contact Witten diagrams (nabla phi)^4 logarithms 1d unitary unitarity conformal block dimension
12 site:arxiv.org hyperbolic plane marked Poisson process coherent states Bergman space invariant Poisson integral random PSL2 wavelet conformal invariance Levy measure pickrell
12 site:arxiv.org random measures invariant Bergman coefficients SL2(R) non Gaussian Poisson wavelets conformally invariant shot noise harmonic extensions gradients
13 site:arxiv.org Levy process convergence reflection positivity Gaussian 4-point function conformal invariance poisson wavelet infinitely divisible Baumann
13 site:arxiv.org conditionally positive definite conformal field theories Wightman infinite divisibility Schwinger functions reflection positivity infinitely divisible conformal current
14 site:arxiv.org 1D crossing radial quantization Cauchy Schwarz positivity connected correlator small separation logarithm truncated conformal bootstrap generalised free contact interaction AdS 2D
14 site:arxiv.org conformal scalar d=1 four point function tree level contact derivative interaction AdS2 analytic correlator
~~~
