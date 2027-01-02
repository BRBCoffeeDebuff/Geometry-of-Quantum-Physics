# 62N · Can every finite group of bits settle at finite total energy?

31 December 2026 UTC · [Source f8b9f3d8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f8b9f3d839de7bc1337ef7aca47f0994caf72e65) · [Plan](../RESEARCH_PLAN.md)

## Screen

Continue the [62M](stairs.md) hopping model on the half-line. Let the nonnegative bit costs be summable. Compare success on **each fixed finite group** with success of all separate devices obtained by keeping just a finite prefix of the costs. Look for a counterexample to the assertion that an unlimited number of positive-cost marks always prevents escape. Give an exact criterion for a remaining energy $w_i=c/i^2$, and test replacing infinitely many bits by a finite cut. An infinite collection of prepared bits is an additional resource.

* [Damanik and Killip, Theorem 1 and Eq. 1](https://arxiv.org/pdf/math-ph/0303001#page=1) supply the key implication for a discrete half-line with constant hopping. Spectrum contained in the free band implies purely absolutely continuous spectrum, including the edges. [Damanik and Teschl, Theorem 1](https://arxiv.org/pdf/math/0509110#page=2) already count the supercritical inverse-square bound states. [Keller, Pinchover and Pogorzelski, Theorem 1 and Lemma 0.3](https://arxiv.org/pdf/1612.05913#page=2) give a sharper discrete Hardy weight and ground-state representation. The critical coefficient itself is prior. These locations refer to arXiv texts. [62M](stairs-protocol.md) covers the spin and finite-well antecedents. Scope here is translating those results to record costs, limits of finite devices and a directly falsifiable finite check. No priority inferred.

## Design

Use the bit sector with finitely many flips relative to readiness. Compare finite-prefix thresholds by tridiagonal inertia and an independent zero-energy recurrence. Sample lengths $4$ to $2^{16}$, retaining the first failed finite length for $c=1/2,1,2$ if detected. Test $c=0.25,0.5,1,2$ with a long reflecting chain at times up to 80, holding out observation of the first eight bits at time 60. Refine the far wall separately from the number of bits being charged. Compare to a sparse exponential, target $10^{-8}$ at final size. Zero cost gives the free Bessel check. Do not use short-time escape to decide a spectral threshold.

For the four finite time-60 readings, use 10,000 fresh trials each. Count any missing mark in the first eight. Reject only beyond 0.030 with at most 0.005 total bias. Include a counterexample to interpreting finite total energy as a sufficient condition. Test thermal robustness conceptually before calling any such bits a reliable physical memory.

## Search log

~~~text
site:arxiv.org discrete Hardy inequality half line sharp 1/4 improved weight Keller Pinchover Pogorzelski ground state representation
site:arxiv.org discrete Schrodinger inverse square potentials supercritical negative eigenvalues Damanik Teschl half line spectrum
site:arxiv.org Jacobi half line trace class l1 coefficients absolutely continuous spectrum no embedded eigenvalues Jost Yafaev estimates
site:arxiv.org quantum spin chain infinite apparatus Coleman Hepp record finite energy coupling decaying costs measurement infinite volume semi infinite wave
site:arxiv.org Jacobi operator half line asymptotic eigenvectors Wigner Von Neumann summable perturbations no singular spectrum absolutely continuous transfer matrices 2026
site:arxiv.org discrete Hardy inequalities critical inverse square Jacobi threshold Schrödinger spectral phase transition 2026
site:arxiv.org "Analytic scattering theory" Jacobi trace class Yafaev half line "absolutely continuous"
site:arxiv.org "Jacobi" "summable" "absolutely continuous" (-2, 2) spectral measure sum power decaying diagonal trace class Denisov
site:arxiv.org discrete Schrödinger operators "no bound states" Damanik Killip absolutely continuous half-line free spectrum 2003
~~~
