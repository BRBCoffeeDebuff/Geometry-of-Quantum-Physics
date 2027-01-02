# 89H · Does a whole-step phase scan certify whole energy changes?

2 January 2027 UTC · [Source 2726ba28](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2726ba28f00cd839bba56e7fd36ba5d0098bc1df) · [Plan](../RESEARCH_PLAN.md)

## Minimal comparison

Replace the scalar-shift converter of [89A](delaylift.md) by a fixed isometry between known finite frequency spaces. Calibrate a candidate energy per angular frequency independently. Compare both quadratures of the order interferometer over **all delays** with a separate experiment making two sharp energy measurements. Use a pure coherent superposition of d distinct input levels, with known populations, versus the same preparation after dephasing. Ask how many measured work increments can lie off the integer grid even if every sampled interferometric scan equals the same positive integer characteristic function. Vary the input phase by known waits before the comparator. Allow degeneracy and bound the effect of finite precision.

## Prior work and scope

* [Hernández-Gómez et al., Eqs. (4)–(7)](https://arxiv.org/pdf/2405.21041#page=3), [npj Quantum Information](https://doi.org/10.1038/s41534-024-00913-x), give the exact interferometric characteristic function for Kirkwood–Dirac work statistics, with an experiment. [Mazzola, De Chiara and Paternostro](https://doi.org/10.1103/PhysRevLett.110.230602) give the earlier Ramsey scheme. Compare [Perarnau-Llobet et al., main impossibility theorem](https://doi.org/10.1103/PhysRevLett.118.070601) and [review, TPM discussion](https://arxiv.org/pdf/2403.17138#page=3), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.5.030201). Different records in coherent and sequential protocols are established physics.
* [Shelankov and Rammer, Eqs. (5), (9)–(11)](https://arxiv.org/pdf/cond-mat/0207343#page=4), [EPL](https://doi.org/10.1209/epl/i2003-00567-2), already average a phase and recover sequential transfer statistics for charge counting. Finite Fourier dephasing on consecutive levels follows from roots of unity. Compare [76L](repeatrange.md) for the single-label Cauchy bound. [Reich et al., Appendix propositions](https://arxiv.org/pdf/1305.3222#page=6), [PRA](https://doi.org/10.1103/PhysRevA.88.042309), concern gate identification from probe states, a different target.
* Look for the sharp missed fraction as a function of the **span of launched states**, including whether requiring the full continuum of two-quadrature delay data tightens the bound. A positive example should work without negative quasiweights, without missing records and with nonnegative changes on every tested input transition. Distinguish externally driven isometries from closed energy-conserving apparatus. Searches used public texts and selected cited papers. Priority uncertain.

## Registered checks

Use at least d=2,3,7 and a nonuniform held-out input. Compare direct delayed state interference to analytic curves and two energy measurements, with residuals under $10^{-11}$. Test multiple initial delays, clustered vs orthogonal choices, a withheld launch phase, and a noninteger output offset other than a half. Give a noisy rejection rule for one blinded control and a separate precision bound for population away from the grid. Include a broken converter or preparation and account for what is measured on each ensemble. No comparison of a sequential record with an unmeasured trajectory.

## Search log

~~~text
site:arxiv.org Kirkwood Dirac work quasiprobability distribution positivity initial coherence finite dimensions hidden transitions integer work statistics two point measurement Ramsey order
site:arxiv.org quantum work characteristic function interferometry initial energy coherences positive distribution differs two measurement example no negativity coherence
site:arxiv.org work distribution measurement leaving initial coherence undisturbed quantum thermodynamics no go Ramsey work characteristic function work statistics dephasing two measurements
site:arxiv.org "Kirkwood-Dirac" "positive" work distributions "TPM" coherence witnesses energy gap degeneracies coarse graining inferred work
site:arxiv.org "work" "distribution" "quasiprobability" "hidden" energy transfer time statistics real positive zeros Kirkwood-Dirac Jarzynski energy coherences Ramsey spectroscopy
site:arxiv.org nonclassicality Kirkwood Dirac quasiprobability positive coarse graining transition probability deformation nonuniform spectra positive ambiguity
site:arxiv.org coherent work "detailed" distribution TPM FCS difference positive quasi lattice transition work gap energy changes diffraction interference hidden probabilities
site:arxiv.org "Kirkwood-Dirac" positive distribution TPM optimal bound norm memory difference overlap projective measurements sequence repeated sharp first energy
site:arxiv.org sequential measurements quantum disturbance quasi probability positive weak value energy transfer positivity measurement dephasing TV bound coherence initial state
site:arxiv.org measuring characteristic function of work quantum system Ramsey interferometry sudden quench work experimentally spectroscopy frequency difference average phase order branch
site:arxiv.org Ramsey phase modular work integer transfer full counting statistics charge coherence off-diagonal quasiprobability positivity particle counting half-integer transport
site:arxiv.org "full counting statistics" "integer" charge quasiprobability coherence half-integer distribution measuring spin gauge protocol transfer Levitov Shelankov
site:arxiv.org "quantization" "characteristic function" quantized charge transfer probability transport correlations initial coherences conserved quantity counting gauge projective
site:arxiv.org quantum thermodynamics "work statistics" transition frequency bins ambiguity probability positivity quantum coherence hidden work centroid
site:arxiv.org "Kirkwood-Dirac" quantum work "no-signaling" in time tomography coherence dephasing Ramsey measurement scheme
"Kirkwood-Dirac" "TPM" square lower bound Cauchy Schwarz weak probability energy changes squared quasiprobability transition probability saturation work
site:arxiv.org "Kirkwood-Dirac" "Cauchy-Schwarz" inequalities squared weak value TPM bound energy eigenstates transition probabilities
site:arxiv.org "Kirkwood-Dirac" "two-point" "upper bound" Frobenius norm Kirkwood Dirac probability TPM inequalities sum squares overlap
site:arxiv.org "full counting statistics" "Shelankov" Rammer gauge averaging Fourier counting field quantum spin charge transfer probabilities
site:arxiv.org thermodynamics work Kirkwood Dirac dephasing random initial time averaging two projective measurement distribution characteristic function delay interferometer phase offset twirl
site:arxiv.org transport charge quantization fractional work measurement hidden coherence energy counting field TPM lattice full counting statistics positive probabilities difference
site:arxiv.org noncommuting observables eigenstates KD positive energy gaps positive measurement statistics different from TPM transitions positivity protocol initial coherence
site:arxiv.org maximum difference TPM work distributions Kirkwood Dirac energy coherence Ramsey work discrepancy dephasing fraction shifts collision probability
site:arxiv.org power characteristic functions of work difference dephasing coherences energy fluctuation theorem work averages time translations twirling Ramsey measurement
site:arxiv.org energy change transition probabilities coherence activation difference probability quantification mixed state coherence fraction TPM Kirkwood Dirac energy transitions
site:arxiv.org "Kirkwood-Dirac" "TPM" positive KD witnesses no signaling in time condition marginal inequality maximal quantum disagreement
site:arxiv.org "work" "full counting statistics" gauge average heat transfer initial state coherence measurement projective characteristic function positive distribution
site:arxiv.org TTM work relative variance interference maximum coherence work characteristic function initial state lower bound TPM energy gap work probability
site:arxiv.org "Ramsey" "work" "dephasing" quench time shift observable characteristic function measuring quasiprobabilities generalized work measurement real energy coherence 2026
site:arxiv.org coherent quantum work positive statistics transition energy work battery ancilla energy conservation external weight battery shift distribution eigenstates no-go
site:arxiv.org "Kirkwood-Dirac" phase randomized input eigenstate coherence tomography TPM work compare dephasing finite angles shift interferometer energy degeneracy
site:arxiv.org "work" distribution dephasing "time average" coherent initial state Ramsey random phase exact dephasing TPM measurements delayed initial state
site:arxiv.org "Kirkwood" "twirling" thermodynamics work counting statistics full characteristic function measurement dephasing delay probes finite set
site:arxiv.org measuring work TPM interferometer realizing initial dephasing via random unitaries finite Fourier spectroscopy no energy measurement
site:arxiv.org complete dephasing frequency random phase finite channel uniform roots of unity minimum number unitary clocks evenly spaced twirling spectrum
site:arxiv.org quantum process verification subspace gate leakage no events number linearly independent probe states unitary channel process fidelity measurement unknown subspace exact bound
site:arxiv.org optimal subspace verification leakage coherent superposition probe states span Hilbert Schmidt channel minimum number input states average classical fidelity
site:arxiv.org Ramsey quantum spectroscopy energy transfer spin phase twirl detector common offset transition frequency hidden coherence no work false zeros
site:arxiv.org Ramsey phase shifted input quantum thermodynamics spectroscopy dephasing measurement characteristic function ideal work distribution hiding initial coherence time reversal
site:arxiv.org two time measurement transport "Charge transfer counting statistics" Shelankov Rammer average phase gauge reveals probabilities coherences
site:arxiv.org counting statistics "Shelankov and Rammer" gauge angle averaging initial charge sectors dephasing probabilities quantum
site:arxiv.org Naimark dilation compression positive operator verification promised coherent states orthogonal witnesses semidefinite optimization maximum leakage sharp
site:arxiv.org maximum deviation work distribution TPM quantum work full counting equilibrium positive KDQ experimental positive marginals no-signalling-in-time 2025 2026
site:arxiv.org "Kirkwood-Dirac" "time-translation" quantum work fluctuation relation positive classical transition coherence dephased states average
~~~
