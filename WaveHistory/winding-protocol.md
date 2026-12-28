# 27Z · Does a discrete tick force a measurable excursion?

28 December 2026 UTC · [Start feeb1d2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/feeb1d24f5532f38d437f00504744566e8e7be08) · [Fixed array](edges-proof.md) · [Initial rate calculation](ticker-proof.md)

## Claim screened before the tests

Keep only the required endpoint of the sign rotation from 27Y, up to a single common phase. Allow continuous, possibly nonmonotone phase shifters on each of three outputs. At a chosen time project onto the entire encoded subspace in a fixed lab reference. Optimize the largest loss over input labels and times. With a bound on relative phase speeds, optimize instead the **average** loss for an input label and time chosen uniformly and independently. No individual path label is observed in that test.

## Prior results and limits

* **Closest geometric result.** [Khoury et al., PRA (2018), Eq. (11) and text below](https://arxiv.org/pdf/1711.01890#page=2), [DOI](https://doi.org/10.1103/PhysRevA.97.042343), give the extremal overlap contour for a maximally entangled pair of $d$-level systems under local special unitaries. The pattern of $d-1$ equal phases and one opposite at $(d-1)$ times the speed, and the minimum contour amplitude $1-2/d$, are established. At $d=4$ the characteristic matched probability is already $1/4$. Credit that picture also in 27Y. Compare [fractional topological phases (2011)](https://doi.org/10.1103/PhysRevLett.106.240503), [2014, Eq. (7)](https://arxiv.org/pdf/1401.3536#page=2) and [photonic measurements (2016), Eq. (5), Fig. 3c](https://arxiv.org/pdf/1706.02415#page=4), [DOI](https://doi.org/10.1103/PhysRevA.94.052305). That four-level experiment used a different path and measured a visibility, not our loss over four logical inputs. No repeat claim for the equal-weight single-overlap contour.
* [Ehara and Haruna, December 2026 preprint, Theorems 1–3, Eq. (13)](https://arxiv.org/pdf/2612.16341#page=3) classify logical diagonal phases using integer lattices and bound the total rotation angle. This is the closest gate argument. Our observable measures population outside the original encoding along a continuous path, with no prescribed logical motion between the endpoints. [Liu and Zhou, Eqs. (11)–(13), (23)–(24)](https://arxiv.org/pdf/2111.06355#page=5) instead compare a group action to a specified logical group. See the [previous review](ticker-protocol.md).
* [Casetti, Pettini and Cohen, PRL (1999), case (ii), $v(n_\pi)$](https://arxiv.org/pdf/cond-mat/9810406#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.82.4160), exhibit the same cosine potential up to normalization for a mean-field planar spin system. The aligned and opposite stationary configurations are known. The present constraints connect four simultaneous rows and their integer lifts. [Time-integrated leakage, 2026 preprint, Eq. (1)](https://arxiv.org/pdf/2609.38354#page=1) uses integrated population during dissipative reset. Measuring a time integral is not new.
* [Kish and Devitt, 2026 preprint, Theorems 1–2](https://arxiv.org/pdf/2610.02786#page=2) compare memories relative to different local frames. This matters to the proposed test since moving the measurement with the state can hide the excursion. [Huang et al., 2026 preprint, abstract and protocol](https://arxiv.org/abs/2608.20676) use an intervening error syndrome measurement and subsequent decoding. We exclude interventions during the pulse.

Searched backward and forward from fractional phases and logical gates. Also searched cyclic quantum controls, paths of product operations, speed limits, synchronization, integrated leakage and continuous barriers in memories. Consulted open copies and indexed excerpts. No reliable priority inference for the combined weighted, speed-limited and label-averaged problem. The new comparison is narrower than arbitrary local unitary control. No claim about a general required energy barrier.

## Tests fixed in advance

* In the notation of 27X–Y use four weights $r$ and a final relative sign of odd versus even labels. Define $w_1$ as the minimum of $p(1-p)$ over one-element subsets of weights, $w_2$ over two-element subsets. Challenge the proposed peak loss $4w_1$ and pooled mean $({\pi}/{B\tau})\min(4w_1,2w_2)$, for maximum instantaneous relative phase speed $B$ **within each encoded label** and duration $\tau$ with $B\tau\ge 2\pi$. Include approximate terminal angles, zeros, unequal weights, a shifted or reversed pulse, endpoint aliasing, a co-moving readout and a joint control. Compare sharp examples with independent propagation of all physical modes. A smaller measured loss contradicts at least one modeling assumption. Conventional unitary dynamics and passive phase shifts followed by a matched projection predict the same energies.
* Compare integer lifts by enumeration of bounded ranges and a direct trigonometric integral. Hold out the 27X asymmetric vector and permutations, an almost absent component, and two competing schedules. Test deterministic nonmonotone deformations and additional turns. Refine numerical time integration separately. Absolute tolerances $10^{-9}$ for algebra and high-order quadrature on split intervals and $10^{-5}$ for the finest uniform integration. Endpoints are tested on amplitudes, up to a common phase. Keep deliberate failures in the tables.
* One prospective primary test uses uniform weights, an independently certified $B\tau\le3\pi$ and per-component endpoint phase errors at most $\pi/12$ including calibration, modulo a common offset. Compare local minus joint leakage over random stops in fresh preparations, all labels, all attempts. Use 0.92 registration and 0.02 symmetric flips on registered trials, a systematic allowance of 0.01 per arm, one-sided size 0.01 and power goal 0.95 against zero difference. Calibrations and additional model checks are separate. A low score tests this phase-only implementation, and a high score by itself establishes no new law.

## Search log

28 December 2026 UTC. Local identifiers.

~~~text
m3731  quantum error correction "transversal" intermediate "leakage" logical gate path continuous approximate Eastin Knill peak leakage lower bound interpolate gates code space
m3732  "transversal gate" "leakage" intermediate states continuous path code space minimum maximal leakage probability Hamiltonian barrier stabilizer logical circuit code space projectors
m3733  "transversal gates" "leakage" code subspace along path energy barrier holonomic fault tolerant logical diagonal generator trajectory non-covariant code preservation
m3734  "Eastin Knill" barrier depth transversal gates "intermediate" states leakage Hamiltonian rotation path exact endpoints QEC logical angle
m3735  quantitative Eastin-Knill approximate transversal gate logical rotations intermediate bound leakage distance global covariance discrete symmetry Lie group lattice phases integer
m3736  "transversal" "energy barrier" logical gate continuous Hamiltonian rotations code intermediate states fault tolerance paths energy code distance erasure
m3737  "energy barrier" quantum memories continuous product unitaries code space trajectories arbitrary unitary path logical operators local Pauli rotations
m3738  "leakage" logical gate optimal control Grassmannian geometry minimal maximum excursion subspace cyclic holonomic gate diagonal phase encoded quantum error correction
m3739  "phase" "transversal diagonal" logical gates rotations phase difference angle lower bound 2026 EHARA HARUNA product path continuous
m3740  "transversal" gate logical phase energy barrier loss of code subspace probability at time t lower bound discrete subgroup clock intervals erasure Dicke covariance
m3741  "global covariance violation" discrete transversal logical symmetry gates Kim Zhou intermediate angles non-covariant code Pauli rotation
m3742  "energy barrier" "continuous" local unitary logical operators path extension quantum memory circuit non-Pauli operations projector commuting stabilizer
m3743  "leakage" continuous product unitary path minimum supremum leakage Eastin Knill quantum error correcting code gate failure threshold intermediate clock
m3744  "topological phase" multipartite entanglement cyclic product of local unitaries minimum fidelity intermediate states orthogonalGHZ physical qudits diagonal geometric phase quantum codes
m3745  "continuous path" local unitary paths topological obstruction relative phase minimum overlap orthogonality pure multi qudit GHZ maximally entangled states fractional phases winding fidelity
m3746  "transversal" "integer lattices" phase angle error correcting codes probability minimum leakage along path generators global covariance logical rotation nonexact threshold intermediate gate cost
m3747  "local unitary" "topological phases" qudits geometric fidelity overlap visibility minimal fractional winding interferometer qudit maximally entangled
m3748  orthogonality time product unitary topological phases GHZ cyclic SU(d) paths overlap magnitude intermediate maximal visibility loss bound determinant conjugacy
m3749  "local unitary" paths qudit visibility polygon topological phases maximum minimum absolute trace SU(d) deltoid numerical range maximal entanglement
m3750  "maximal" "visibility" topological phase qudit trace SU(d) path cyclic maximal entanglement fringe contrast cusps concave hypocycloid
m3751  "Intrinsic bounds" "topological" entangled qudits partial entanglement unequal weights optimal visibility topological phase 2026 "local"
m3752  "fractional" topological phase "visibility" non-maximally entangled qudits partially entangled optimal visibility bound cyclic local SU(d) transformations contrast amplitude minimum overlap entangled states
m3753  "entangled qudits" "1-2" minimum visibility cyclic diagonal unitary paths boundary overlap partially entangled qudits unequal Schmidt phase distribution
m3754  "Intrinsic bounds of a two-qudit random evolution" cited visibility partial entanglement transition fractional topological phases minimum norm
m3755  "hypocycloid" "visibility" partial entanglement qudit local unitary overlap extremal weights inequivalent cyclic phase contrast Schmidt coefficients topological phase
m3756  "topological" "qudit" "overlap" maximal nonmaximal fractional phases maximally entangled state Schmidt decomposition local diagonal evolutions quantum visibility fringe contrast cyclic
m3757  "topological phases" "GHZ" qudits interferometry fractional phase minimum visibility cyclic paths ququart X state topology local phases
m3758  "qudit" "visibility" topological phase "cyclic" entangled experiments d 4 fractional phases measurement ququarts 2016 Khoury
m3759  "trace" "unitary" weighted numerical range SU(d) path from center to center minimax modulus trace unitary weights minimum absolute visibility
m3760  "orthogonal array" transversal diagonal quantum codes intermediate phases codeword leakage path lower bound first phase difference half-circle endpoint approximate fractional gates
m3761  "minimum overlap" "maximal" "visibility" continuous path topological phase entanglement multipartite orthogonality time winding numbers Schmidt coefficient
m3762  "phase coexistence" phase slip minimum amplitude complex order parameter Kuramoto twisted states minimax potential complete graph saddle points opposite phases
m3763  mean field XY model energy saddle all spins but one opposite winding angle value barriers configuration space topology magnetization critical points path
m3764  "XY model" mean field topology saddle critical value magnetization 1-2/N configuration space nonuniform couplings
m3765  "winding" gradient phase path Kuramoto weighted energy barrier complete graph phase slip connection critical points Lyapunov near synchronization
m3766  "transversal" diagonal group "angle" finite gate error correction code path lattice condition time varying continuous diagonal unitary group leakage intermediate cost trajectory
m3767  "visibility" minimum overlap "qudit" GHZ phase states measured cyclic local topological phase independent modes continuous path unequal coefficients quantum speed limit diagonal measurements
m3768  "3 qudits" GHZ overlap along local unitary paths entanglement topological phases fundamental group geometric fidelity shortest distance unitary evolution cost
m3769  "transversal gates" "integrated" leakage average time code population angle path length logical diagonal intermediate phase speed bound
m3770  "quantum error correction" time integrated leakage code population outside code transversal gate rotation diagonal phase minimal probability intermediate state arbitrary control product unitary
m3771  "leakage" "time-averaged" quantum control optimal cyclic qubit gate leakage population angle winding speed bound integral quantum error correction
m3772  "integrated leakage" optimal control gate quantum speed limit lower bound leakage states auxiliary pulse waveform accumulated population rotation speed upper bound
m3773  "geometric phase" speed limit integrated leakage winding minimum contrast cyclic quantum qudit phases overlap phase shifters time averaged visibility population
m3774  "transversal" "leakage" quantum gate energy penalty logical rotations continuous probability integral projector gate speed bound 2026
m3775  "integrated" visibility loss phase winding phase slip probability speed bound topological qudits path witness angular velocities
m3776  "winding" "visibility" average coherence Kuramoto phase slips cost Lyapunov function finite velocity paths circle endpoint nonzero phase integral
m3777  optimal control quantum code excursion leakage syndrome "Eastin" "Knill" time average subspace speed fractional phases gate fidelity 2026
m3778  coarea winding weighted complete graph total variation phase order parameter summed cos differences extremal velocity integrated cost edge winding gate diagonal
m3779  "phase" time-averaged population "transversal gates" error correction logical rotation stabilizer codes cost angle integrated gauge topological phases finite support
m3780  "clock" product unitary QEC transversal discrete symmetry resource cost quantization continuous path approximate covariance angles probability leak intermediate time
m3781  "transversal" "phase lifts" integer lifts diagonal logical gates minimization angle codeword weighted phase subgroup product gates intermediate overlaps finite speed
m3782  "Time-Integrated Leakage as a Dynamical Benchmark" multi mode reset arxiv
~~~
