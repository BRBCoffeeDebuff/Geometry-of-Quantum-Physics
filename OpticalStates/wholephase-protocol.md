# 49D · How much phase survives a single arrow description of every receiver?

30 December 2026 UTC · [Source 22cce5d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/22cce5dedbb385a97fb91b3b0a18c5ae2e2b2808) · [Plan](../RESEARCH_PLAN.md)

## Prior results

* [Karimipour and Rezakhani, Eq. 18 and separability discussion](https://arxiv.org/pdf/quant-ph/0208080#page=3), [published](https://doi.org/10.1103/PhysRevA.66.052111), already give the two-output separable equatorial optimum. [49C references](phaseprice-protocol.md) include unconstrained cloning, pairwise tests and a recent SDP calculation. [Bruß and Macchiavello](https://doi.org/10.1023/A%3A1026061117305) study correlations in quantum cloning. [Chiribella and D'Ariano, Theorem 1](https://arxiv.org/pdf/quant-ph/0608007#page=3), [published](https://doi.org/10.1103/PhysRevLett.97.250503), and [superbroadcasting and classical information](https://doi.org/10.1103/PhysRevA.75.012315) compare distributing information to many users with estimation. The finite all-receiver constraint is stronger than analyzing a fixed small subset in that limit.
* [Bartlett, Rudolph and Spekkens, Eqs. 5.62–5.65](https://arxiv.org/pdf/quant-ph/0610030#page=35), [published review](https://doi.org/10.1103/RevModPhys.79.555), give the half-sine and path eigenvalue in phase reference transfer. [Berenstein and Hulsey, Eq. 3.6](https://arxiv.org/pdf/2109.06251#page=10), [published](https://doi.org/10.1088/1751-8121/ac7118), discuss classical trigonometric moment positivity. [Earlier minimum](from-a-push-to-a-count.md) is over temporal amplitudes. A common matrix alone is no physical identification.
* Residual comparison after an indexed search including selected backward and forward connections. Does one unknown phase qubit admit a finite sharp contrast when the **whole** record must fit independent planar responses, and can it be reached with fully separable quantum outputs? Credit the separate mathematical and physical ingredients as prior. No priority assertion.

## Frozen assumptions and checks

Use one copy of an equatorial qubit, no leaked source label, a deterministic channel to $n$ qubits and ideal equatorial measurements. Maximize the matched mean sign averaged over receivers and a uniform phase grid of at least $n+2$ settings. The arrow law may be different for each input but must work jointly for the receivers, independent of the measurement choice. Compare against the simple classical record, the unrestricted quantum optimum and [the pair-only optimum](phaseprice.md). Test whether a common dial suffices. Try removing the quantum assumption using only the input mixture identities of observed probabilities. Analyze the need for a common hidden mixture map.

Check positivity, normalization, joint measurement probabilities and channel validity independently. Use direct complex matrices in the small cases and a separate optimization of finite phase weights. Test $n=1$ through 7, larger sizes including 11, 19, 32 and angles outside the design. Include independent dials, a common dial, a deliberately too small grid, and a nonphysical bound violation. Refine angular grids. Require $10^{-8}$ agreement on exact grids. Seed 4904.

One comparison uses three outputs against an unrestricted cloner at .90 detection efficiency, .005 bias per mean and .01 one-sided risk. Compare with the pair-only test and account for their overlap. Retain all launches. No physical measurements.

## Queries

~~~text
1 optimal cloning quantum phase covariant qubit fully separable outputs 1 to M 1/(2cos) product cloning phase randomized finite
2 site:arxiv.org optimal cloning phase covariant without entanglement fully separable clones M qubits cosine symmetric outputs equatorial finite estimation
3 site:arxiv.org symmetric qubits equatorial fully separable Toeplitz matrix Dicke state Phase covariance moment decomposition coherent states cloning cos
4 site:arxiv.org finite extendibility phase qubit broadcasting positive map equatorial spin clone bound cos pi N 2 phase-covariant positivity optimal transformation entanglement
5 site:arxiv.org 'separable outputs' phase cloning product copies entanglement-free quantum cloning measure-and-prepare finite qubit equatorial
6 site:arxiv.org phase estimation fidelity cosine pi N+2 bound Berry Wiseman sine state phase reference Toeplitz
7 site:arxiv.org qubit cloning fully separable states outputs cloning entanglement between clones broadcasting 2026 phase covariant cloning economical qubit finite
8 site:arxiv.org separable permutationally invariant qubit moments truncated trigonometric moment matrix symmetric states diagonal Dicke positive Toeplitz
9 site:arxiv.org quantum channels fully separable outputs symmetric broadcasting measure prepare map channel compatibility classical information emitted many receivers cloning entanglement correlations
10 site:arxiv.org entanglement of clones Werner universal cloning output separable state finite phase estimation information distribution independent clones hidden variables finite broadcasting
11 site:arxiv.org symmetric multiaffine polynomial disk coincident Grace Walsh Szego product complex numbers elementary symmetric means Toeplitz positive moment sequences
12 "phase-covariant" cloning separable outputs "cos" M+2 optimal qubits clones phase decorrelated 2026 visibility Werner
13 site:arxiv.org 2026 2025 'separable clones' equatorial qubits 'cloning' N output clones correlations finite phase covariant cloner entanglement structure
14 site:arxiv.org generalized probabilistic theories broadcasting disk N extendibility qubit minimal tensor product cloning phase covariant cos Werner GPT
15 site:arxiv.org entanglement annihilating channels broadcasting phase quantum locally correlated copies separable symmetric state multiparticle channel cloning maximal coherent fraction
16 site:arxiv.org Caratheodory Fejer trigonometric moment Toeplitz matrices tridiagonal maximum cosine 1/2cos extremal positive extension
17 "separable" "phase-covariant" cloning multiple M N state estimation entanglement between clones finite disentangled cloning fidelity outputs "equatorial" optimal copies
18 site:arxiv.org 'sine state' optimal phase estimation |N+2 cosine pi canonical Berry Wiseman 2001 phase measurement resource sine state 2026
19 site:arxiv.org entanglement breaking separable outputs 'broadcasting' 'cloning' quantum channel classical records covariant states copies measure preparation set of states Schmid 2026
~~~
