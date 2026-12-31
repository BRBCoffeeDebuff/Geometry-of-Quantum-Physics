# 36X · Does randomized preparation close the device argument?

29 December 2026 UTC · [Source 8844c65](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8844c65442ba1d1f3df69cbe91b84572c99b2188) · [Dense preparations](prepare-proof.md) · [Earlier device argument](device-proof.md)

Use positive common transmission. A device can act on the available states and on the available joint states with a spectator. Assume its full branch outputs are observable within the same optical model. Let independent randomized recipes with equal scans produce equal flagged output scans. If recipes include countable choices of finite average signal occupation, does this force a continuous completely positive instrument without an extra continuity or exact projector assumption? Explicitly distinguish average delivered signal energy and preparation cost.

## Prior and what differs

* The core Banach argument is standard. [Functional Analysis lecture, Theorem 2.20, p. 4](https://www.math.uh.edu/~bgb/Courses/Math7321S17/Math7321-20170126.pdf#page=4) realizes any separable Banach space as an isometric quotient of the space of absolutely summable sequences via a dense ball. Credit this proof, including iterative correction of residuals. Ask whether its signed expansion can be tested with normalized optical mixtures on the actual approximate domain. [Trace contractivity, Theorem II.1](https://arxiv.org/pdf/math-ph/0601063#page=2) gives the standard finite-dimensional result for positive trace-preserving maps. [Extending quantum operations, Theorems 1–2](https://arxiv.org/abs/1205.0641) addresses extension from subspaces. [Energy-constrained channel norms](https://arxiv.org/abs/1706.00361) address finite-energy channel comparisons.
* [Wilson and Ormrod, Theorem 2](https://arxiv.org/pdf/2305.20063#page=11) recover channels from local applicability in mixed quantum theory. [36B references](device-protocol.md) also discuss linearity, signalling, conditional tests and extensions. Credit the local channel conclusion. Here the state sets are only dense, outputs include all flags, and the device may initially be nonlinear even on its domain. The immediate concern is whether a countable-mixture assumption entails the missing continuity. [Countably additive effect theories](https://arxiv.org/abs/2003.10245) and [state-effect duality](https://arxiv.org/abs/1901.10116) give related abstract frameworks.
* Searched signed series, positive cones, extension from dense domains, operational countable mixing, locality, trace norms, energy constraints and later work. Access varies from full text to indexed abstracts. No priority claim. Do not infer an infinite-resource assumption from the mere ability to perform each finite experiment.

## Frozen comparisons

1. Try summable signed representations with masses near the trace norm. Try weighting by $I+\epsilon N$ with $N$ total occupation and then sending $\epsilon$ to zero. Check the actual 36W preparation argument in the stronger norm. Require product behavior for a device used locally with a spectator. Test residual issues about arbitrary joint inputs, classical flags, compatibility, zero-probability branches and infinite energies.
2. Try to break the conclusion using only finite mixtures on a dense domain. Use a diagonal thermal tail, countable decomposition and an artificial high cost for rare labels to inspect precisely which mixture promise matters. Compare matrix decompositions with an independent distance calculation. Include an entangled control for positivity, a truncation study and held-out complex cases. Absolute computational target $10^{-8}$.
3. Primary: compare the difference of unconditional quiet frequencies for input waves at $\pm .25$ in the pre-loss frame, measured transmission .5, target amplitude gain 3 along the real input direction. Probe at the expected negative output, amplitude $-.75$ before the fixed loss. Compare the universal contractive ceiling with a source told which coherent wave to output. Use midpoint between ceiling and label prediction, equal fixed samples, adverse bias .002 per arm, .01 directional risk. Include all failures. Also compute the ordinary unitary stretch prediction. No fundamental discrepancy is presumed.

## Search ledger

~~~text
n8966  Banach space separable quotient l1 norm one dense unit sphere elementary iterative proof greedy summable representation theorem quotient of ell1 metric surjection
n8967  quantum channels reconstruction dense subset operational convex mixtures countably affine maps extend continuity trace class infinite dimension trace distance data processing positivity extension
n8968  sigma convexity countable mixtures effect modules generalized probabilistic theories countably affine maps quantum states density matrices norm completions Banach spaces convex structure operational state completion
n8969  dynamics must be linear mixtures arbitrary states infinite dimension real probability preserving affine map continuity operational quantum mechanics locality complete positivity instrument theorem
n8970  completely positive quantum operations local applicability Wilson Ormrod local maps no signalling convex mixtures preparation noncontextuality infinite dimensional density states channel reconstruction
n8971  quantum information channels extension densely defined positive trace preserving operation on restricted domain continuity linearity correlated systems assignment maps trace distance compatibility domain
n8972  Banach Mazur theorem separable Banach space isometric quotient l1 sequence unit ball dense greedy proof theorem notes Banach space
n8973  site:arxiv.org separable Banach isometric quotient ell1 unit ball dense sequence operator proof every metric surjection
n8974  site:arxiv.org quantum theory dynamics linear maps local applicability Wilson Ormrod complete positivity ancillas probabilistic preparations
n8975  site:arxiv.org operational framework Banach base norm spaces embedding countable convex mixtures general probabilistic states effect algebras affine map extension
n8976  site:arxiv.org quantum channel extension compatibility domain positive maps trace distance contraction subspace positivity completely positive assignment map Hermitian operators trace norm
n8977  site:arxiv.org sigma affine countably convex space quantum state density operators barycentre trace class bounded linear functionals countable mixtures
n8978  finite energy constraint weighted trace class Banach space density approximation channels Shirokov weighted trace norm physical states stability Liouville quantum states Sobolev norms
n8979  countably affine convex sets Banach base norm density extension positive maps preserving countable convex combinations continuity ordered vector spaces quantum
n8980  trace-norm contractivity finite mean energy constraint positivity affine maps dense domains noncontinuous finite rank quantum channels compatibility domain joint operation arbitrary product states linear span
n8981  quantum operation unitary evolution pure state dynamics positivity tensor product state tomography local applications noncontextuality trace linear extension continuous infinite-dimensional channels countably mixtures counterexamples
~~~
