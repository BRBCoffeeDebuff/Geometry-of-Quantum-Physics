# 36L · Is two-symbol calibration enough to force a quantum state?

29 December 2026 UTC · [Source ac55557](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac555575a488cf95cbbb44cbdade8fbe9725f36f) · [Remaining positivity gap](parity.md)

## Smallest claim and screen

Start with a normalized ordinary probability measure for a complex reference reading in finitely many modes. Independent inputs give product readings. Lossless linear mixers rotate them by the calibrated complex unitary. Test local blank and first-mark responses and their products, at adjustable displacements. In units with measure $d^{2D}z/\pi^D$, a blank has density response $Q$ and a first mark replaces it by $(1+\partial_z\partial_{\bar z})Q$ in that mode. Require only the indicated joint events. Can nonnegative probabilities force the reading to come from a positive unit-trace quantum state? Avoid a Gram, parity-to-probability, exponential-tail or analytic-state assumption. Test whether a single first-mark **source type** plus vacuum and waves suffices in several modes. One mode first.

* **Substantial direct prior.** Van Herstraeten and Chabaud, [Differential hierarchy of the Husimi representation, preprint (2026), Eq. 7, Theorem 3 and Appendix E](https://arxiv.org/pdf/2609.29388#page=3) characterize valid *one-mode* Husimi functions through reality, normalization, a jointly entire Bargmann extension and nonnegative differential Fock minors at all displacements. Treat the reconstruction, derivative formulas and positivity characterization as prior. Their determinant conditions are economical. Our proposed circuit inequalities are stronger local data of a different physical kind. Seek to generate them using two accessible outcomes, including arbitrary mode number and nonsmooth initial data.
* [36A sources](rays-protocol.md), especially [Aralov et al., PRX Quantum (2026), preprint Lemma 1 and Theorem 1](https://arxiv.org/pdf/2507.19397#page=4) establish the essential multimode polynomial identity. [Earlier test](rays-proof.md#step-2--an-optical-test-for-a-polynomial) used an available count input of arbitrarily high order and a Hilbert–Schmidt representation. Try to replace it by repeated independent copies of the same first-mark reference. A polynomial representation in one variable is already known.
* [36K literature](parity-protocol.md) covers parity, phase-space inversion and heterodyne precision. [Coherent process derivatives, Eq. 12](https://arxiv.org/pdf/1009.3307#page=5) and [infinite-order polyharmonic functions](https://arxiv.org/abs/1207.5262) give context for the regularity question. Consider Gaussian smoothing of the reading and a limit by tightness. Screened optical tomography, analytic positivity, Laplacian iterates, quantum Bochner criteria and device synthesis. Some results were accessible only by abstracts or index. No claim of novelty.

## Locked comparisons

1. State the displacement rule in integrated form so it makes sense even for an initial measure. Derive the conventional coherent and quantum predictions. Try random shifts of arbitrarily small width before any derivative calculation. Identify every condition needed to take the limit. Test which probabilities or physical quantities are left undetermined.
2. Try a counterexample with signed coefficients $(.50,.25,-.01,.26)$. Check displaced local tests over their full domain, then split with vacuum and demand two first marks. Compare independent derivative and creation-operator calculations. Test a narrow noisy screen, high-order suppression, a complex reference, a deliberately wrong sign, and multiple auxiliary inputs. Target $10^{-8}$ absolute on converged tests. Compare with [36A](rays.md), including the price of a missing high-occupation source.
3. Primary comparison is an equal mixture or a coherent plus superposition of zero and two in one signal, an ordinary independent wave reference at real amplitude one and a balanced mixer reading one in each output. Keep all launches. Midpoint, .002 adverse probability bias per point and .01 directional risk. Additional phases and variants are diagnostic. No measured data.


## Search ledger

~~~text
n8717  operational quantum optics reconstruction Born rule from heterodyne data Husimi Q local positivity derivatives coherent states density matrix via beam splitter tomography
n8718  characterization Husimi Q functions positivity derivatives density matrix Wirtinger coherent state reconstruction quantum Bochner KLM necessary sufficient criterion Fock state
n8719  optical synthesis arbitrary multimode core states single photon detectors coherent states heralded passive networks derivatives Aralov reverse projections
n8720  quantum optical operational reconstruction quantum state positivity single photon Fock test vacuum heterodyne beam splitters Gaussian bosonic generalized probabilistic theories
n8721  analyticity positive definite derivatives jets matrix smooth mixed derivatives complex kernel positivity Bernstein absolute monotonicity smooth plurisubharmonic approximation
n8722  site:arxiv.org Husimi Q function Fock basis derivative at origin density matrix elements Wirtinger derivatives coherent state reconstruction optical tomography criterion positivity
n8723  density matrix from Husimi Q function derivatives Fock matrix elements derivative origin Mehta Sudarshan phase space analytic inversion probability reconstruction
n8724  analyticity functions iterated positive Laplacians smooth absolutely monotone polyharmonic Bernstein inequalities Pizzetti formula analytic positive Laplacian derivatives
n8725  site:arxiv.org arbitrary multimode quantum state synthesis core coherent single photon photon subtraction Aralov theorem preparation
n8726  necessary sufficient Husimi distribution quantum function Wigner positivity KLM condition quantum Bochner existence quantum state optical tomography Husimi Q
n8727  "Differential hierarchy of the Husimi representation" 2609.29388 positivity hierarchy Fock theorem Bargmann analytic matrix derivative references
n8728  positive iterates Laplacian real analytic theorem absolutely subharmonic function all powers Laplacian Pizzetti analytic functions positive polyharmonic type
n8729  analyticity smooth function all powers of Laplacian positive theorem Bernstein Boas absolute monotonicity harmonic functions
n8730  Husimi Q functions characterization density operators positivity optical theorem local analytic 2026 "Bargmann-entire" phase space quantum state
n8731  quantum optics reconstruction finite optical projections passive Nelson vacuum on off detector weak field single photon projector overlap arbitrary state resources Fock projection
n8732  "Husimi" "differential hierarchy" optical states extension positivity existence analyticity multimode Van Herstraeten Chabaud quantum characterization
n8733  site:arxiv.org polyharmonic functions infinite order type zero Kounchev Render Laplacian analyticity Taylor expansion Pizzetti
n8734  site:arxiv.org real analytic iterates Laplacian positive all k  Bernstein theorem Pizzetti formula convergence spherical means
n8735  site:arxiv.org derivative of Q function displaced photon number distribution differential hierarchy Husimi overlap first order derivatives photon number tomography
~~~
