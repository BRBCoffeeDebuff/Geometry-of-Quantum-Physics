# Note 23C · A shortest route checked by three returns

27 December 2026 · [Input 8e93f3e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/8e93f3e69f8664924386ab9d0cde43155bb5dbd9) · [Plan](../RESEARCH_PLAN.md)

## Checkpoint before calculation

Take the [finite state space](pairs.md) with a continuous reversible autonomous clock. Is the pure-state path shortest in a geometry unchanged by every reversible mixer? Can just three returns at times $t,u,t+u$ certify the mechanism or falsify it? Assume fresh identical pure inputs, one stationary generator and an ideal projection onto the initial ray. Do not supply the energy spectrum to the inference. Test equal and incommensurate spacings, possible hidden whole turns and finite precision separately.

**What is already known?** The distinction between geodesic and actual evolution is established, including in experiments. The overlap bound itself is established. Look for a converse based on equality in that bound for the **same** orbit sampled unevenly, with an error budget for near equality. No priority claim. The narrowly screened sources use the indicated manuscript numbering.

| Prior result | Relation to this test |
|---|---|
| [Landsman & Rang, Theorem 1.1, Proposition 1.2(1)](https://arxiv.org/pdf/1911.06635#page=3) · [published](https://doi.org/10.1142/S0129055X20500191) | Kadison's affine symmetries correspond to Wigner symmetries, implemented by unitary or antiunitary maps. Apply this after 23B. The identification of physical energy remains separate. |
| [Barnum, Müller & Ududec, Definition 30 and Theorem 31](https://arxiv.org/pdf/1403.4147#page=16) · [New J. Phys.](https://doi.org/10.1088/1367-2630/16/12/123029) · [Brešar & Zhao, Corollary 3.3](https://arxiv.org/pdf/1801.01109#page=11), J. Lie Theory 28 (2018) 885–900 | A linear assignment of a conserved energy to every generator is a prior postulate. The commuting-map theorem applied to the traceless Lie algebra gives its scalar freedom. Neither determines the value of the action unit. |
| [Ashtekar & Schilling, §2 and Eq. 2.10](https://arxiv.org/pdf/gr-qc/9706069#page=9), public chapter manuscript · [Laba & Tkachuk, Eqs. 3.4–3.6](https://arxiv.org/pdf/1006.4447#page=4), [Condens. Matter Phys.](https://doi.org/10.5488/CMP.20.13003) | Geometric quantum mechanics, uncertainty, deviation from a geodesic and the fourth central moment are established. A reversible evolution can be a rotation without following a geodesic. |
| [Fröwis, Grübl & Penz, Proposition 1](https://arxiv.org/pdf/0804.4618#page=4) · [J. Phys. A](https://doi.org/10.1088/1751-8113/41/40/405201) | Closest continuous result. Equality in the survival bound at a nonzero time in the speed window requires two distinct frequencies with equal total weights. This comparison needs the variance of the generator. |
| [Ness et al., Eqs. 1a and 4 and discussion on pp. 10–12](https://arxiv.org/pdf/2104.05638#page=11) · [Sci. Adv.](https://doi.org/10.1126/sciadv.abj9119) | Uses Ramsey interferometry on a trapped atom and measures departure from geodesic evolution. This is prior experimental evidence, unlike our planned artificial data. |
| [Galvão & Brod, Eqs. 2–3 and Appendix A](https://arxiv.org/pdf/1902.11039#page=2) · [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.101.062110) | Closest finite-data bound. Tight overlap inequalities for three arbitrary rays. Test what equality implies when all three rays are from the same stationary evolution. |
| [Zhang & Sarovar, supplement “Choosing the sampling period”](https://arxiv.org/pdf/1401.5780#page=6) · [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.113.080401) | Identifies Hamiltonian parameters from larger sampled traces with Nyquist constraints. A finite set of overlaps with unlimited bandwidth can hide phase wrapping. |

Search included the Fleming and Mandelstam–Tamm bounds, geometric curvature, prior symmetry and energy correspondence results, subsequent measurements, positive definite functions and time-sampling ambiguity. Full citation coverage and paywalled final texts were unavailable. Searches can miss alternate terminology. The absence of an exact match here establishes no originality.

## Frozen test

* Use a path-independent stationary angular frequency generator, in radians per time unit. The conventional quantum prediction is the squared overlap with the propagated input. Classical coherent modes with the same transfer matrix and a matched recombiner predict the same normalized mean power. Calibrate frequencies and input fractions independently. A shortest-path rule using an invariant length must pass triangle equality at every intermediate time along a minimizing arc. The angle is the arccosine of the square root of each return probability. Fix the comparison before inspecting residuals.
* Primary example has two angular frequencies 0 and 1, weights 3/4 and 1/4, and $t=u=\pi/3$. Include a balanced control, three distinct occupied frequencies, a stationary state, exact frequency aliases on equal steps, irrational spacing and a fast orbit whose intervening turns are hidden. Separate rejection of a short segment from rejection of a geodesic continued past a cut point.
* Try the equality converse using the complex covariance of two phase factors. For $t=1$, $u=\sqrt2$ attempt a refutation with a three-level system and with near alias gaps $2\pi q$ for successive rational approximants to $\sqrt2$. Compare finite precision conclusions with exact equality. Require a bound on phase concentration or a counterexample. If continuous frequency concentration requires an externally measured bandwidth, state it.
* Use seed 230025, dimensions 2, 3, 5 and 8, at least 100 random systems each, include small and large spacings and random basis changes. Compare a direct complex matrix exponential with independent spectral sums and a real generator or differential calculation on selected cases. Check all inequalities to absolute $10^{-10}$ on bounded quantities. Do not classify small residuals as exact equalities. Separate deterministic approximation errors from a proposed statistical experiment. Keep examples where a weakened rule fails.
* For the energy assignment, test the dimension of the solution to the polarized linear commutation equations on all traceless generators of dimensions 2 through 4. Compare with commuting-only controls and an explicit nonlinear conserved assignment. This checks an application of a known theorem. No dimensionful constant is to be inferred from normalized probabilities alone.

## Search log

Web searches u1–u17 and u19–u24, scholarly search u18 (empty response).


~~~text
u1  site:arxiv.org quantum evolution geodesic Fubini Study stationary Hamiltonian necessary sufficient geodesic equal superposition two eigenstates geodesic curvature
u1  site:arxiv.org speed limit geodesic stationary Hamiltonians two eigenvalues equal probability Mandelstam Tamm tight strict geodesics minimum uncertainty
u2  site:arxiv.org quantum speed limit experimental tests photonic qubits geodesic time energy tightness Mandelstam Tamm inequality survival probability multiple times geodesic
u2  site:arxiv.org quantum speed limit three time points autocorrelation survival probability geodesic midpoint time evolution triangle inequality geodesic efficiency test
u3  site:arxiv.org time evolution shortest path geometry all states unitarily invariant metric projective space invariant Finsler Fubini Study uniqueness distinguishability distance monotone metric pure states
u3  site:arxiv.org geometric quantum mechanics observable generator invariant Kähler geometry Ashtekar Schilling Fubini Study geodesic all pure state time evolution
u4  site:arxiv.org derive time evolution generators energy observability linearity energy observables Hamiltonian general probabilistic theories dynamical correspondence Barnum Muller energy observability quantum Hamiltonian
u4  site:arxiv.org reconstruct quantum mechanics energy observability conserved quantities generators transformation Hamiltonian unique linearity generalized energy phase
u5  site:arxiv.org symmetry affine automorphism quantum states density matrices derive von Neumann dynamics Kadison Wigner finite dimensional continuous group reversible evolution density matrix Stone theorem
u5  site:arxiv.org reversible affine automorphisms state density matrices Wigner theorem Hamiltonian dynamical correspondence generator finite level reversible trace preserving
u6  site:arxiv.org Mandelstam Tamm speed limit saturating equal weights finite time experiment geodesic condition quantum geodesic stationary Hamiltonian Fleming Levitin Toffoli Horesh Mann curvature Laba
u6  site:arxiv.org operational test geodesic trajectory quantum dynamics three state overlap projective triangle equality Bargmann invariant geodesic efficiency shortest path measurements real time
u7  site:arxiv.org quantum geodesic path test use survival probabilities P(2t) P(t) Fleming inequality survival amplitude positive large times quantum Zeno equality condition time reversal
u7  site:arxiv.org experimental geometric efficiency quantum time evolution measured fidelity curvature purity information geometry Mandelstam Tamm photonics time optimal evolution
u8  "energy observability" Barnum Muller Ududec energy observable generator postulate Lie algebra conservation complex quantum theorem
u8  site:arxiv.org dynamical correspondence energy generator conserved one-to-one linear Lie algebra Barnum energy observability theorem
u9  "survival probability" "Fleming" theorem inequality equality states Hamiltonian geodesic Mandelstam Tamm minimal time eigenstates Fröwis
u9  site:arxiv.org "Fleming" survival probability dichotomy equality Hamiltonian two orthogonal eigenvectors Mandelstam Tamm lifetime
u10  site:arxiv.org "curvature" "geodesic" time independent Hamiltonian geodesic evolution projective space deviation geodesic Laba Tkachuk constraint two levels
u10  site:arxiv.org "geodesic" "stationary" Hamiltonian conditions geodesic curvature quantum unitary evolution Mostafazadeh Cafaro Alsing
u11  site:arxiv.org Wigner theorem density operators affine automorphism state space finite quantum states Kadison rank one symmetry proof unitary antiunitary Landsman
u11  site:arxiv.org one parameter group Wigner dynamics rank one projector infinitesimal density operators linear transformation Hamiltonian deriving Schrödinger equation
u12  site:arxiv.org positive definiteness characteristic functions phi(2t) phi(t) survival probability unitary return amplitude inequality lower bound overlap equality cosine Chebyshev
u12  site:arxiv.org cosine inequality squared overlap triangle three pure quantum states tight bound fidelity quantum overlap tests three states phase geodesic
u13  site:arxiv.org "shortest" path quantum velocity geodesic universal evolution metric pure states quantum information Finsler projective distance unique SU(d) invariant isotropy
u13  site:arxiv.org "geodesic" geometric quantum mechanics quantum evolution stationary Hamiltonian geodesic equation nonzero curvature balanced pure states two level criterion Bures projective
u14  "geodesic" "survival probability" stroboscopic quantum speed limit P(2t) equality cosine two eigenvalues energy characteristic function aliasing two incommensurate time steps
u14  site:arxiv.org quantum speed limit stability near equality Mandelstam Tamm spectral concentration gap certification saturation two level quantum states
u15  site:arxiv.org quantum speed limit near saturation stability Mandelstam-Tamm self-testing time energy spectrum two levels certifying qubit bound autocorrelation single time
u15  site:arxiv.org certifying two level systems dynamics survival probability dimension witness Hamiltonian identification speed limit tight robust
u16  "characteristic functions" "cosine" "positive definite" inequality equality 2t real parts Linnik Krein characteristic function modulus two point distribution
u16  "characteristic functions" "positive definite" inequality modulus |f(2t)| characteristic functions two point distribution cosine inequality
u17  site:arxiv.org Hamiltonian identification nonuniform time samples irrational time steps quantum stroboscopic aliasing ambiguity spectral reconstruction autocorrelation two frequencies
u17  site:arxiv.org quantum Hamiltonian frequencies identification aliasing multi rate sampling irrational times uniqueness sampled Schrödinger evolution Hamiltonian learning stroboscopic phase retrieval autocorrelation
u18  site:arxiv.org geodesic saturation quantum speed limit near saturation stability time energy uncertainty fidelity two point support certification 2026
u18  site:arxiv.org quantum speed limit time-energy self test geodesic coherent energy eigenstate subspaces minimal time orthogonalization bound
u19  site:arxiv.org quantum geodesics three times saturation triangle inequality two energy eigenvalues Hamiltonian stationary geodesic equality relative phases three points incommensurate times quantum evolution
u19  site:arxiv.org quantum fidelity triangle equality three nonorthogonal times survival probability stroboscopic certify balanced superposition two eigenstates geodesic path
u20  site:arxiv.org "characteristic functions" "inequality" covariance Krein positive definite function equality two variables probability two-point distribution torus
u20  positive definite functions Krein inequality equality characteristic function inequality f(x+y) f(x)f(y) covariance cosine equalities arccos subadditivity
u21  site:arxiv.org time energy three survival probabilities quantum speed limit saturation self-testing two energy levels stationary Hamiltonian three overlaps time evolution robust trust certification equality triangle bound
u21  site:arxiv.org prepare measure energy bound self testing two times survival probability generator Hamiltonian energy spectrum inference speed limit qubit self-testing overlap certification
u22  site:arxiv.org "two-level" certifying dimension temporal correlations oscillations single observable bound three times survival overlap quantum clocks time translation qubit dimension witness phase aliasing
u22  quantum information experimental saturation overlap inequalities three-state overlaps time evolutions Galvao Brod coherence witnesses geodesic equality
u23  "commuting linear maps" "matrix algebra" Brešar linear map f(x) commutes x scalar identity elementary proof full matrices
u23  site:arxiv.org commuting linear maps on matrix algebra center standard form linear maps [f(x),x] commuting trace Lie algebras Brešar theorem
u24  "energy observable" "commuting" "dynamics" unique "Hamiltonian" group generalized probabilistic theories conserved observable energy assignment Barnum linearity complex phase
u24  site:arxiv.org "energy" "linear" Hamiltonian conserved observable maps skew hermitian generators commuting linear maps Jordan dynamical correspondence quaternionic quantum dynamics energy observable assignment
~~~

## Follow-up checkpoint after the frozen run

At [0fb4130](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/0fb4130e279768e67af72a1043496b131164bbb6) the first protocol was fixed. Initial calculation then found 0.4375 return versus 0.390625 on the shortest-path constraint, an exact equal-spacing alias and a fast balanced orbit that satisfied the three-point angle equality. The latter exposes a weakness in treating angle addition alone as proof that the intervening orbit was shortest.

**Additional screen before broadening the claim.** [EPFL lecture 10, simultaneous approximation theorem, p. 8](https://www.epfl.ch/labs/disopt/wp-content/uploads/2018/09/Lecture10.pdf.pdf#page=8) and [Gupta & Short, Theorem 1](https://arxiv.org/pdf/2604.14995#page=2), public preprint with [related DOI](https://doi.org/10.1103/392k-bgpt), use simultaneous approximation for recurrence. Here reverse the roles of time and frequency. Hold a finite list of observation times fixed and vary one hidden frequency. The three-return screen was repeated for the speed test. I found no basis for claiming priority.

**Exploratory checks.** Require equality of the two observed angular speeds as well as triangle equality. Test the unexpected fast case again. Challenge any noise-stable converse without a bandwidth bound by splitting one occupied level into two, one displaced by an arbitrarily high common near-alias. Plot one failing case and the approach to hidden agreement. These tests were motivated by the first run. Preserve its output and distinguish this refinement from the primary comparison.


~~~text
u25  "simultaneous" "aliasing" irregular sampling Nyquist arbitrarily high frequencies Dirichlet nonuniform sinusoid finite sampling approximation spectral window Eyer Bartholdi
u25  site:arxiv.org quantum recurrence simultaneous Diophantine approximation finite frequencies quantum evolution Dirichlet recurrence time arbitrary irrational bounds
u26  site:arxiv.org certify geodesic shortest quantum dynamics three survival probabilities time ratio irrational alias phase wrapping sampling stationarity fidelity equality
u26  "geodesic" "times" quantum speed limit three points Mandelstam Tamm certifying equality survival probability two times speed unknown spectral bandwidth anti aliasing
u27  site:arxiv.org astronomy periodogram irrational times Nyquist frequency irregular sampling finite timestamps high frequencies phase aliasing Koen Vanderplas identification
u27  "Dirichlet" "simultaneous approximation" theorem pigeonhole frequencies torus returns quantitative recurrence lecture notes math
~~~
