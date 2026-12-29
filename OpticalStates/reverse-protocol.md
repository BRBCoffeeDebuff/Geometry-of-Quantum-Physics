# 36T · Is undoing the drive enough?

29 December 2026 UTC · [Source ac35760](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac35760eb1d23fb105d40e4756ee0d38856f2a2a) · [The target](ruler-proof.md) · [Exchanged mixtures](attenuate-proof.md)

One centered stretch $S=\mathrm{diag}(g,1/g)$, $g>1$. Require a reverse device to undo a forward run on vacuum, carry displacements back by $S^{-1}$ on both vacuum and the driven empty pulse, have no preparation label, and preserve equality of quiet scans under classical mixing. Assume the normalized one-mode quiet calibration, including ordinary coherent probes. Ask what follows about both output scans and the 36S score. Test whether a separate **reciprocal transition law** on the blank and a single weak real offset forces the ideal pulse. Separate operational inversion on the accessible states from the existence of a quantum channel with quantum inverse on all states.

## Closest results

* [Classical normal decomposition, Cramér (1936)](https://doi.org/10.1112/jlms/s1-11.4.290) and [survey, introduction](https://arxiv.org/pdf/1810.01768#page=1). Independent variables with a Gaussian sum are Gaussian. Apply it by projection if an optical experiment gives such a sum. [De Palma et al., Theorem III.1 and Remark 2](https://arxiv.org/pdf/1502.01870#page=13) treat linear Gaussian-to-Gaussian maps. Here Gaussianity of the output is to be proved for the tested inputs. [36O](attenuate-protocol.md) used equal mixtures for passive loss.
* [Phase-space covariant channels, Lemmas 2 and 3](https://arxiv.org/pdf/0808.2260#page=17) give the additive displacement noise law for completely positive channels. [Gaussian channel semigroup](https://arxiv.org/abs/0909.0408), [symplectic dilation](https://arxiv.org/abs/1405.6476), [36I](emission-protocol.md) and [36J](minimum-protocol.md) cover the stronger Bosonic assumptions. We do not postulate a positive extension of the driven operation to unavailable preparations. [Tomography gauge freedom, Theorem 1](https://arxiv.org/pdf/2308.15648#page=5) is a related nuisance with different controls.
* [Crooks, Quantum Operation Time Reversal, p. 1](https://arxiv.org/pdf/0706.3749) uses the adjoint in reverse probabilities. [Operational reversal](https://arxiv.org/abs/1507.07745), [bit symmetry and self-duality](https://arxiv.org/abs/1110.3516), [Pregnell, retrodictive state engineering](https://arxiv.org/abs/quant-ph/0510217) and [oscillator displacement measurements](https://arxiv.org/abs/1907.06478) address adjacent ways to connect preparation and readout. Reciprocity of transition probabilities is prior physics. Do not identify it with simple invertibility. Use the elementary determinant uncertainty inequality and its saturation as prior.
* Searched reversible dynamics, reciprocal wave preparation and readout, Gaussian operations and characterizations, calibration gauges, characteristic functions, conditioned phase comparison, and subsequent work. Indexed abstracts only for some sources. No priority claim. Look specifically for a route through equality of randomized scans, the number of reciprocal settings needed, and a failure when the accessible state space is restricted.

## Frozen tests

1. Exchange two mixtures of pulses and displacements. Derive or break an independent convolution law. If justified, solve it without assuming Gaussian outputs. Check the constant, centers, rotations, noise, hidden labels, gain one and whether both orders are needed. Seek the smallest extra reciprocal condition. Challenge the proof with a fully reversible model on a restricted family, including intermediate attenuation if consistent.
2. Primary compare the two quiet rates for a real offset $d=1$ after the forward vacuum run and input amplitude $d$ before the reverse vacuum test at $g=2$. Include the peak test at zero as a separate calibration. Use the signed difference (reverse minus forward), comparing ideal reciprocity with a wave-label stretch that maps ordinary coherent inputs to ordinary coherent outputs. Midpoint, .002 adverse bias in each arm, .01 directional risk. Preassign both samples and include every launch. Hold out a small displacement .25 and the smaller gain of 36J. All other variants exploratory.
3. Compare the convolution with a direct numerical integral and conventional wave and optical predictions. Track the 36S score independently. Challenge any implication at finite tolerances. Absolute computational target $10^{-8}$. Establish which assumption supplies the quantum reference and which still requires a physical reason.

## Search ledger

~~~text
n8893  characterization reversible quantum Gaussian transformations displacement covariance symplectic unitary input output coherent states Weyl cross correlations controlled displacements quantum channel noise rigidity
n8894  quantum channels preserving Weyl operators additive noise gaussian reversible displacement covariance classical Bosonic linear channels theorem unitary characterisation
n8895  characterization Gaussian operations reversible on coherent states preserving transition probabilities unknown optical device CCR symplectic unitary Stone von Neumann
n8896  quantum phase space characteristic function Ramsey interferometry conditional displacement ancilla coherence measurement geometric phase Weyl algebra experimental quantum harmonic oscillator
n8897  verify squeezing gate continuous variable commutation displacements covariance gate verification stabilizer conjugated by quantum process verification ancilla quantum gate measurement
n8898  coherent control covariance channels quantum reference frame catalytic covariance controlled unitary displacement weak measurement characteristic functions quantum optics reversibility
n8899  Wigner theorem coherent states transition probability-preserving transformations coherent states gaussian phase space translations preserve overlaps squared unitary squeezing
n8900  quantum channels reversible with completely positive inverse isometry quantum channels reversible Gaussian states no environment bosonic gates
n8901  site:arxiv.org characteristic function measurement trapped ion direct reconstruction Ramsey ancilla conditional displacement oscillator Flühmann Home
n8902  site:arxiv.org echoed conditional displacement quantum characteristic function bosonic modes phase quantum interferometry controlled displacements
n8903  site:arxiv.org theorem covariant w.r.t Weyl operators displacement covariant channels random displacement phase space bosonic channels Holevo sums
n8904  site:arxiv.org unitary equivalence Gaussian oscillator quantum transformations covariance displacements controlled ancilla tests squeeze nullifiers certify Gaussian processes coherent states certification
n8905  site:arxiv.org verify quantum gates using Pauli sandwiching conjugate controlled Pauli check Clifford gates unitary channel controlled displacement covariance
n8906  site:arxiv.org pure state symplectic covariance equality Gaussian uncertainty matrix minimal Robertson Schrodinger saturation coherent state fidelity witness boson continuous variable squeezed
n8907  site:arxiv.org two replica quadrature coherence scale purity displacements susceptibility mean number squeezed state optical overlap
n8908  site:arxiv.org minimal uncertainty sum quantum covariance derivative characteristic function Gaussian fidelity quadrature witness certification squeezed quadrature low energy
n8909  site:arxiv.org reciprocal quantum processes motion reversal optical input coherent states Husimi Q kernel transition probability reciprocity Klyshko advanced wave bosonic amplifier phase space covariant
n8910  site:arxiv.org quantum optical reciprocity retrodiction coherent state transfer kernel Q function Gaussian transforms reversible unital quantum processes time reversal
n8911  site:arxiv.org reverse optical networks retrodictive quantum states coherent projection Klyshko advanced wave time reversal state preparation measurement squeezed vacuum reciprocity
n8912  site:arxiv.org operational reversal time symmetry reciprocity preparation measurement quantum theory generalized probabilistic adjoint states effects sharpness Jordan self dual
n8913  site:arxiv.org coherent probes process tomography Q function bosonic displacement covariance reversible kernel no quantum assumption complete positivity optical equivalences
n8914  site:arxiv.org general probabilistic theories reversible dynamics Husimi function phase space Gaussian quantum optics transition kernels classical mixtures quantum reversibility self duality
n8915  site:arxiv.org Cramer decomposition theorem Gaussian convolution quantum characteristic function bosonic central limit probability phase space Gaussian pure states
n8916  site:arxiv.org reversible non gaussian bosonic channels Gaussian state preservation Husimi function mixtures gaussian decomposition Cramer theorem Gaussian optics
n8917  site:arxiv.org bosonic operations Gaussian-to-Gaussian superoperators not positive dilatations quantum Gaussian preserving maps de palma
n8918  site:arxiv.org non completely positive restricted domain dynamics inverse loss optical process tomography noisy detector gauge state preparation measurement tomography unphysical transformation gauge freedom
n8919  site:arxiv.org quantum optics detector tomography gauge freedom loss preparation measurement calibration SPAM disentangle self consistent phase space tomography efficiency squeezing
n8920  site:arxiv.org quantum mechanics reconstruction operational transition probability symmetry pure effects reversed transition probabilities reciprocity self duality bit symmetry filters
n8921  Cramer decomposition Gaussian random vectors independent sum each normal theorem exact site:arxiv.org Cramer Levy stability multivariate variables
n8922  Cramér's decomposition theorem 1936 Über eine Eigenschaft normalen Verteilungsfunktion sum independent normal  DOI
n8923  site:arxiv.org quantum mechanics reversibility retrodiction transition probability doubly stochastic microreversibility coherent states time-reversal invariance bosonic phase space
~~~
