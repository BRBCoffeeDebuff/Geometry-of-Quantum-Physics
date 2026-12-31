# 36O · Can one fixed attenuator enforce the missing normalization?

29 December 2026 UTC · [Source 3154958](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3154958c3b76aad837dc4c6c047418ba68f3cbe2) · [Unresolved-mode counterexample](area-proof.md)

A calibrated splitter with one blank input and one discarded output attenuates ordinary waves by a fixed nontrivial fraction of power. Assume only independent mixtures, displacement control, threshold consistency, conditional preparation, ordinary wave calibration and passive rotations as in 36N. Is it enough to require that uniform convergence of the incident quiet curves to an allowed preparation implies convergence of a single quiet probability after this attenuation? Also require that repeated attenuation eventually restores a blank response at the origin for each fixed preparation. Identify any separate control or closure assumptions needed.

## Literature screen

* [Rahimi-Keshari et al., New J. Phys. 13 (2011), §2, Eqs. 3 and 12](https://arxiv.org/pdf/1009.3307#page=3) establish coherent-state process tomography in a quantum representation, including the Klauder regularization problem. [Kiukas et al., Eq. 4 and Wiener approximation discussion](https://arxiv.org/pdf/1204.3188#page=4) address operator spans and covariant informational completeness. Those are important distinctions from stability in the supremum norm of binary response curves before one has a state space.
* [Attenuation as a vacuum splitter, §III and Eq. 24](https://arxiv.org/pdf/1303.4718#page=4) and [loss and beam splitters, Eq. 7 and discussion after Eq. 53](https://arxiv.org/pdf/2501.02047#page=9) are forward phase-space calculations. Use the known Gaussian transformation and smoothing as comparators. [Owari et al., Eq. 18](https://arxiv.org/pdf/0808.2260#page=7) and [36N](area-protocol.md) cover the relation between noisy preparations and ordinary wave mixtures, including displacement mismatch.
* Searched Gaussian attenuators, the Husimi heat kernel, coherent process identification, operational reconstructions, continuity, strong versus weak tomography, inverse stability and subsequent work. Some sources accessible only through indexed summaries. No priority claim for the optical identities or the proposed implication.

## Locked comparisons

1. Use only normalized physical mixtures as inputs. Try to turn a proportionality of two quiet functions into equality by adding a very broad wave mixture and testing repeatedly. Use ordinary Gaussian displacement noise for general inputs. Remove any tail hypothesis with finite filters and remote conditioning if possible. Check the reverse implication, the zero function, pointwise versus uniform convergence, and absence of a reset. Examine the weaker requirement of exact equality on equal input responses and distinguish counterexamples for a single process from ones for a whole network.
2. Check the supremum norm for conventional passive loss and calculate costs of finite approximate versions. Use .5 power transmission, held-out .27 and .8, a .30 unresolved fraction, a thermal random reference at increasing width and a deliberately fixed width. Compare direct amplitudes or count sums, independent integration and analytic limits. Include many passes and a failure of exchanging limits, if applicable. Target $10^{-8}$ absolute on converged tests. Keep input power and number of passes explicit.
3. Primary instrument distinguishes the heated unmatched excitation and a mixture with broad wave variance 31 and a matched reference. Compare their **post-attenuation** vacuum probabilities at .5 power with unit efficiency at the defined plane. Include .002 adverse absolute bias per prediction and .01 directional risk, independent binary trials, midpoint rule. A separate incident scan is needed to test any continuity modulus. Additional settings diagnostic only. Record what any finite test cannot establish.


## Search ledger

~~~text
n8778  loss channel transformation Q function attenuator arbitrary input Husimi Gaussian convolution detector efficiency scaling photon loss attenuation channel beam splitter optical Q representation Gaussian
n8779  informational completeness for coherent states optical processes Lipschitz continuity channel tomography unbounded operators Glauber P functions kernel derivatives inverse stability
n8780  bosonic attenuation channel heterodyne optical equivalence theorem norm contraction uniform Husimi function data processing classical postprocessing normalized family
n8781  blind tomography hidden modes informational completeness unbalanced homodyne passive loss no click detector quantum optics Gaussian smoothing attenuation Markov semigroup Wigner tomography
n8782  deriving quantum mechanics from passive optics generalized probabilistic theories heterodyne state test attenuation continuity Gaussian kernel state representation
n8783  site:arxiv.org optical photon loss channel action Husimi Q function beamsplitter convolution transformation attenuation Gaussian s-ordered quasi-probability efficiency smoothing
n8784  site:arxiv.org coherent state tomography quantum process completeness continuity approximation characteristic function beamsplitter detector heterodyne output smoothing loss quantum channel
n8785  site:arxiv.org Gaussian states attenuation weak heterodyne metric Q functions uniform continuity quantum process approximations input output norm channel reconstruction
n8786  site:arxiv.org classical simulation linear optics loss channel Husimi covariance Gaussian convolution heterodyne measurement stochastic phase space representation
n8787  site:arxiv.org Wiener's approximation theorem translates Gaussian span space continuous functions vanishing infinity coherent state tomography uniform positivity extension quantum channel
n8788  "Q function" photon loss transmittance integral equation quantum optics attenuator beamsplitter "Husimi" vacuum convolution
n8789  bosonic attenuation Q function Ornstein Uhlenbeck semigroup heterodyne Husimi diffusion equation pure loss optical quantum Fokker Planck cavity
n8790  optical quantum attenuator heat kernel Husimi function Q beamsplitter differential equations unbalanced operator beamsplitter coherent states Gaussian convolution formula
n8791  site:arxiv.org "Q-function" "attenuator" transformed vacuum thermal convolution beam splitter quantum phase-space distribution loss arbitrary Husimi function
~~~
