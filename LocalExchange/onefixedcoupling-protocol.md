# 76X · Can one fixed coupling hide motion between perfectly exchanged labels?

1 January 2027 UTC · [Source ac3b633c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac3b633c4aa72728a6a1611bd6677eb1f23def7e) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim and prior results

Classical complex amplitudes of two resonant modes with total action conserved, no auxiliary. One autonomous polynomial Hamiltonian acts for a fixed positive duration. Test whether exact exchange of just one binary threshold on each arm for every phase and an open range of powers forces exact action exchange. Unlike [76V](betweenlines.md), count the entire operation as one autonomous coupling including the exchange. Check against a driven sequence of polynomial couplings and a single analytic Hamiltonian. If a statement survives, distinguish phase, amount and discreteness.

* [Hanßmann and Hoveijn, Lemma 3.2, Eq. (3) and §3](https://arxiv.org/abs/1704.02733), [JDE](https://doi.org/10.1016/j.jde.2018.11.021). The sphere and polynomial invariants of a resonant oscillator pair are standard. [Delzant](https://doi.org/10.24033/bsmf.2100), Bulletin SMF, and [Cannas da Silva, Thm. 2.1.2](https://people.math.ethz.ch/~acannas/Papers/toric.pdf#page=21) classify effective Hamiltonian torus actions, including a circle on a two-sphere. We will give the short area argument explicitly.
* Neighboring issues include [invariant hyperplanes](https://doi.org/10.1088/1751-8113/40/29/013), J. Phys. A, and [number-dependent transitions, Eq. (1)](https://arxiv.org/abs/2103.12041), [Science Advances](https://doi.org/10.1126/sciadv.abj1916). Infinitesimal tangency can enforce barriers. Our premise is only the pair of labels at **one time**, and the labels exchange places. Time-dependent controls were allowed in [76V](betweenlines.md). The [limited gain estimate](boundedresponse.md) did not assume polynomial dynamics.
* Search covered periodic Hamiltonians, time maps, resonant invariants, isochrony, linearization, couplers and trapping. Indexed sources, open manuscripts and some metadata only. No priority claim.

## Tests

Compare the usual lossless linear mixer with an exact quadratic exchange, additional nonlinear phase, nonlinear speed depending on total, and nonlinear couplings vanishing on the threshold surfaces. Try an analytic change of variables that preserves the labels, and check whether it remains polynomial. Use two independent descriptions of the dynamics, direct derivatives and a closed-form solution where possible. Test conserved action, phase invariance, a range of positive totals, near edges, a single total, both ports and inversion. Target numerical agreement $10^{-8}$ on held-out checks. Seed 76024.

One physical comparison for a two-level display with threshold one. Test exact action exchange by comparing two independently shifted grids as in [76V](betweenlines.md) on bounded inputs. Include a direct label check. For 4,000 trials, bias .005, one-sided .001 risk and .001 calibration risk, seek power .95 against .025 true double flags. Keep all events. Do not turn a successful finite sample of labels into a universal premise. Other variants are mathematical controls.

## Follow-up screen for finite precision

After the analytic control passed its fixed labels, ask whether approximation by an autonomous polynomial can preserve a large action error at arbitrarily low label error. [Fellhauer, Thm. 6.7](https://arxiv.org/pdf/1609.01940#page=14), preprint, gives convergence with derivatives on a cube. Use standard group averaging for symmetry and continuous dependence for the flows. This extension is an analytic check only. The four final queries were added after the main simulation.

## Search log

~~~text
Hamiltonian time one map invariant curve but not flow analytic transverse periodic points rational period isochronous integrable
invariant hypersurfaces under time map flow transverse periodic analytic Hamiltonian level sets iterate identity periodic map
polynomial vector fields invariant parallel lines Darboux polynomials upper bound degree invariant circles integrability
polynomial Hamiltonian systems invariant algebraic curves parallel lines circles Darboux degree bound
resonant two oscillators U(1) symmetry SU(2) classical invariant polynomial Hamiltonian reduction Hopf sphere actions total energy
two mode Hamiltonian polynomial invariant Fock sectors nonlinear beam splitter blocking transitions photon number barriers
nonlinear coherent states trapping finite Fock state interaction intensity dependent coupler polynomial barrier Hamiltonian
site:arxiv.org autonomous Hamiltonian embedding time-one map tangent to identity unique logarithm formal diffeomorphism
site:arxiv.org area preserving analytic Hamiltonian flow periodic points time map invariant circles isochronous centers
site:arxiv.org invariant submanifolds discrete time map flow invariant under continuous times condition
"1:1 resonance" Hopf map reduction invariant Hamiltonian normal form polynomial two oscillators arxiv
"1:1 resonance" invariants normal form reduction S2 Hamiltonian periodic orbits Hanßmann Hoveijn
"maximal number" "invariant" parallel hyperplanes polynomial differential systems Llibre
site:arxiv.org polynomial differential systems "parallel" "invariant" hyperplanes vector fields number
"exponential map" "formal" tangent to identity vector fields diffeomorphisms theorem arxiv Ribón
"analytic" "time-one map" Hamiltonian recurrent periodic points invariant curve autonomous rotation maps circle
"photon blockade" polynomial nonlinearities Hamiltonian finite photon-number subspaces Lingenfelter Fock state
site:arxiv.org resonant bosonic systems nonlinear two-mode coupling photon blockade trapping polynomial number-dependent tunneling
site:arxiv.org polynomial Hamiltonian isochronous equilibrium periods time map analytic center lines
"harmonic oscillator" "1:1 resonance" invariant algebra quadratic terms arxiv 2025 2026
Hamiltonian circle actions on S2 moment map range area period only two fixed points Hamiltonian Duistermaat Heckman sphere dimension two theorem Karshon
"periodic" "polynomial" Hamiltonian circle actions commuting harmonic oscillator homogeneous isochronous nonlinear oscillator reduction sphere
"bounded" polynomial Hamiltonian isochronous potentials classification commuting oscillator invariant total action linearity momentum map
Hamiltonian S1 action C2 commuting Hopf action rigid linear toric manifold sphere linear period area action
isochronous Hamiltonian systems polynomial positive definite potential periodic everywhere rigidity growth energy period planar
"periodic" Hamiltonian flow S2 constant period area difference extrema Hamiltonian moment map oscillation
"Duistermaat-Heckman" "two-dimensional" symplectic sphere Hamiltonian circle action area weights Karshon
classical nonlinear beam splitter complete transfer all powers two mode Hamiltonian perfect swap nonlinear couplers discrete dimer
"Hamiltonian circle actions" "2-sphere" area weights action period symplectic Delzant classification 1988 theorem
"symplectic toric manifolds" "two-dimensional" interval sphere Delzant theorem moment polytope
"polynomial" Hamiltonian flow commutes with S1 action symplectic C2 homogeneous "periodic" globally periodic integrable
"isochronous" "1:1 resonance" oscillator Hamiltonians linearize periodic nonlinear normal form
"nonlinear directional coupler" complete transfer power independent coupled mode equations switching symmetric perfect
site:arxiv.org "time-one map" Hamiltonian finite periodic analytic conjugacy invariant circle flow autonomous surface
"The 1:1 resonance in Hamiltonian systems" Hanßmann DOI invariant lemma
Delzant 1988 Hamiltoniens périodiques images convexes application moment Delzant theorem numdam DOI
Hamiltonian circle symplectic "area" "length" moment polytope Duistermaat Heckman measure theorem
"periodic" flows Hamiltonian time maps "finite order" analytic conjugation circle action symmetry polynomial integrable arxiv
"Time-one" Hamiltonian diffeomorphism autonomous surface periodic points entire circle Hamiltonian map criterion
site:arxiv.org Bernstein polynomials approximation Ck multivariate function derivatives convergence theorem on cube
approximation compact group invariant polynomials C1 Haar averaging derivatives equivariant vector field Hamiltonian
approximation polynomial autonomous Hamiltonian flows differentiable convergence compact sets Gronwall polynomial vector field approximation
analytic Hamiltonian approximation polynomial finite time maps symmetry preserving group averaging dynamics class density
~~~
