# 83M · Can a separable source imitate perfect cancellation through an unknown device?

2 January 2027 UTC · [Source 00b70638](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/00b70638ff71b56e1b239f41f28d59baad2577f6) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparison

Drop the promise of an entangled input from [83L](darkprobe.md). Keep isolated reference R, input A and one selected output B of an arbitrary fixed local quantum channel with uncorrelated ancillary resources. Test whether a low nonempty rate in the port $(R-\sqrt{x}B)/\sqrt{1+x}$ can exclude separable initial sources given an independently established purity loss from A to B. No gain model, energy cap or number law. Seek the sharp lower bound at fixed purity difference. Also try bounding the initial purity from a mean occupation or one attenuation setting. Calibrate output loss separately. Compare with an initially entangled pair processed by an entanglement-breaking conjugator, a separable pair of matched coherent waves, and a replacement channel. Keep the ordinary coherent cancellation loophole explicit.

## Screen

* [Bai and Chiribella, Fig. 6](https://arxiv.org/pdf/1711.10240#page=12) already use this interference test with a trusted probe, as reviewed in [83L](darkprobe-protocol.md). [Wang, Theorem](https://arxiv.org/pdf/quant-ph/0204039#page=3), [published](https://doi.org/10.1103/PhysRevA.66.024303), gives separability for classical light passed through a splitter. The output of the channel in the benchmark can itself be separable. We ask about an earlier state.
* [Miszczak et al., Theorem 1 Eq. (13)](https://arxiv.org/pdf/0805.2037#page=4), [published](https://doi.org/10.26421/QIC9.1-2-7), bound squared fidelity by super-fidelity in finite dimension. [Mari, Giovannetti and Holevo, Proposition 1 Eq. (22)](https://arxiv.org/pdf/1312.3545#page=4), [published](https://doi.org/10.1038/ncomms4826), give coherent-state majorization for phase-insensitive Gaussian channels. Use for the operator induced by asking for vacuum at one exit. No Gaussian assumption on the unknown device. [Siddhu and Smolin, §9.2, Algorithm 4](https://arxiv.org/pdf/2311.07680#page=22), [published](https://doi.org/10.22331/q-2024-08-13-1437), optimize finite-dimensional overlap at bounded purity. Check the infinite tail and attainable equality separately.
* [Kaufman et al., supplementary purity measurement](https://arxiv.org/pdf/1603.04409#page=15), [published](https://doi.org/10.1126/science.aaf6725), illustrate the swap-parity relation for bosonic copies. [48S](../OpticalStates/darkmode-proof.md) treats loss before observation. Reuse the underlying optical facts. Earlier results on channel estimation and witnesses do not automatically establish entanglement of an untrusted earlier source.
* Search included beam splitter entanglement, Gaussian majorization, energy limits, overlap bounds, two-copy purity, channel benchmarks and verification. Some references available in abstracts or preprint fragments only. No exact equivalent for this comparison identified. No priority inference.

## Checks

Primary setting $x=1/2$. Compare $x=1/4$ and a held-out $x=2/3$. Vary purity, use small independent Fock matrices, extreme sources and deliberate access to a hidden preparation label. Compare the pure cancellation example with the same output assembled by classical correlation. Test sharpness against numerical optimization including a large tail. Check truncation independently of sample statistics. Require $10^{-8}$ agreement for converged small cases. Give one prospective test with mode, loss, bounded outcomes, an explicit precision budget and a total false rejection guarantee. Do not use a moment bound estimated from saturated detectors.

## Search log

~~~text
entanglement witness "phase conjugation" quantum memory channel arbitrary energy constraint beamsplitter on-off detector thermal reference separable source coherent states test
"quantum benchmark" entanglement certification source two mode squeezed vacuum untrusted channel trusted thermal marginal separable energy constrained quantum memory
"beam splitter" "entanglement witness" dark port coherent states separable vacuum one output passive input thermal identical classical correlated state
"beam splitter" "vacuum output" "separable" coherent states pure states only separable theorem passive mixing positive P distribution
"separable" phase conjugate coherent states faithful calibration optimal fidelity thermal reference preparation noise correlations beam splitter darkness phase conjugate memory
EPR steering two mode squeezed beam splitter dark port witness untrusted measurement calibrated thermal marginal coherent-state transfer quantum memory
site:arxiv.org beam splitter separability single input pure vacuum entanglement potential theorem iff classical Asboth
site:arxiv.org entanglement verification phase conjugate correlated source quantum illumination energy bound separable thermal marginal quantum discord
site:arxiv.org sensing entanglement witness thermal state marginal separable conditional entropy coherent states passive optics dark port weak probes quantum channel
site:arxiv.org phase conjugation benchmark entangled probe classical correlations untrusted device single beam splitter test reference thermal vacuum saturation
"Entanglement witness" "purity" "beam splitter" vacuum interference two copy swap measured purities average source witness unknown output channel local purity decrease
"super-fidelity" purity overlap quantum fidelity upper bound miszczak theorem arxiv
site:arxiv.org "majorization" "Gaussian" amplifier coherent state vacuum minimum output eigenvalues Mari Giovannetti Holevo
site:arxiv.org "Fock" "optimal" "passive states" "amplifier" majorization De Palma loss Ky Fan states coherent
site:arxiv.org phase insensitive Gaussian amplifier "beam splitter" vacuum dual coherent quantization partial trace average fidelity heterodyne amplifier adjoint
optical entanglement witness two-copy purities measurable Rényi 2 swap separable inequality output conditional purity channels beam splitter dark count
"beam splitter" "entanglement witness" "purity" reduction separability bound observable conditional purity quantum entanglement swap photons interference single vacuum port
site:arxiv.org "beam splitter" "purity" two copy parity measurement entanglement continuous variable experiment thermal states
site:arxiv.org "quantum-limited amplifier" "beam splitter" minimum entropy majorization complementary channel heterodyne decomposition
"entanglement witness" "energy constraint" untrusted channel thermal marginal remote purity Gaussian  test quantum memory source entanglement certification
"Sub- and super-fidelity" doi upper bound theorem 1 Miszczak trace density matrices
"purity" "no click probability" coherent state fidelity bounds fixed purity maximal photon vacuum state thermal probability Ky Fan passive number
mixed state maximal average energy at fixed purity quantum oscillators photon number linear entropy optimal triangular distribution uncertainty relation purity bounds oscillator
"purity" "geometric distribution" quantum overlap constrained purity maximum expectation water filling positive eigenvalues mixed states optimization
"quantum" constrained purity "maximizing" expected value density operator fixed purity clipping threshold optimal maximum trace expectation fidelity arxiv
"purity" two copies swap beamsplitter parity direct measurement bosonic optical modes arbitrary density operator purity Daley arxiv
"superfidelity" Holevo systems purity lower bound average conditional output overlap input purity channel entropy inequality
"entanglement" measure before untrusted channel purity output dark port vacuum minimum noise source test unknown local Gaussian channels prior witness quantum memory spectral overlap
"beam splitter" "purity" phase insensitive Gaussian channel output no click bound separable input mixtures coherent states partial Ky Fan sums majorization
quantum channels witnessing entanglement separability by purity difference before and after channel arbitrary receiver side information environment distinguishability
site:arxiv.org "Maximum expectation of observables with restricted purity states" Siddhu Smolin optimal theorem
site:arxiv.org "purity" "beam splitter" bosonic measurement entanglement entropy parity Daley interferes copies Islam direct swap
site:arxiv.org "parity" swap purity measurement optical direct Hong Ou Mandel modes beamsplitter coherent overlaps overlap Wigner swap indistinguishable bosons
site:arxiv.org linear entropy excess purity quantum channel separable discord local purity entanglement witness mixed state subadditivity swap purity gain superfidelity
~~~
