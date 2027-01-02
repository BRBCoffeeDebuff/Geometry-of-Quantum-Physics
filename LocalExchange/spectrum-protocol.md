# 62F · Can the outgoing spectrum replace a map of the receiver?

31 December 2026 UTC · [Source 2c313d8e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2c313d8ec188ec8c335fd53683311d14c110fecc) · [Plan](../RESEARCH_PLAN.md)

## Question and prior work

Keep one initially occupied pure direction and a time-independent self-adjoint Hamiltonian. Let the complement contain arbitrary communicating modes, with energy defined by the full compression to that complement. Measure initial survival later and the first two **unconditional** outgoing spectral moments, relative to the initial mean. Ask for a sharp bound on the norm of the coupling to the initial direction. Compare with the same observations when hidden modes are degenerate or the readout misses internal interactions. Check finite and continuous spectra. Any statement of attainability over freely chosen spectra must be distinguished from synthesis for one given spectrum.

* [Giacosa, PRA 88 (2013), Eqs. 10–11](https://arxiv.org/pdf/1305.4467#page=3), [DOI](https://doi.org/10.1103/PhysRevA.88.052131), gives finite-time final energy densities and their relation to survival for a Lee model. [Facchi and Pascazio, IJGMMP (2012), Eq. 2.4](https://arxiv.org/pdf/1110.4216#page=2), [DOI](https://doi.org/10.1142/S0219887812600249), gives the short-time coefficient as the squared norm of the departing component of the generator. Both are prior observables. Use the strength as a ratio in frequency units when testing waves.
* [Full statistics of energy conservation, PRE (2015), theorem Eq. 6](https://arxiv.org/pdf/1503.07333#page=2), [DOI](https://doi.org/10.1103/PhysRevE.92.032115), controls exponential moments for two-time measurements. [Robust quantification of spectral transitions, Theorem 7, Eqs. 57–61](https://arxiv.org/pdf/2505.19904#page=7) controls leakage in a gap regime. [Multilevel Morris–Shore transformation, PRA (2006), §II](https://arxiv.org/pdf/1010.1235#page=2), [DOI](https://doi.org/10.1103/PhysRevA.74.053402), supplies the usual reduction of degenerate multiplets to coupled and dark coordinates.
* The [62E strength calculation](strength.md) used two prescribed entrance energies, one zero and one positive. The remaining question is whether survival and two outgoing moments alone replace the microscopic assumptions. Search included structured baths, emission spectra, perturbation theory, energy statistics and later transfer bounds. Access and citation checking are selective. No priority claim.

## Commitments

Decompose the coupling into components parallel and perpendicular to the emitted wave. Compare the resulting constraints with direct time evolution of arbitrary dense systems, rotations of a degenerate receiver and a continuum with an analytic solution or converged quadrature. Test signed frequencies including complete departure, a single detuned mode and one example with omitted interaction energy. Check exact moment predictions to $10^{-9}$. Separate discretization and propagation controls. Use the short-time coefficient only through its established limiting definition until a finite-time calibration is supplied.

For an example with nonnegative outgoing energies count center returns, and departures into a band of known minimum energy $\Delta$. Try a conservative joint-rate inequality with no upper bound on hidden energy. Reuse the 62E nominal rates as a comparator with 50,000 launches, two bias tolerances 0.005 and sampling radii 0.01. State the failure when negative detunings are possible. Conventional wave mechanics provides the transfer calculation and quantum mechanics the probability rule.

For the independent continuum check use the known infinite-chain propagator [Eqs. 2.6–2.8 of arXiv 1311.6298](https://arxiv.org/pdf/1311.6298#page=5), with a reflected source of opposite sign to make the boundary node vanish.

## Search log

~~~text
site:arxiv.org block operator Hamiltonian inequality off diagonal norm exact population energy moments subspace angle Riccati Davis Kahan detuned transition
site:arxiv.org "leakage" "first two moments" coupling Hamiltonian energy probability subspace mixing speed limits transition
site:arxiv.org quantum star graph central spin detuned coupling strength bound survival probability leakage arbitrary bath energy variance exact
site:arxiv.org block Hamiltonian leakage bounds gap nonperturbative optimal eigenvector angles operator Riccati subspace perturbation tan 2 theta
site:arxiv.org quantum speed limits Hamazaki observable conservation law joint covariance projection exact thermal transfer 2026
site:arxiv.org quantum bright dark transformation degenerate manifolds Morris Shore arbitrary N unequal detuning rank one central coupling multistate chain
site:arxiv.org spectral distributions inverse star graph arrowhead inverse eigenvalue state transfer fidelity spectral weights inverse Jacobi graph excitation
site:arxiv.org Feshbach projection formalism one discrete state couples continuum Hamiltonian reduced subspace arrowhead spectral distribution survival Friedrichs model leakage bounds
site:arxiv.org Fano Anderson emission spectrum finite times excitation central mode energy spread coupling size survival amplitude energy variance eigenvalues
site:arxiv.org wavefunctional full counting statistics emitted photon energy at finite time line width atom bath coupling conservation first second moment spectral distribution
site:arxiv.org degenerate bright dark states Morris Shore resonant two levels Rabi frequency norm exact "Morris-Shore" multiple parallel degenerate states
"Extension of the Morris-Shore transformation" DOI model Vitanov
site:arxiv.org leakage operator norm short time suppressed survival bound off diagonal spectral subspace sine theta exact rank one perturbation 2026
site:arxiv.org quantum Zeno time initial survival energy variance coupling atom spectrum emission measurement Facchi Pascazio Friedrichs
site:arxiv.org time energy squared moment transition probabilities spectrum decay variance at finite times emitted energies individual resonant levels survival
site:arxiv.org quantum decay exact model spectrum measurements emitted energy finite time width survival probability Friedrichs model Giacosa
site:arxiv.org sharp energy transfer spectral moments emitted photon Zeno time short time coupling strength bound Friedrichs widths line shape
site:arxiv.org survival probability Mandelstam energy variance sharp Fleming bounds short time initial curvature exact Zeno rank one
site:arxiv.org energy statistics interaction V Hamiltonian energy change distribution bound nonconservation full statistics 2026
"Energy uncertainty of the final state of a decay process" DOI Giacosa "energy"
"Full statistics of energy conservation in two times" DOI
"Facchi" "Pascazio" 1110.4216 Zeno time journal article doi
"Quantum Zeno dynamics: mathematical and physical aspects" DOI
site:arxiv.org semi-infinite chain tight binding surface site Bessel functions J_n J_{n+2} quantum walk continuous amplitude
site:arxiv.org continuous-time quantum walks infinite path semi-infinite one-dimensional lattice line Bessel boundary method of images probability amplitudes
~~~
