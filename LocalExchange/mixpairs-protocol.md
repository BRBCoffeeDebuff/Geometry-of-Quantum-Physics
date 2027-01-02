# 86V · Can a finite menu of two-mode transformations reach all the information in a multimode wave?

2 January 2027 UTC · [Source 573ba767](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/573ba767813f001dc87c45e4188b0566e47303e7) · [Plan](../RESEARCH_PLAN.md)

## Prior results and proposed comparison

The [two-mode escape](keepthephase.md) carries information between jointly rotated pulses. Take one uniform complex unit vector of $m$ components. In B choose a uniform unordered pair and privately apply one of the six commands from [86U](keepthephase.md) to that pair alone, leaving the rest unchanged. Test whether every zero-mean square-integrable response contracts at a dimension-dependent rate. Include arbitrary scalar phase per pair and command, the actual integer number of elements and a disconnected control.

* [Caputo, §2.2, Eqs. (2.6–7)](https://arxiv.org/pdf/0807.3415#page=6), [ALEA 4](https://alea.math.cnrs.fr/articles/v4/04-10.pdf), proves the spectral gap for uniform pair redistribution at fixed total nonnegative energy. Use this result with a conversion of rates. [Sasada](https://arxiv.org/abs/1308.5096), manuscript, compares lattice and complete collisions. [Caputo, Quattropani & Sau, pp. 2–3 and Thm. 1.2](https://arxiv.org/pdf/2609.10450#page=3), indexed preprint, revisit exchange models on graphs. Distinguish the observed phases from the conserved-energy simplex.
* [Bourgain & Gamburd, Theorem 1](https://arxiv.org/pdf/1108.6264#page=2), manuscript, establish a gap in the dense algebraic special unitary setting. Here the step need not be symmetric or special unitary, and a numerical constant is needed. [Random unitary circuits with constant spectral gap, p. 4](https://arxiv.org/pdf/2607.20919#page=4), indexed preprint, discusses links to Kac walks in a different gate geometry. Search included optical mixing, two-mode embeddings and later developments. Partial coverage. Credit the known spectral and collision theorems, no priority claim.

## Registered checks

Compare ideal continuous uniform pair redistribution and the discrete optical operations. Include a test of the slow quadratic energy observable and a separate phase observable. Primary $m=4$, 12 independent choices, balanced split with .95 efficiency. Hold out 3, 8 and 16 modes, one disconnected partition, the same command in two blocks, and an unseen spectator. Use the [86U](keepthephase-protocol.md) count model and rule, allowing .005 total variation on the **whole** command sequence and .001 bias per measured field. Primary 60,000 independent gates, .01 family level, report sufficient size. Include limits on loss per component. Seed 8622, algebra tolerance $10^{-9}$. Use independent matrix integration on polynomial observables and direct gate simulation.

## Search log

~~~text
site:arxiv.org Kac walk spectral gap complex sphere pair redistribution uniform simplex Dirichlet 1 hidden angles complex coordinates two site gap complete graph
site:arxiv.org spectral gap Kac collision process Dirichlet simplex uniform redistribution KMP complete graph spectral gap Caputo Sasada
site:arxiv.org random unitary walk random two coordinates SU2 spectral gap complex sphere Kac L2 relaxation Pauli
site:arxiv.org "complex sphere" Kac model spectral gap SU(n) symmetric random pair unitary two modes
site:arxiv.org "spectral gap" "energy exchange" KMP model mean field simplex uniform complete graph exact lower bound Dirichlet
site:arxiv.org 2-qudit gates SU(2) spectral gap SU(N) Kac walk finite set LPS random Givens rotations angle Kac
site:arxiv.org photonic random circuits mixing of uniform random complex amplitudes two-mode interferometer random beam splitter Kac mixing sphere optical
site:arxiv.org Kac process spectral gap block rotations Correlation Kac "Caputo" Dirichlet multidimensional velocities pair
site:arxiv.org "Kac's walk" spectral gap random unitary sphere 2x2 SU(2) Haar random optical interferometer complex two-level
site:arxiv.org "constructing" unitary group SU(d) spectral gap SU(2) averaging embedded rotations random walk Bourgain generators coordinates
"On the spectral gap of the Kac walk and other binary collision processes" DOI Caputo complete graph
site:arxiv.org uniform random walks complex sphere Hecke rotations SU(n) embedded two qubit Bourgain spectral gap quantum optics Haar
site:arxiv.org "SU(d)" "SU(2)" random walk embeddings spectral gap Bourgain SU(d) rotations adjacent subgroups Hecke Haar
site:arxiv.org Kac random walk SU(n) spectral gap Kac's walk random complex two-level subgroup quantum optics random phase shifters
site:arxiv.org uniform complex sphere Dirichlet random unitary gates two coordinates "Kac" laminar photonic quantum circuits approximate unitary designs
site:arxiv.org complete graph energy conservative exchange models "spectral gap" binary collision Kac gamma eigenfunction spatially uniform weights
~~~
