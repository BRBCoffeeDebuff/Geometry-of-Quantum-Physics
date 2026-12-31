# 40H · How much precision makes the reserve visible?

29 December 2026 UTC · [Source b293fc6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b293fc6092bdd0da289764525303699149909940) · [Exact channel](anglecost-proof.md)

## Claim to screen

Fix the random-angle displacement on vacuum and one photon, the independent nonnegative integer supply and free neutral memory from 40G. Let $t$ be the mean photon gain of the ideal channel. How small can the mean starting supply be if the worst output trace distance, including a reference, is at most $\epsilon$? Seek the transition between the exact jump and the zero-cost approximation when both $t$ and $\epsilon$ vanish. A finite lower bound must use quantities an observer can estimate.

## Nearest results

* [40G §§2–4](anglecost-proof.md) gives the exact rank-one constraint, a jump at zero and an approximation by the identity at fixed tolerance. [Janzing, Theorems 1–2](https://arxiv.org/pdf/quant-ph/0407144#page=10) and [Lostaglio et al., §II B](https://arxiv.org/pdf/1410.4572#page=3) separate energy transfers and coherence modes. [Limitations on Joint Coherence Transfer, Theorem 5, Eq. (A15)](https://arxiv.org/pdf/2608.11872#page=12) uses the inner products of transition amplitudes, with equality for parallel vectors. These are prior tools. We need a stability bound with a **priced probability of a nonempty supply**, including departures from the target probabilities.
* [Kretschmann, Schlingemann and Werner, Theorem 1, Eq. (18)](https://arxiv.org/pdf/quant-ph/0605009#page=6) bound channel distance by dilation distance and its square for finite dimensions. [Exact requirements for battery-assisted qubit gates, pp. 2–3](https://arxiv.org/pdf/2506.11855#page=2) optimize infidelity for nonconserving unitary gates. [40F's battery review](reserve-protocol.md) covers displacement gates. The phase average here is a nonunitary covariant channel with unrestricted output, and the error is half the diamond norm on the two-state input space.
* [Noisy spreading channels, discussion on p. 6](https://arxiv.org/pdf/2208.09386#page=6) and [Fock probes](https://arxiv.org/abs/2006.09976) address sensitivity to displacement or random directions. Estimating a force and implementing the entire noisy channel differ. [40G](anglecost-protocol.md) follows the earlier coherence cost results into approaches based on channel resources. Rechecked the newer joint-transfer conditions against the earlier symmetry decomposition, gate costs and noise metrology. Public manuscripts and some abstracts only. Incomplete citation coverage, no claim of priority.

## Comparison before computing

Use quantum trace distance on all input-reference states. A change in either number law can consume part of the allowed error. Test first whether the scale $\epsilon\sim t^2$ controls a nontrivial limiting price. Try to break any bound by adjusting both populations, putting all the downward transition on an initially empty supply, rare high starting charges, or dropping phase. Compare zero tolerance, an omitted push, and a controller that gets every count probability right. Ordinary quantum optics supplies the channel predictions. A classical random push gives the mean increment but needs a separate law for the joint interference record.

Primary $t=0.05$, with $0.1,0.01,0.001,10^{-5}$ and held-out $0.025,0.0001$. Compare several constant multiples of $t^2$ including $1/16$ and $1$, a looser $t^{3/2}$ and a tighter $t^3$. Check finite constructions by a separate oscillator computation and a distinguishability test on reference states. Seek independent agreement within $10^{-8}$ absolute on the primary probabilities. Refine support and angular grid separately. Test one prospective inequality with a bounded-error rule, and specify what would be rejected. Retain failures. An exact calculation with no finite margin will be described as such.

## Queries

~~~text
1 phase averaged displacement channel weak displacement Fock superposition diamond distance approximate energy conserving implementation controller cost ancilla energy
1 energy preserving unitary cost of approximating non unitary covariant channel near identity discontinuity thermodynamics energy battery coherence
2 site:arxiv.org singular limit optimal accuracy approximating quantum channels near identity thermal operations coherence transfer energy conserving diamond distance cost ancillary battery
2 site:arxiv.org 'displacement' 'energy cost' unitary battery gauge covariant channel implementation noisy weak Lindblad generator infinitesimal energy conservation 2026
3 site:arxiv.org 'phase-averaged' displacement channel approximation diamond distance thermal attenuator qubit single photon subspace infinitesimal displacement channel random phase small displacement
3 site:arxiv.org phase insensitive displacement noise single mode Fock coherence distinguish vacuum fidelity coherent channel leading order displacement metrology 2026
4 site:arxiv.org time covariant channels approximate saturation coherence transfer thermal operations finite bath coherence damping matrix phase covariant qubit diamond distance optimal Kraus
4 site:arxiv.org approximate quantum battery implement quantum channel covariance cost lower bound thermodynamic cost channel formation energy requirement approximation discontinuous noisy CPTP
5 site:arxiv.org optimal coherence preservation population transition probabilities damping matrix positivity collision models qubit map Kraus energy-conserving nonthermal reservoir thermal operations Lostaglio coherence bound
5 site:arxiv.org coherence transfer optimal phase covariant channel 'coherence' saturation thermal operations mode transport distinguishability optimal 2026
6 site:arxiv.org continuity stinespring quantum channels overlap environment channel distinguishability diamond norm optimal distinguishable covariant group invariant input state Watrous channel energy
6 site:arxiv.org diamond norm exact difference off diagonal qubit dephasing channel covariant state twirling general optimal discrimination theorem
7 site:arxiv.org 'coherence' approximate implementation quantum operations conservation laws energy fluctuation asymptotic Kraus quantum channels energy cost irreversibility uncertainty equality qubit
7 site:arxiv.org Lindblad dynamics weak collision model simulation finite ancilla minimal mixedness thermal excitation coherent approximations work supply energy resource
8 site:arxiv.org qubit energy conserving channel implementation cost approximate coherence transfer error minimum energy supply nonunitary time symmetric covariant channel thermal operation 2026
8 site:arxiv.org 'quantum batteries' approximate coherence channel noisy ancilla reservoir amplitude damping minimum battery simulation stochastic transition weak couplings channel cost 2026
~~~
