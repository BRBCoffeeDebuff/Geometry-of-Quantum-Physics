# 36E · Can the minimum history distance constrain a whole phase device?

29 December 2026 UTC · [Source 32f7c5e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/32f7c5edc83560853b23dfd3a2903fc5465d9902)

In the [periodic boundary](boundary-proof.md) restrict each device to a lossless stationary linear operation with one phase per positive harmonic. Use the [minimum sheet action](../ActionScale/boundary-proof.md) of the difference of two outgoing classical waves on a single coherent input as the distance calibration. How strongly can it bound the change of an event on any mean-energy-limited quantum signal? Compare other joint probes. Keep a perfect phase reference explicit. A device allowed to recognize one whole occupation list is outside this class.

## Prior results

* [Becker et al., PRL 126 (2021), preprint Theorem 1, Eq. 2](https://arxiv.org/pdf/2006.06659#page=3) gives energy-constrained unitary discrimination as a pure-vector problem. [Dall'Arno et al., preprint Proposition 1, Eq. 24](https://arxiv.org/pdf/1104.4228#page=4) uses vacuum plus a number-sector component to discriminate specified optical devices. Treat these reductions and phase discrimination as prior. Compare [a subsequent total-energy study](https://arxiv.org/abs/2610.30295).
* [Learning linear optical circuits with coherent states, Theorem 1](https://arxiv.org/pdf/2304.00107#page=6) concerns generalization from coherent training, and [arXiv:2607.27534, Proposition 6](https://arxiv.org/abs/2607.27534) addresses residual passive transformations. Our criterion uses one fixed infinite-band waveform and a worst-case guarantee under a different energy budget.
* [33G](../ActionScale/boundary-protocol.md) covers the Dirichlet principle for the temporal primitive. [31R](../Retention/colors-protocol.md) covers narrow all-pass features, Bolotnikov Theorem 1.1 and microring transients. Keep classical wave geometry, coherent-state similarity and passive quantum extension distinct. [36C](probe-protocol.md) and [36D](boundary-protocol.md) cover general channels. This screen includes unitary and optical discrimination, coherent tomography, energy-constrained bounds, all-pass devices and later uses. Some text limited to excerpts and abstracts. No claim of priority.

## Frozen tests and controls

1. Write $r^2$ for dimensionless minimum action of the output difference. Seek $D_E\le C\sqrt E\, r^\theta$ at every signal mean bound $E>0$ for a single classical input with mean energy budget $B$. Use power-law spectral allocations. Optimize the constant at fixed exponent, check zero modes and unequal harmonic energies, and seek a universal obstruction on exponents for arbitrary entangled probes measured by joint trace distance. Test a phase change on one harmonic, restricted frequency resolution, the phase-erased input, and causal realizations with long response. Distinguish the physical cost of a readout from identifiability.
2. Compare Fourier sheet minimization with direct differences of propagated pulses and independent coherent overlap or an occupation-basis trace norm. Try $\theta=.4$, $B=1$, signal $E=1$, single sign reversals at harmonics 2, 5, 12, 80 and held-out 37. Include a mode with two populated harmonics in the signal and a resonant all-pass transfer. Refine harmonics, time samples and linewidth separately. Require algebraic cases to $10^{-9}$ and report discretization as such.
3. Primary prospective check uses the optimized waveform and tests identity versus reversal at harmonic 12 by a matched wave test against the unaltered output. Count any failure of the vacuum match after subtracting the reference. Use the midpoint of the ideal predictions, .0001 adverse absolute bias in each model and .01 one-sided risk. Keep all triggers. Compare the result to an individually targeted signal and to the corresponding event in 36D. No laboratory data. Other comparisons exploratory.

## Search ledger

~~~text
n8607  energy-constrained diamond norm passive linear optics unitary phase shift eigenphase bosonic occupation number trace distance upper and lower bounds
n8608  discrimination of passive optical devices energy constrained phase shift optimal input states Dall'Arno unitary passive discrimination minimization
n8609  learning linear optical circuits coherent states energy constrained diamond norm bounds passive unitary stability phase Bosonic
n8610  calibrate infinite-dimensional lossless optical transfer functions phase single coherent input stability energy bound trace distance tomography Holder exponent
n8611  energy constrained discrimination phase shift unitary diamond distance bosonic unitary modes energy angle bound Winter Becker optical unitaries
n8612  linear optical quantum channels energy constrained diamond distance Lipschitz passive matrix unitary beamsplitters mean photon number coherent probes tomography
n8613  coherent states estimate phase response stationary optical allpass causal Blaschke resonator single frequency notch phase harmonic inverse bound
n8614  energy constrained diamond norm unitary equivalence stability passive Gaussian channels universal probe fixed signal discrimination coherent waveform
n8615  allpass filter optical resonator reflection coefficient transfer function linewidth phase shift lossless cavity causal pole Blaschke single pole 2pi resonance
n8616  energy-constrained diamond distance estimate coherent states passive linear optical unitary infinite oscillators harmonic frequencies energy phase shift Dall'Arno arxiv amplitude
n8617  single shot quantum phase estimation multiple frequencies mean energy passive Gaussian channels discrimination coherent state optimal exponent fixed probes
~~~
