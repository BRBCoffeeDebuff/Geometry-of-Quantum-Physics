# 89F · Can mixing during a wait improve the best dark output?

2 January 2027 UTC · [Source e0453790](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e04537904db9d8cf7fab2558c34bbc47b34124ab) · [Plan](../RESEARCH_PLAN.md)

## Minimal challenge

In [89E](darkdial.md) a single parallel exposure with any paths is dark at zero and one unit. Compare [89D](phasewidth.md) with arbitrary finite probe, coherent control and the same integrated spectral width $0<W\le2\pi$. Can one constant transverse drive outperform the optimized parallel design? Seek a sharp upper envelope inside the gap. The preparation, binary event, scale and shift stay fixed. Meter cost is relative phase per unit. Independent drive energy and power are outside that budget.

## Prior work and possible overlap

* [Van Damme et al., §2](https://arxiv.org/pdf/1810.07134#page=3), [PRA](https://doi.org/10.1103/PhysRevA.98.043421), optimize selective inversion and excitation of two spins under field restrictions. [Ansel, Glaser and Sugny, Prop. 1](https://arxiv.org/pdf/2010.12454#page=6) derive constant singular controls for two offsets. The rectangular driven spin solution is standard. Compare demanding a chosen state or gate at selected offsets with imposing two event zeros and bounding every intermediate probability at a fixed accumulated width.
* [Thakur, Thm. 1, Eq. (7)](https://arxiv.org/pdf/1007.5134#page=6), [J. Functional Analysis 260 (2011), 2283–2299](https://doi.org/10.1016/j.jfa.2010.10.015), gives critical sine-type interpolation with one extra sample, including the contour method. [Sharp Remez inequality, Thm. 1.1](https://arxiv.org/pdf/1809.09726#page=2) controls growth with an exceptional length. [Bernstein's sharp difference bound](https://arxiv.org/pdf/1003.3982#page=17) uses no prescribed zeros. Check whether the two exact zeros permit comparison with every steered quantum amplitude by interpolating at alternating peaks of the simplest drive.
* Searches covered selective pulses, oracle and Hamiltonian discrimination, bandlimited interpolation, extremal entire functions and related polynomial comparisons. Preprints used where no full journal text was available. The exact optimality statement may be known in another form. No claim of priority.

## Checks before solving

Test widths $\pi/4,\pi,1.6\pi$, near the full turn, and the endpoints. Compute the direct driven propagator, compare with the geometric prediction and with a split-step evolution at doubled resolution. Use the parallel solution as an independent baseline. Try competing five-segment programs with a three- or four-dimensional probe, imposing darkness by projection. Check amplitude or probability residuals to $10^{-10}$ except split steps, where the finest should be within $10^{-4}$. Include off-center points, no drive, drive error and the previously excluded nonlinear control. Seek a stability statement for imperfect nulls. Preselect the half-cycle midpoint as the single power calculation. These are simulated, calibrated controls.

## Search log

~~~text
site:arxiv.org Bernstein space extremal entire functions exponential type one bounded real prescribed pair zeros maximum value two zeros cosine square root Duffin
site:arxiv.org "entire functions" "extremal" "exponential type" prescribed zero value at origin Chebyshev Akhiezer Levin Bernstein pointwise estimates two close real zeros
site:arxiv.org "entire functions" "prescribed zeros" bounded Chebyshev functions exponential type two zeros sine-type comparison Akhiezer
"entire functions" "exponential type" sharp zero inequality "cos" square root prescribed root Boas Duffin Schaeffer Bernstein
site:arxiv.org sharp Remez inequality entire functions spectral interval gap measured interval extremal function cos sqrt exponential type uniform norm
site:arxiv.org "Bernstein space" "cos" "extremal function" exponential type point prescribed values symmetric real zero sine kernel norm lower bounds interpolation bandlimited
site:arxiv.org bounded entire functions exponential type value derivative constrained zero maximal concentration amplitude two zeros extremal polynomials cos sqrt
site:arxiv.org "Chebyshev" arithmetic two prescribed zeros minimax polynomials Muntz maximal first lobe two zeros symmetric uniform norm interval
site:arxiv.org quantum Rabi spin minimum time optimal control two detunings robust phase pulse ensemble unambiguous discrimination exact resonance dark pulse cancellation quantum
site:arxiv.org quantum control "selective" "detunings" time optimal two spins liquid NMR symmetric opposite detunings rectangular pulse three frequencies midpoint
site:arxiv.org discrimination unknown phase finite width interleaved beats parallel multiple hypotheses quantum angle control shaper filter resonance three state yes no
site:arxiv.org quantum sensing filter design pulse selectivity single spin three detunings zero response Rabi max probability time optimal bounded width
site:arxiv.org "unambiguous" quantum discrimination unknown Hamiltonian Rabi three detunings two groups probes minimum time
site:arxiv.org "quantum signal processing" "rectangular" Rabi pulse optimal selective excitation bounded duration detuning transition band extremal
site:arxiv.org "time optimal" selective excitation three spins frequency offset detunings same control bounded time global rotation spin Ramsey quantum
site:arxiv.org coupled spin quantum state preference universal probe between two suppressed equally spaced frequency detunings coherent rectangular pulse single target resonance NMR
"entire functions of exponential type" "two zeros" sharp inequality closest zeros Duffin Schaeffer cosine sqrt Levin Krein bounded real axis interpolation
"entire functions of exponential type" "prescribed zeros" inequality "Bernstein" cosine extremal function alternation sine type
"cos" "two zeros" "entire functions of exponential type" sharp pointwise inequality sin Schaeffer Levitan
"Bernstein spaces" extremal problems zeros cos exponential type interpolation sin sqrt bounded entire dual functions
"entire functions" Bernstein inequality sharp "gap" zeros norm extremizer cos sqrt Chebyshev entire bounded functions Remez real bandlimited
site:arxiv.org "sharp Remez" entire functions cosine sqrt exponential type Akhiezer Chebyshev set line Yuditskii bounds two intervals
site:arxiv.org entire functions "cos" "exponential type" cos sqrt extremal polynomial bounded interval type Remez Levin
site:arxiv.org "sine-type" functions explicit perturbations zeros interpolation formula bounded Bernstein spaces bandlimited entire residue
site:arxiv.org "entire functions" extremal "prescribed zeros" Levin alternation extremal comb exponential type one slit
site:arxiv.org sharp Remez trigonometric polynomials circular arcs cosh extremal example entire function exponential type sharp constant
site:arxiv.org temporal quantum interrogation Rabi discrimination dark detuning state filtering three symmetric Hamiltonian exact discrimination known vs unknown sign phase shift frequency
site:arxiv.org one qubit "discrimination" "detuning" Hamiltonian binary discrimination frequency ensemble unknown signs optimal time quantum oracle spin sensing dynamical controls
site:arxiv.org "quantum signal processing" "cos" exact discrimination known rotations trigonometric polynomial many angles interpolation phases superchannels Hamiltonian phase estimation
site:arxiv.org exact quantum hypothesis testing coherent control distinguish unknown frequency signal plus minus alternative null deterministic Hamiltonian discrimination classification
site:arxiv.org time Hamiltonian simulation "continuous" phase discrimination one qubit rectangular pulse maximizes probability unknown frequency selective pulse time optimal Rabi resonance binary
site:arxiv.org "quantum signal processing" "continuous" minimum time optimal filter Hamiltonian amplitude response function readout detuning dynamics bound
site:arxiv.org "Hamiltonian" "unambiguous" metrology angle superposition channel comparison promise one qubit phase discrimination tests
site:arxiv.org phase channel polynomial achieves bounded norm trigonometric polynomial phase detection product filters zeros quantum query optimal tests QSP Fejer Riesz
site:arxiv.org quantum measurement probe parity detuning phase filters Bernstein maximum likelihood quantum phase estimation finite observation duration signal processing control
~~~

## Stability comparison

Try to saturate a common endpoint amplitude tolerance $\eta$ up to $\cos(W/4)$ with the same pulse family. Test at a quarter of the permitted tolerance as well as zero. For a launch budget compare a parallel apparatus allowed endpoint probabilities up to $10^{-4}$ with the ideal continuously mixed design at the registered setting. Include a detector bias allowance and the need for independent endpoint calibration.

~~~text
site:arxiv.org extremal functions interpolation two boundary values entire functions type nonnegative bounded cosine Bessel function sinc type maximum two endpoints interpolation theorem
site:arxiv.org "sine-type" norm "Bernstein space" interpolation extremal maximal recovery value constrained samples bounded by epsilon
site:arxiv.org minimax band-limited entire function worst case sample interpolation norm noise bound cardinal sine prescribed two samples bounded time
site:arxiv.org "selective" spin pulse profile equiripple minimax optimal control robust fidelity detuning time duration Dolph Chebyshev passband NMR
~~~
