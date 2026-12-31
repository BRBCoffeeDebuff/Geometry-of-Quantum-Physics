# 37A · Which measurements force preservation of oriented area?

29 December 2026 UTC · [Source db5032d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/db5032db1d84bb083f4920f36465ec904f9ae2ff) · [Earlier assumption](multi-proof.md)

## Claim to break

Drop the symplectic input in 36Z. Let a centered repeatable device and a physical inverse transport all displacements by real invertible matrices $M,M^{-1}$, on the available scans only. Keep the same substitution, reference and passive phase laws. Does any change in the blank scan force area preservation? Can we distinguish orientation with an untouched blank reference? Examine the stronger absolute-area question for a signal outside all ordinary mixtures of coherent waves. Try arbitrary invertible relabeling of ordinary waves as the null case. Require a proof without assuming all optical states are accessible, complete positivity or a microscopic dilation.

## Closest results

* [Dias, de Gosson and Prata, 1307.8185, Theorem 1](https://arxiv.org/pdf/1307.8185#page=5) gives maximal symplectic and antisymplectic covariance of the full Wigner class. [De Palma et al., 1502.01870, Theorems III.1 and IV.1](https://arxiv.org/pdf/1502.01870#page=16) classify Gaussian-preserving maps including dilation and transposition. [Ivan, Sabapathy and Simon, 1705.07044, Theorem 1 and Fig. 2](https://arxiv.org/pdf/1705.07044#page=4) give positivity regions for scaling on the full state space. Here only a restricted collection of scan probabilities is supplied, and inverse devices need only work on that collection. We do not assume a Wigner transform or access to all Gaussian probes.
* [Bartlett, Rudolph and Spekkens, 1111.5057, p. 19, ontic supervenience](https://arxiv.org/pdf/1111.5057#page=19) requires a symplectic realization and discusses momentum reversal. [Cerf and Iblisdir, quant-ph/0012020, Eqs. 2–4](https://arxiv.org/pdf/quant-ph/0012020#page=2) give the EPR contradiction and noise bound for phase conjugation. [Simon, quant-ph/9909044, Eq. 19 and theorem](https://arxiv.org/pdf/quant-ph/9909044#page=4) treats partial transposition of Gaussian pairs. [Ivan et al., quant-ph/0603255, Theorems 1–2](https://arxiv.org/pdf/quant-ph/0603255#page=4) use a beam splitter for nonclassical number statistics. Credit the orientation obstruction and beam splitter idea to these predecessors. Test the contradiction with a finite quiet rate.
* Also compare the [36Z references](multi-protocol.md) on Gaussian inverses. Search results include preprint texts and indexed snippets. I found no equivalent argument starting solely from inverses on available displaced quiet scans with a changed blank. No priority claim.

## Comparisons before computation

1. Form scalar magnification loops from a real matrix and rotated versions. Compare noiseless amplification of ordinary wave labels, squeezing, pure magnification, orientation reversal, and a non-diagonal example. Test a classical mixture and an input with a negative deconvolution. Hold out gains 1.3 and 3. Compare analytic singular values to stepwise scan matrices and real reference settings, with absolute tolerance $10^{-9}$ after refinement.
2. Mix one squeezed input of gain 2 and one blank on a balanced splitter. Reverse just the sine coordinate in one output and recombine. Set common transmission .5. Compare perfect conjugation, minimum-noise Gaussian conjugation before readout loss, and a passive bypass. Check against an independent integration or a distinct state representation. The primary physical comparison uses only the two admissible latter controls, counting silence on the recombined arm inheriting the squeezed coordinate. Use a midpoint decision with .003 absolute systematic allowance in each predicted probability and directional risk .01. Simulate no fitted rates. Include gain and loss limits, and repeat on an ordinary input. All other comparisons are diagnostic. Perfect reversal, if already algebraically impossible, is not an experimental null.
3. Try removing the reference and removing the changed-blank condition separately. Track what can be proved with restricted preparations, what costs a phase that can be varied, and when a quantum comparator has assumed the conclusion.

## Search ledger

~~~text
n9020  classification reversible Gaussian quantum maps affine Gaussian to Gaussian dilatations transposition symplectic transformation positive maps quantum covariance Husimi distributions De Palma
n9021  Wigner theorem Gaussian symmetries preserve Gaussian states pure phase space symplectic anti-symplectic maps canonical commutation relations Narcowich Wigner symplectic character rigidity
n9022  restricted domain reversible displacement covariant channels phase conjugation phase space dilation single mode nonclassicality noise amplification gaussian scan Husimi detector operational transformation generalized probabilistic theories
n9023  quantum optics reversible linear amplifiers positive maps universal phase conjugation impossibility adding noise linear phase preserving amplifiers ancilla squeezed states determinant
n9024  classical optics symplectic form from conservation of phase space etendue brightness theorem optical uncertainty phase conjugation Gaussian states map symplectic from measurement tomography
n9025  site:arxiv.org Gaussian to Gaussian superoperators dilation scaling transposition symplectic preservation covariance De Palma positive maps
n9026  site:arxiv.org Gaussian symmetries automorphisms transition probabilities symplectic antisymplectic Wigner functions phase space maximal covariance Dias de Gosson operators
n9027  site:arxiv.org infinite dimensional gaussian dilatation scaling quantum nonpositive maps amplifiers non Gaussian channels scaling number states Filippov transposition phase space
n9028  site:arxiv.org phase conjugation entangled partial transpose covariance Simon two mode squeezed thermal losses nonpositivity squeezing EPR states necessary separability
n9029  site:arxiv.org phase conjugation perfect unknown coherent states limitation approximate conjugation noiseless amplification universal symplectic preservation Gaussian phase space displacement maps
n9030  site:arxiv.org reversible classical optical phase space covariance displacement representation unrestricted reversible Markovian Husimi inference restricted subsets Gaussian Wigner functions isotropic scaling no noise single mode
n9031  site:arxiv.org operational derivation preservation symplectic geometry phase space reversible Gaussian transformation Spekkens quadrature epistemic restriction toy model Gaussian joint reference positivity
n9032  site:arxiv.org Gaussian scaling phase conjugation positive not completely positive restricted domains Gaussian Hamiltonian systems pulse operation infinite entropy amplifier attenuation classicality phase space dilation reversible transformations
n9033  site:arxiv.org beam splitter single mode any nonclassical state NPT nonclassicality P function thermal vacuum nonpositive partial transpose any single mode state rigorous characteristic function theorem
n9034  site:arxiv.org splitting nonclassical states non-positive partial transpose beam splitter vacuum arbitrary state Bochner characteristic function operator proof partial transpose Ivan Richter Vogel
n9035  site:arxiv.org classicality maximal amplification noiseless deterministic P scaling phase space dilation positivity amplification arbitrarily Q function P nonclassicality depth ideal amplification
n9036  single mode nonclassicality NPT entanglement vacuum beamsplitter nonclassical light states positive partial transpose criterion general positive P nonclassical states entanglement generation
n9037  glauber sudarshan P function partial transpose nonclassical beam splitter negative partial transpose all states entanglement potential NPT unbounded moments full theorem
n9038  classicality phase space scaling quasiprobabilities Filippov complete positivity amplification quasiprobability scaling maps thermal nonclassicality range
~~~
