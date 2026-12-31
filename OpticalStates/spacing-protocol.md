# 38Q · Does one universal empty test force a common spacing?

29 December 2026 UTC · [Source 935f62a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/935f62afa164722a6d52d0c2c6295b2d75251408) · [Previous obstruction](stopping-proof.md) · [Earlier exact detector](../Fields/probe-proof.md)

## Narrow question

Let a nonnegative scalar quantity generate a phase turn. Do **not** start by imposing a period. Independent inputs contribute additively to this quantity. Couple only the total to one fixed pointer with a bounded interval of possible phase coefficients. Can return to the initial pointer ray distinguish zero from every possible positive sum with certainty? Characterize the possible spectra and the least required span. Check finite energy versus a hard bound on the interval. Compare a complete mode exchange, repeated finite probes, [26K](../Fields/probe-proof.md) and a pointer. Account for any projection, phase disturbance and action transfer.

## Screen before derivation or computation

* **The exact integer detector was already built in this repository.** [26K §§1–3](../Fields/probe-proof.md) shows that a simultaneous spin drive on an assumed integer dispersive ladder needs a full period and can have a sinc amplitude there. A finite succession of rotations and waits recurs. [26L](../Fields/ladder-proof.md) uses separate assumptions on preparing and mixing rays. [37M](harmonics-proof.md) tests common action using split meters. [38P](stopping-atoms.md) is restricted to resonant exchanges with fresh atoms. A number coupling changes the premise of the bounded linear drive theorem.
* [Boixo, Knill and Somma, QIC 2009](https://www.nist.gov/publications/eigenpath-traversal-phase-randomization), [Theorem 1, Eq. 4, examples 1–2 and Lemma 3](https://arxiv.org/pdf/0903.1652#page=3), already identify the characteristic function at gaps, cancel a finite list and suppress an entire gapped spectrum with a two-sided time law of unbounded support. Their Theorem 3 restricts positive times. A randomized channel can dephase without providing a readout. Here the time distribution is the spectral measure of a coherent pointer, and the ready projection is explicit. Credit the filter constructions to them.
* [Chataignier et al., NJP](https://doi.org/10.1088/1367-2630/ae46d0), [Eqs. 34–36](https://arxiv.org/pdf/2409.06479#page=12), impose a projective circle representation and obtain a translated integer clock spectrum. [Favalli and Smerzi, Quantum 2020](https://doi.org/10.22331/q-2020-10-29-354) use rational energy ratios. [Margolus, manuscript §II](https://arxiv.org/pdf/2111.00297#page=4) counts orthogonal states under bandwidth limits. The question here only asks zero versus all other sums. No pairwise distinguishability of the positive sums or circle representation is assumed.
* [Galapon, manuscript, Eqs. 16–17](https://arxiv.org/pdf/1505.06908#page=4), concerns orthogonal pointers with an extra degree of freedom. [Fong and Lau, PRA 2026](https://doi.org/10.1103/gdbf-cjz4), [Eq. 60](https://arxiv.org/pdf/2508.20261#page=13), and [Tamir, December 2026 preprint, Eqs. 52–54](https://arxiv.org/pdf/2612.39553#page=13), address modular measurements and binary extraction on a discrete spectrum. [38O sources](pulses-protocol.md) cover bandwidth and control design. Followed the earlier modular and selective-excitation studies forward to recent phase and measurement protocols. Credit all Fourier uniqueness, Jensen zero counting and elementary arithmetic arguments as established methods.
* No claim of priority. Public indexes, manuscripts and cited chains only. The proposed difference is the converse for arbitrary numbers of combined systems, the physical resource needed and a finite consistency test. Exact blank effects and stored action are separate questions.

## Frozen comparisons

1. Use a single fixed self-adjoint pointer generator with spectral law of span $L$ in the ready state and the same coupling per unit input. Compare nonnegative spectra with repeated sums, just one copy, a known cutoff, irrational ratios, a gap without a common step, missing levels, an unbounded two-sided generator with finite variance and separate probes. Test whether the conclusion fixes any absolute scale. Audit what happens to coherence and signal energy. Do not extend the static pointer conclusion to general controls without proof.
2. For a finite false-blank test take a span at most $2\pi$ in calibrated units. Use positive inputs $j=1,\ldots,12$ and one extra value $s=\sqrt2$. Use the absolute weights of the cosine expansion of $\cos(st)$ on $[-\pi,\pi]$ through degree 12, and unit weight for the extra value, normalized. Seek a conservative lower floor on the pooled false-blank probability and compare with a direct exact projection or ideal swap and projection. Allow 0.0003 adverse probability bias per model and a one-sided risk 0.01 at the midpoint if resolved. No fit. Other ratios, cutoffs and pointer designs are controls. All launches count. A laboratory cannot certify irrationality from finite precision.
3. Compare analytic responses to direct quadrature, finite unitary control and independent optimization over pointer distributions. Refine phase grid and input range separately. Hold out $s=1.5$, $s=2$ and the first false return of a finite clock. Target $10^{-9}$ on resolved identities. Report approximation and calibration limits separately. Keep failed bounds. No experiment or fundamental departure inferred.

## Search ledger

~~~text
n9766  quantum vacuum measurement clock bounded phase probe quantization energy spectrum additivity harmonics incommensurate detection zero overlap orthogonal clock energy lattice
n9767  quantum speed limit distinguish ground state energy measurement exact finite time multiple copies Hamiltonian filter spectral support energy gaps commensurate spectrum bounded time
n9768  site:arxiv.org exact ground state filtering superposition evolution times commensurate spectra projectors phase estimation finite bandwidth quantum many body zero overlap
n9769  site:arxiv.org quantum phase estimation exact eigenvalue spectrum number arithmetic progression finite time Fourier filter zeros energy measurement pointer
n9770  exact quantum origin measurement finite evolution time filter vacuum projector commensurate spectrum many copies ground state energy
n9771  Hamiltonian projection finite time average energy measurement equally spaced rational spectra fixed sharp spectral projective measurements
n9772  quantum phase randomization spectral filtering exact measurements Fourier compact support bounded time projector Hamiltonian evolution randomization
n9773  quantum nondemolition von Neumann measurement exact orthogonality compact support pointer finite time discrete spectrum energy gap single probe overlap characteristic function
n9774  additive semigroup positive zeros Fourier transform compactly supported measure arithmetic lattice characteristic functions Fourier zeros semigroup discrete lattice density entire functions
n9775  site:arxiv.org entire function exponential type zeros additive semigroup uniqueness set incommensurable frequencies exponential basis spectral measures arithmetic progression lattice zero set
n9776  site:arxiv.org probability measures circle first missing Fourier coefficients vanishing arc support moment problem extremal Babenko Gilbert Hurwitz Fejer
n9777  site:arxiv.org interaction measuring quantum observables perfectly distinguishable pointer compact support exact finite measurement Galapon von Neumann pointer bounded generator
n9778  compact support Fourier transform probability measure zeros additive semigroup lattice exponential type zeros Beurling Malliavin orthogonal exponential systems spectra
n9779  energy spectrum commensurability ground projection time averaging bounded compact support zero excess projective measurement filtering quantum recurrence
n9780  sharp lower bound evolution time perfect clock orthogonal states equally spaced time finite spectrum generalized Margolus Levitin bandwidth distinct states
n9781  quantum clocks bounded energy range perfect clock consecutive orthogonal states minimum bandwidth number of time steps Margolus
n9782  site:arxiv.org exact filter ground state projectors characteristic function finite evolution times phase randomization spectral gap Boixo bounded evolution times time optimal
n9783  site:arxiv.org spacings orthogonal states quantum clock Margolus bandwidth minimum frequency range distinct states Fourier finite resolution
n9784  site:arxiv.org measure spectral gap arc length vanishing Fourier coefficients circle trigonometric moment problem minimal arc quadrature Szego regular polygon roots unity
n9785  site:arxiv.org Cartwright class entire functions zero counting density interval type length Fourier transforms bounded support zeros Jensen formula
n9786  Fourier moments measure finite quantum clocks unit circle exact last gap largest arc support first moments uniform orthogonal polynomials circle missing arcs zeros
n9787  positive characteristic function vanishes at arithmetic progression finite constraints Fourier moment problem clock alias time spectrum Selberg quadrature aliasing phase shifts
n9788  quantum nondemolition vacuum detector phase pointer coherence dephasing clock time energy superposition controlled phase measurement tradeoff Fourier von Neumann
n9789  quantum energy time measurement lattice finite time averaging projectors countable semigroup exponential type bound different frequencies incommensurate
n9790  Boixo Knill Somma quantum state preparation phase randomization journal 2009 exact decoherence finite time support characteristic function later works
n9791  site:arxiv.org sampling zeros compactly supported Fourier transform entire Jensen number of zeros no density Cartwright theorem Bernstein spaces entire functions density of zeros linear growth
n9792  site:arxiv.org exact dephasing measurement compactly supported characteristic function spin pointer preparation ground state filtering positive random time evolving spectral gap exponential tail Boixo
n9793  site:arxiv.org clock oscillators transfer phase swap trades number resolution coherent superpositions nondestructive vacuum measurement QND parity amplitude readout harmonic oscillator Jaynes Cummings
n9794  site:arxiv.org approximate phase averaging attain projective energy measurement randomized times cost finite second moment Boixo Knill quantum phase randomization follow up filtering
n9795  site:arxiv.org quantum approximate projector spectra spectral filtering equally spaced exact imaginary-time Fourier coefficient lattice phase estimation commute vibrational energies dispersive
n9796  site:arxiv.org interaction time quantum sensor speed limit finite orthogonal pointer exact nondemolition systems commensurate rational spectrum full rank
n9797  finite energy compact support spatial pointer quantum measurements harmonically confined pointer Galapon shape momentum tails exact decoherence unbounded operator time measuring position
~~~
