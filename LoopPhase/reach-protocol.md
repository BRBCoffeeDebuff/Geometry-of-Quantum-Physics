# 29E · How far can a measured overlap take us?

28 December 2026 UTC · [Source 78cc935](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/78cc935aa8724144cd93f59c9f2b51778c4ae319) · [Local result and finite-window failure](order-proof.md)

**Two separate claims.** With the same two continuous additive unitary axes as in 29D, can analyticity of the two scalar return amplitudes near zero and perfect order visibility on a bounded open box about zero imply the global area law? With just one fixed vertical step and a finite horizontal grid, what is the sharpest upper bound on the next dark fraction if the same-axis complex overlaps up to the last trained step are known? Require that the finite statement survive without assuming analyticity or a specified oscillator. No claim of priority.

## Screen before derivation

* [Neeb, Annales de l'Institut Fourier 2011](https://doi.org/10.5802/aif.2660), [Theorem 5.2 and Corollary 5.3](https://arxiv.org/abs/1002.4792), give the exact passage from a scalar coefficient analytic near the identity to an analytic orbit. This is the principal prior theorem. Apply to one-parameter groups. [Huang, preprint, main Proposition](https://arxiv.org/abs/1704.03859) and [PoS QFTHEP2010 047, Theorem 2](https://arxiv.org/abs/1102.2417) concern analytic vectors for already postulated infinitesimal commutation relations on dense domains. Here there is no generator relation supplied.
* [Akutowicz, Math. Scand. 7 (1959), §1, Eq. (1.1)](https://scispace.com/pdf/on-extrapolating-a-positive-definite-function-from-a-finite-184wizjumh.pdf), treats extrapolation of a scalar positive definite function from a finite interval and cites Krein. Our observable compares two entire vector orbits and requires the phase convention of both orders.
* [Bingham, review manuscript](https://arxiv.org/abs/1108.0368), pp. 7–10, projection onto the finite past and Durbin–Levinson recursion (iii), gives the standard finite prediction variance. [Orthogonal Polynomials on the Unit Circle, published book chapter 9](https://doi.org/10.1017/9780511979156.010), [Eqs. (9.7.1) and (9.7.2)](https://ilt.kharkov.ua/bvi/structure/depart_e/d25/golinskii/dwnload/Orthogonal%20Polynomials%20on%20the%20Unit%20Circle.pdf), gives the wrapped Gaussian measure and polynomials. Treat any corresponding Gaussian determinant, interpolation coefficients and variance as prior mathematics.
* [Chefles, Jozsa and Winter](https://doi.org/10.1142/S0219749904000031), [Property 3 and proof](https://arxiv.org/abs/quant-ph/0307227), give the equality-of-Gram-matrices criterion for unitary equivalence of vector families and the phase freedom for rays. Our apparatus must realize both candidate extensions through the same pair of pulse groups, with phases fixed by an interferometer. Test attainability subject to that constraint.
* Followed the analytic-vector, extension and prediction connections as well as searches for later work on commutator testing, Krylov prediction and displacement fringes. See [29D](order-protocol.md) for the state-dependent and physical comparisons. Manuscript numbering, open versions and indexed excerpts used. Full citation coverage unavailable. The familiar mathematics is useful even in the absence of a new theorem.

## Fixed challenges

1. Apply the analytical condition separately to each axis. Test the claim with an exact unit-width counterexample from 29D and a smooth input. Challenge global stability even with exact Gaussian single-axis data by changing the sign of a phase ramp only in the tails of a symmetric Gaussian. Compare a scan within one width to at least one much larger shift. Check the tail by direct spatial quadrature at two resolutions. State what stays fixed as the tail recedes.
2. Use a separate finite experiment. Fix y at one and train at $x=jh$, $0\le j\le n$, with compensation .90 rad per area. Only these order fringes and the complex horizontal overlaps at the same grid points are available. Hold back $j=n+1$. Use the projection on earlier translated states to bound a next-step error and try to attain both extremes. Try singular data, complex overlaps, nonzero calibration errors, and adding a new shared level. The quantum and coherent-wave comparators apply the complete operators in sequence. Assuming a Weyl law would predict dark probability zero by construction and defeat this test.
3. Primary case $n=3,h=.5$, overlap $\exp(-x^2/2)$. Compare alternate spacings and lengths, smooth and random spectra. Verify by independent finite-dimensional unitaries, continuous group interpolation, positive matrix projection and the Gaussian formula. Tolerance $10^{-9}$ for resolved cases. Preserve ill-conditioning failures. Report a protocol to reject the conditional finite bound against a .30 dark rate at size .01, power .95 and bounded additional detector bias .005. Explore independent overlap errors .001 and true training dark rates up to .0001. Include calibration effort and misses. Secondary settings are mathematical checks only.

## Search ledger

~~~text
m4424  local Weyl commutation relations on analytic vectors on one state implies Weyl relations canonical commutation representations selfadjoint operators local exponential groups
m4425  canonical commutation relations analytic vectors on one vector exponentiate CCR commutation all real local Weyl relations Flato Simon Nelson integrability
m4426  Weyl relators commutation unitary groups analytic cyclic vector local commutation Stone von Neumann unique extension Heisenberg Lie algebra
m4427  analytic vectors CCR on state local commutation exponentials relation local Weyl representation characterization ground states oscillator
m4428  local equality characteristic function Gaussian unique extension real Fourier transform probability characteristic functions moments analytic Krein theorem Lukacs
m4429  if characteristic function Gaussian locally near zero must be Gaussian distribution coincidence on interval analytic determinacy Carleman moments
m4430  modulus of characteristic function gaussian near zero normal distribution Cramer decomposition Lukacs positive definite local transform
m4431  characteristic functions analytic absolutely monotone near zero moments finiteness even derivatives theorem probability Carleman cite theorem
m4432  Nelson analytic vectors one parameter unitary group exponential moment positive definite unitary matrix coefficient theorem analytic vector Neeb criterion Lie group
m4433  local Heisenberg group relations operators analytic vector common dense orbit integrability exponentiation commutation Lie algebra counterexample Nelson example
m4434  quantum tomography approximate GNS relation continuous displacement group regularity one state cyclic approximate commutator local phase Weyl characteristic function gaussian extrapolation
m4435  stability extrapolating characteristic functions probability measures from bounded interval analytic continuation error finite sample inverse problem characteristic functions positive definite Gaussian extension
m4436  finite differences unitary group extrapolation translation locally known analytic generator approximate linear prediction Hilbert space bandlimited oversampling extrapolating analytic functions polynomial stability Newton difference
m4437  predict stationary Gaussian process extrapolate characteristic function equally spaced time translate finite differences mean square prediction error analytic Gaussian kernel consecutive samples Karhunen Kolmogorov
m4438  approximate strongly continuous one parameter unitary groups local Weyl relations finite sample extrapolation discrete differences propagation dilation unitary orbit Krylov moment problem
m4439  continuous variable quantum commutator measured local Weyl relations on gaussian vN state calibration interferometric phase paired order local errors
m4440  new work extension CCR regularity local Weyl relations survey quasianalytic vectors commutation Nussbaum strongly commuting self adjoint criterion 2026
m4441  analytic vectors single Gaussian matrix coefficient implies analytic cyclic vector Neeb positive definite functions kernel theorem 2010
m4442  Gaussian time frequency ambiguity Pauli problem Gaussian marginals Fourier pair phase reconstruction radar ambiguity uncertainty Weyl relation displacement state
m4443  Robust estimation Gaussian from characteristic function on finite interval moments phase stability analyticity Cramer gaussian tail perturbations
m4444  unitary representation locally equal orbits vectors local to global analytic vectors positive definite function extends agreeing curves Krylov subspace cyclic group determinism stationary process reconstruction
m4445  Krein extrapolation positive definite function finite interval prediction operator Hilbert space vectors linear prediction weights bounds first unknown covariance Toeplitz matrix innovation Szego Verblunsky theorem projection
m4446  Krylov time extrapolation propagation unitaries agreeing on subspace error overlap matrix quantum state prediction autocorrelation quantum dynamics single orbit dynamical mode decomposition
m4447  prediction error extrapolate equispaced Gaussian covariance stationary process quantum Toeplitz Gram q-binomial Gaussian RBF kernel explicit prediction variance product determinant
m4448  unitary orbits coincide finite interval local operator commutation vector deterministic process bandlimited positive definite function RKHS local extension analytic vectors Weyl CCR
m4449  local commutativity unitary groups on analytic vector one vector extension canonical commutation Weyl analytic vectors Hegerfeldt time interval uniqueness unitary group positive energy
m4450  Powers Baumgartel Jorgensen unbounded operator exponentiate Heisenberg commutation relations subspace Gaussian representation local Weyl unitaries Neeb
m4451  Cramer theorem real random variables characterization normal law Gaussian sum independent random variables Cramér proof theorem 2025 characteristic function
m4452  local analytic vector theorem Nelson CCR commutation one vector displacement error counterexample sign of phase mask preserving Gaussian distributions
m4453  prediction error stationary Gaussian covariance q^(n^2) Toeplitz determinant Szego Rogers Szego coefficients Verblunsky polynomial wrapped normal distribution unit circle
m4454  wrapped normal distribution orthogonal polynomials unit circle Rogers Szego recurrence Verblunsky coefficients Gaussian q^n^2 norm product time series prediction
m4455  unitary finite orbit known overlap Krylov subspace worst case predict next step vector adversarial unitary extension Householder quantum process unknown gate prediction
m4456  Gaussian kernel equidistant nodes determinant Vandermonde interpolation prediction explicit extrapolation Gaussian radial basis functions equispaced cardinal product formula
m4457  Weyl pair commutation next step sharp error measured commutator unitary dynamics finite grid prediction Krylov displacement phase error
m4458  operator extension unitary interpolation finite vector pairs Gram equality bound overlap state conversion quantum channels Nielsen Jozsa Chefles
m4459  unitary extending partial isometries orthogonal polynomials unit circle finite sequence ambiguity next prediction vector matching Gram Fourier measure Szego Naimark theorem
m4460  orthogonal polynomials unit circle Golinskii 9.7 Rogers Szego 9.7.2 Gaussian DOI book prediction
m4461  Neeb analytic vectors unitary representations Lie group Annales Fourier 2011 theorem analytic coefficient cyclic vector subsequent 2026
m4462  Akutowicz extrapolating positive definite function DOI theorem finite interval uniqueness uncertainty Krein problem optimal bounds
m4463  Chefles Jozsa Winter On the existence physical transformations sets quantum states Gram theorem Fact unitary equivalence
m4464  Bingham Szego theorem probabilistic descendants partial autocorrelation finite prediction error variance theorem arxiv
m4465  analytic characteristic functions Lukacs Szász On analytic characteristic functions theorem Fourier Paciﬁc DOI 1952
~~~
