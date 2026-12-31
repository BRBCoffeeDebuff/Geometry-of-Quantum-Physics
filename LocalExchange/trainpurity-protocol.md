# 68W · How long can a reused memory look like a fresh dephaser?

31 December 2026 UTC · [Source 407a33a8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/407a33a88e12af1780c85d209bea20ee9804a406) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

Start a block with pure, balanced two-route pulses and an independent memory in state $\sigma$ of dimension d. Keep all outgoing pulses. Nothing else can leave or be sampled between launches. Compare a single closed device reused in the block with a separate orthogonal path tag on each pulse. Read the **joint purity** by measuring the exchange of two independently prepared trains. Ask when a fixed interaction per pulse can reach the universal finite-memory limit, even though inspecting a pulse by itself never gives it away. Separate making a signal look mixed from actually retaining a readable answer.

## Prior work

* [Bowen and Mancini, Eq. (4) and following discussion](https://arxiv.org/pdf/quant-ph/0305010#page=2), [PRA](https://doi.org/10.1103/PhysRevA.69.012306), distinguish a sequential memory from a free choice of block unitary. [Rybár and Ziman, Theorem 1](https://arxiv.org/pdf/0808.3851#page=3), [PRA](https://doi.org/10.1103/PhysRevA.78.052114), show random unitary channels are repeatable in their single-use sense. [Boes et al., Lemma 1, (6)–(7)](https://arxiv.org/pdf/1804.03027#page=2), [PRX](https://doi.org/10.1103/PhysRevX.8.041016), give complete dephasing of a system of dimension up to $d^2$ using a mixed d-dimensional catalyst and orthogonal unitaries. [Lie and Jeong, §IV G and p. 20](https://arxiv.org/pdf/2206.11469#page=20), [PRA](https://doi.org/10.1103/PhysRevA.107.042430), discuss chains of catalytic channels. We need the entire outgoing state, including correlations.
* The purity bound itself follows from [Rastegin, (3.7)](https://arxiv.org/pdf/1202.3853#page=4), [J. Stat. Phys.](https://doi.org/10.1007/s10955-012-0569-8), on a purification. [Ekert et al., (2)](https://arxiv.org/pdf/quant-ph/0203016#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.88.217901), give the exchange estimator. [Lindner and Rudolph, Fig. 1](https://arxiv.org/pdf/0810.2587#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.103.113602), already use a repeated entangler and a Hadamard to generate a photonic cluster state. See also [31O](../Retention/surface-proof.md) for the rank issue. No claim that these mechanisms or bounds are new. The narrower task is simultaneous saturation along a stationary binary stream, a probe with no memory access and a comparison including missed trials. Indexed literature only. Searches followed later catalyst and process work and the earlier cluster circuit.

## Test before derivation

Use $d=2^k$ and try cycling k memory cells, turning the active cell between contacts. Predict the purity for all lengths with a uniformly mixed memory, then check the late limit for general mixed inputs. Primary case is d=2 and four pulses. Compare with independent orthogonal tags via conventional coherent evolution and a classical mixture of wave amplitudes with the same reduced matrix. State what requires actual independent copies. Check random interactions, change of basis, pure memory, no coupling, a reset and a deliberately correlated source across the two copies. Track joint and individual behavior separately. Compare propagation with a complementary-space calculation and with explicit pairwise swaps. No continuous-time approximation. One predeclared one-sided rejection of a closed two-mode memory, .001 risks, .01 systematic allowance on the binary exchange frequency, worst-case missing outputs. Fix counts before sampling. Numerical algebra $10^{-9}$, seed 68023 and five standard errors. Keep energy and erasure claims separate.

## Search log

~~~text
site:arxiv.org exact dephasing channel catalytic quantum randomness dimension sqrt d environment dephasing masking Boes Wilming catalytic randomness
site:arxiv.org "repeatable" "channel" "memory" perfect dephasing correlations reused ancilla memory depth unitary collision model Rybár Ziman
site:arxiv.org process tensor memory dimension witness purity rank Kraus repeated dephasing inaccessible environment block repeated interactions
site:arxiv.org purity bound "dimension" environment memory interferences witness sequential dephasing unitary non-Markovian process tensor pure output operational purity
site:arxiv.org catalysis repeated applications dephasing channel randomness memory sequential input unitary dilation Seidel measurements finite environment quantum masking
site:arxiv.org distinguish non-Markovian quantum process persistent memory witness entropy repeated identical dephasing interactions temporal correlations purity tests swaps
site:arxiv.org "Welch bound" "dephasing" Hilbert Schmidt dimension unitary designs mixed initial state ensemble overlaps interference history Haar
site:arxiv.org finite pure environment Kraus rank simulate dephasing dynamics many channel uses sequential qubit quantum channel memory protocols 2025
site:arxiv.org "purity" environment dimension coherent superposition paths markers dephasing distinguishability geometric quantum eraser n paths coherence purity complementarity
site:arxiv.org catalytic quantum randomness "dephasing" minimum dimension mixed ancillary maximally mixed masking catalysts approximate 2025 2026
site:arxiv.org dimension witness "purity" process tensor memory non-Markovian system environment lower bound rank minimally sufficient
site:arxiv.org entropy exchange memory finite environment lower bound non-markovianity number collisions dephasing quantum channel rank measurement histories records
site:arxiv.org finite memory "dephasing" "purity" environment dimension catalytic dephasing memory rank entropy nonmaximally mixed randomness
site:arxiv.org "dephasing" "memory" catalyst qubit repeat sequential correlated randomization memory depth mixed finite Kraus environment catalytic channel sequential Pauli
site:arxiv.org dephasing dimension distribution spectrum purity smallest randomness bipartite purification tight bound "catalytic"
site:arxiv.org quantum memory channel finite dimension environment multipass interferometer purified entanglement lower bound frame purity visibility extended environment
site:arxiv.org "dimension of the environment" "purity" witness interacting system tight bound memory cost sequential quantum processes
site:arxiv.org efficient measurement of purity using swap observable randomized measurement entropy two photon polarization states Brun Ekert optical
site:arxiv.org sequential repeated interactions memory dephasing temporal states localizable entanglement graph states quantum computational wires AKLT photonic cluster train Hadamard emitter
site:arxiv.org "catalytic quantum randomness" "repeated" correlations independent correlated outputs maximal amount catalytic entropy Kraus rank dephase memory
site:arxiv.org "Pauli" environment qubit Hadamard "memory channel" correlated dephasing repeated cluster state photon machine gun
"finite memory" qubits H and CZ sequential dephasing "catalytic" quantum independence "Pauli" repeat long histories
site:arxiv.org purity bipartite state lower bound global purity marginals factor 1/d partial trace inequality Hilbert Schmidt norm Rastegin
site:arxiv.org lower bounds purity reduced states from global purity Hilbert Schmidt norm "partial trace" dimension inequality sharp
site:arxiv.org optimization minimum purity global state fixed marginal quantum marginal maximally mixed ancilla linear entropy bipartite joint
site:arxiv.org maximum Renyi 2 entropy exchange finite environment minimal purity quantum channel entropy inequality subadditivity linear entropy
site:arxiv.org generating photonic cluster states machine gun Lindner Rudolph spin photon one dimensional sequential CZ Hadamard spins string stabilizer
site:arxiv.org photonic cluster states "three" stabilizer product measurable matter qubit entanglement witness photon string Z X Z
"Relations for certain symmetric norms and anti-norms before and after partial trace" Rastegin arxiv
site:arxiv.org Rastegin "partial trace" symmetric norms inequalities Schatten norm dimension partial trace
site:arxiv.org "entropy" "catalytic randomness" catalytic quantum randomness conserved degeneracy Lie Jeong quantum randomness dephasing
site:arxiv.org bipartite "linear entropy" dimensionally sharp constraints p2 purity subadditivity Morelli Huber Bloch dimension generalized triangle
~~~
