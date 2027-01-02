# 83G · Can a local mark on the incident wave preserve action at bounded energy gain?

1 January 2027 UTC · [Source e026120b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e026120b6bfeb547f694e722fa9fd318dac444d7) · [Plan](../RESEARCH_PLAN.md)

## Question and conventions

Keep the free real field and the harmonic boundary action of [33G](../ActionScale/boundary-proof.md), using the causal half integral of [33H](../ActionScale/credit-proof.md). A candidate control acts linearly, preserves the action norm, is onto, and both it and its inverse respect every past deadline in these coordinates. No auxiliary outputs. Can a finite time gate of this kind have bounded energy amplification on all pulses? Is a sharp switch even defined on finite energy? For a smooth orthogonal matrix equal to a constant outside a fixed window, test whether the leading worst-case energy gain for histories supported on $[-L,L]$ in the causal coordinates is logarithmic in $L$ with coefficient set by a new minimum Dirichlet extension of the change in the control. Check whether a planar full turn contributes at least 2 to that coefficient. Contrast the canonical phase operation, a two-channel rotation and a control on a readout already made. No cost-free ideal window tag is assumed.

## Screen

* [Capmany and Fernández-Pousa, discussion after Eq. (7)](https://arxiv.org/pdf/0911.0657#page=7), [published](https://doi.org/10.1364/JOSAB.27.00A119), explicitly distinguish the optical approximation from exact positive-frequency modulation. A gate that complexifies two independent real channels does not by itself implement the positive-frequency phase.
* [Iula, Maalaoui and Martinazzi, Theorem 1.1](https://arxiv.org/pdf/1504.04862#page=3), [published](https://doi.org/10.57262/die/1457536887), address the critical half-derivative problem in one dimension. [Stegenga, opening definition and multiplier problem](https://doi.org/10.1215/ijm/1256047800), published, treats analytic multipliers on a disk with a full Dirichlet norm. Critical logarithmic cutoff estimates, boundary extension, Hilbert transform commutators and the operator algebra of multiplications are established tools. Do not claim new general results about those subjects.
* [Deng, Sun and Wei, Theorem 1.2](https://arxiv.org/pdf/2107.08521#page=3), [published](https://doi.org/10.1016/j.aim.2023.108979), give the sharp degree bound and equality classification on the line. [32O](../Receivers/leviton-proof.md) already treats the corresponding harmonic-disk argument and electron counting in a filled sea. Reuse the inequality. [58S](../OpticalStates/recordedge.md) concerns forcing a new wave to store a stochastic record. Here the operator transforms the incoming pulse and the input duration can grow.
* Searches included homogeneous Sobolev and Dirichlet multipliers, capacities and cutoff norms, causal unitaries with causal inverse, Hilbert commutators, older and later optical modulation work, and degree estimates. Did not locate this exact optical operator norm comparison in the sources examined. Several sources were searchable only by bibliographic records or partial texts. No priority inference.

## Checks and controls

Compare a constant rotation, a smooth nonwinding excursion, a compact full turn, an abrupt edge and a nonconstant rotation applied to the original field or its primitive. Use the same two real channels throughout. Derive the coefficient before simulation. Test a long plateau with a logarithmic taper against the predicted asymptotic coefficient and a separately computed control norm. Use direct spectral and real-space checks, refine the grid, report truncation, include a reverse or extra winding, and retain any failed convergence. Verify conservation of action to $10^{-9}$ for the ideal coordinate multiplier. Distinguish gain from absolute work at fixed input action, relative amplification from creation of energy without a source, and accessibility of arbitrary low frequencies from a finite optical bandwidth.

## Search log

~~~text
pointwise multipliers homogeneous Sobolev space critical order s p=n "constants" R^n Besov critical multiplier dilation cut-off logarithm
"homogeneous Sobolev" "multipliers" "constants" critical sp=n multiplier capacity functions homogeneous spaces
pointwise multipliers homogeneous Besov space "constant" critical multiplier constants Mazya Shaposhnikova homogeneous Sobolev capacity critical dimension only constants
critical Sobolev space sp=n "capacity" ball logarithmic cutoff fractional Morrey homogeneous dipole constant point capacity H^1/2 one dimension
causal unitary inverse causal time-varying operator L2 causal and anticausal must be memoryless nest algebra multiplication operator
linearly causal invertible unitary with causal inverse unitary operator multiplication orthogonal matrix nest continuous time signal system lossless modulation
energy photon number conservation time-varying optical phase modulation linear dispersive photons nonstationary media Bogoliubov causal inverse phase mask frequency mixing action
"commutator" "Hilbert transform" Multiplication function bounded Hankel operator zero if constant compact Hilbert transform commutator BMO Nehari
"phase modulator" photon number unitary energy time domain time dependent phase quantum light sidebands scattering causality phase modulator frequency conversion negative frequencies
"temporal" modulation "wave action" photon conservation nonstationary medium energy adiabatic time interfaces dispersion wave action theorem
fractional derivative phase mask temporal window minimum action optical modulator preservation lossless photon flux half order filter causal all-pass energy gain
pointwise multipliers homogeneous Dirichlet seminorm real axis Hilbert transform modulation sharp jump logarithmic divergence Sobolev $H^{1/2}$ trace 1d
"multipliers" "homogeneous" "consists of constants" Sobolev Sobolev multipliers Mazya homogeneous space functions capacity
"space of pointwise multipliers" "constants" homogeneous Sobolev spaces "only" Strichartz fractional order critical
critical fractional Sobolev capacity rings logarithm cutoff arxiv "s p" critical homogeneous capacity condenser R^n fractional parabolic
Moser functions H^{1/2}(R) fractional Trudinger Moser inequality logarithmic test function explicit arxiv Iula Maalaoui Martinazzi
"causal" "causal inverse" unitary operator nest algebra diagonal operators L2 continuous nests selfadjoint intersection multiplication operators
"unitary elements" "nest algebra" diagonal L2 multiplication operator projections nest algebra causal systems
"Quantum model" electro-optical phase modulator unitary negative frequencies one photon translation phase modulator Capmany Fernandez Pousa exact
"quantum model of electro-optic phase modulation" negative frequencies quantum scattering photon number arxiv time domain phase
pointwise multiplication "Hilbert transform" commute only constant commutator BMO coifman rochberg weiss Hardy Hankel real line
"multiplication operators" homogeneous function spaces "constant functions" Sobolev multipliers homogeneous fractional estimates
"positive frequency" photons "phase modulation" time domain quantum optical fields photon flux envelope approximations causal pulse shape
time dependent scattering optical modulator non conservation energy photon flux phase modulation time reversal time dependent temporal interface quantum squeezing negative frequency
asymptotic norm multiplier localized cut off critical Sobolev H 1/2 R growing support capacity logarithmic multiplier norm leading constant
"multiplication" "logarithmic" critical "capacity" Sobolev multiplier H^1/2 large interval norm cutoffs Bourgain Brezis Mironescu critical capacity Dirichlet
sharp leading constant capacity sp=n logarithmic condenser fractional Sobolev capacity multiplier local cutoff operator norm on increasing balls
"half-harmonic maps" S1 energy quantization degree finite Blaschke product half Laplace minimizers sharp Brezis arxiv
"fractional" "degree" "Blaschke" H1/2 maps S1 Brezis Nirenberg Douglas formula Fourier minimal energy quantitative stability arxiv
"multipliers" Dirichlet space multiplication operator norm capacitary estimate sharp growth log weight weighted homogeneous Besov local embedding Stegenga
"half Laplacian" 1D GREEN function interval logarithm formula critical fractional Dirichlet Green function Boggio explicit positivity log arxiv
"multiplication" "causal" plane waves time modulated media wave action conservation energy amplification gain bounded inverse frequency mixing photon number
quantum optical phase time modulation "wave action" invariant energy gain unitarity negative frequencies rigorous theorem pulse
bright pulse modulation winding energy amplification exact factor Dirichlet action optical temporal phase control photon number conservation time-varying
"Non-degeneracy and quantitative stability of half-harmonic maps" doi Deng Sun Wei
"fractional Moser-Trudinger"  "Martinazzi" Iula "critical points" doi differential integral equations Volume
"Multipliers of the Dirichlet space" Stegenga Theorem 1 pages DOI 1980
~~~
