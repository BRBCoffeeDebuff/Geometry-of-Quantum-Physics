# 66J · How little can escape on the launches that raised a mark?

31 December 2026 UTC · [Source 0776ea90](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0776ea90855c03b84155ec65b3d0b1f65f5661a5) · [Plan](../RESEARCH_PLAN.md)

## Screen

Take a stationary excitation with a known energy to frequency conversion and a fixed cost for a successful mark. Require orthogonality of the incident waveform under all distinct whole-step shifts. Compare with a finite set of shifts. Optimize both the unconditioned energy left outside the mark on successful launches and the incident mean across **all** launches. Test whether a small residual predicts the sign and magnitude of a material fringe on a coherent pair of inputs without resolving outgoing frequency on each test shot.

* [Margolus and Levitin §2.2, Eqs. (14)–(17)](https://arxiv.org/pdf/quant-ph/9710043#page=6), [Margolus, Propositions 4–7](https://arxiv.org/pdf/2111.00297#page=4), preprint, and [58G](../OpticalStates/sixdelays-proof.md) address the clock cost before filtering. [Hörnedal and Sönnerborn, Eq. (4)](https://arxiv.org/pdf/2301.10063#page=1), [published](https://doi.org/10.1103/PhysRevResearch.5.043234), sharpen speed limits for one specified fidelity. The successful subensemble need not have zero overlap. [65L](timeleft.md) assumes a real translating timestamp. No timestamp reading is required here.
* Use the [root-Nyquist periodization criterion and sources from 47T](../OpticalStates/foldedruler-protocol.md), the [Lieb–Loss threshold principle in 66I](redexit-protocol.md) and ordinary Fourier estimates. For finitely many moments compare [Carneiro, Theorem 1](https://arxiv.org/pdf/0809.4049#page=3), [JAT](https://doi.org/10.1016/j.jat.2008.03.007). We do not assume that any number of verified lags automatically gives a uniform circle.
* The remaining comparison connects a **successful exit energy budget** to a **fringe read from the final mark**. Followed clock, postselection and pulse design literature through the cited later work. Access to search results and open versions is incomplete. No priority claim.

## Design before numerical evaluation

Use energy units $2\pi A/\tau$, with $\tau$ the delay step and $A$ the independently given conversion of angular frequency to energy. Set the gap to 2.25 and the activation probability to .60. Compare a unit band starting at the gap with acceptance of its low 60%, a small exchange at the edge, uniform .60 acceptance and deliberately raised frequencies with unchanged delay phases. Check a spectrum with only finitely many orthogonal shifts. Optimize independently on meshes by linear programming with both objectives, test other gaps and success probabilities and scan phase patterns. Require stationary energy accounting and mesh-aligned optima to $10^{-8}$. Include a different mesh alignment and report its effect.

For a verified full clock and $p=.60$ test a claimed unconditioned successful residual at most .19. Use the two opposite coherent phases aligned to the middle of the proposed low band. Score every valid material success, all else zero, 10,000 independent triggers per phase, seed 66010. Reject the premises for a signed difference below .40 with total adverse bias .025 in that difference, including calibration of $p$, the phase law and input orthogonality. Only the uniform acceptance setting is the predeclared alternative for power. This tests an ideal response class. Address independently whether its extremizers are causal finite devices.

## Search log

~~~text
site:arxiv.org Margolus Levitin distinct states orthogonal translations average energy arbitrary number regularly spaced times bandwidth time quantum clock optimal spectrum
site:arxiv.org postselection success probability energy time fidelity speed limit quantum state filtering minimum energy probability uniform spectrum
site:arxiv.org mean energy first Fourier coefficient optimal Margolus Levitin quantum speed limit fixed overlap phase geometric mean energy arbitrary fidelity
site:arxiv.org conditional energy cost optical frequency conversion probability heralded photon delay quantum clock orthogonal shifts positive spectrum
site:arxiv.org classical communication photon clock energy time orthogonal regular sequence time translations probability phase spectrum uniform density Fourier
periodic extremal trigonometric polynomial one-sided approximation sawtooth truncated ramp min function piecewise linear Bernoulli polynomial Vaaler
site:arxiv.org optimal trigonometric minorant truncated power one sided extremal approximation periodic piecewise linear sawtooth interval Vaaler Beurling Carneiro
site:arxiv.org "Margolus" "orthogonal" bounded spectrum probability energy filter delay distinguishable states ensemble success postselection quantum clock partially successful
site:arxiv.org Toeplitz matrix truncated moments upper bound mass arc periodic extremal measure equidistant uniform unit circle trigonometric quadrature
site:arxiv.org "Nyquist" pulse shaping even translates orthogonal uniform folded spectrum minimum bandwidth sinc theorem
site:arxiv.org postselection quantum state distinguishability optimal filters maximal energy residual probabilistic time translation quantum clock bound
site:arxiv.org periodic sawtooth minorant degree Vaaler Carneiro Bernoulli polynomial sharp periodic trigonometric approximation
"Nyquist" pulse periodization zero intersymbol interference spectrum criterion orthogonal shifts sinc text exact theorem site:edu
site:arxiv.org minimal energy equidistant mutually orthogonal states finite sequence Margolus Levitin 2025 2026 comparison distinct evolutions
site:arxiv.org "bathtub principle" quantitative stability Lipschitz moment deficit Fourier coefficient concentration inequality
site:arxiv.org "orthogonal" Nyquist spectrum minimum energy shift invariant detector frequency filtering clock time conversion energy threshold charge efficiency
site:arxiv.org "quantum clock" energy quantum speed limit probabilistic transformation postselection translation covariance output frequency asymmetry successful transformation
~~~
