# 63C · How little time can a successful probe spend with the mark missing?

31 December 2026 UTC · [Source 9ab31e3a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9ab31e3a82aa7cb2c30fca49603ea3c98dfb0b40) · [Plan](../RESEARCH_PLAN.md)

## Quantity and prior art

Start with the stable set bit from [63B](borrow.md). Use the same arbitrary bounded coherent controls for both proposed frequencies, with no tag telling them apart. Measure the integrated probability of bit absence on each alternative, averaged with equal design weights. Compare to the absolute difference of probabilities of one final event. Test a product of the two integrals too. Does a finite protocol attain the lower bound? Does a known phase pulse approach it while restoring the mark?

* [Massar, Mitchison and Pironio, Eqs. 7–8](https://arxiv.org/pdf/quant-ph/0102116#page=5), [PRA 64](https://doi.org/10.1103/PhysRevA.64.062303), and [Mitchison, Massar and Pironio, Eqs. 5–11](https://arxiv.org/pdf/quant-ph/0105098#page=2), [PRA 65](https://doi.org/10.1103/PhysRevA.65.022110), track overlap changes against cost for photon absorption. They study lossy objects. Here occupation is reversible. [Interaction-free channel discrimination, Theorem 5.9](https://arxiv.org/pdf/2010.00623) uses a dilation-based interaction probability.
* [Belovs and Yolcu, §7.3 Theorem 7.4 and §7.4](https://arxiv.org/pdf/2301.02003#page=25) accumulate differences of Gram matrices and charge the squared norm entering an operation. [The adversary bound revisited, Theorem 1 and §5.2](https://arxiv.org/pdf/2211.16293#page=9) discusses the continuous limit. A short step with a phase difference only in the unmarked sector gives the same lower bound in this limit. Use that method as prior. Here the task is to realize the boundary with a specific Hamiltonian, normalize the full duration and examine strictness. [62S](offset.md) already has a one-sided integral of **amplitudes**.
* [Qubit gates using hyperbolic secant pulses, Eqs. 1–3](https://arxiv.org/pdf/1704.00803#page=2), [PRA 96](https://doi.org/10.1103/PhysRevA.96.042339), following Rosen and Zener and citing the phase-gate proposals, provide the exact cycle and detuning phase. Their experimental drive and relative two-state phase use conventions different from a spectator arm. The pulse is prior work. The check here is its continuous population cost against the overlap bound, including a finite cutoff. Selected preprint versions and journal links, no claim of priority.

## Prospective test

For $d=0.25,1.25$ and probe energy $0.75$ compare the square cycle with a real, single-cycle exchange proportional to the hyperbolic secant. Use half-width in dimensionless pulse units $2,4,6,8,10,12,16$ and bright fractions $0,0.1,0.25,0.5,0.8$. Primary design half-width 6, equal arms. Include a 10% amplitude error, an incorrectly centered probe, and a broken control disclosing the alternative. Evolve both hypotheses with DOP853 from an actually empty auxiliary at the finite start. Compare midpoint exponentials with step refinement separately. Check the analytic full-line profile and 32 independent unconstrained common control instances at seed 630301. Target $10^{-8}$ for inequalities and refined primary checks, with finite-window effects reported independently.

Estimate the integral by reading absence at a uniform random time on independent copies. Estimate plus probabilities separately at the end with a fixed analyzer. For the primary design target 50,000 launches per event rate and systematic rate error at most 0.001, using a simultaneous Hoeffding upper bound on the uncertainty. Quantify whether that precision separates the candidate from the square cost.

## Search log

~~~text
site:arxiv.org minimum product integrated occupation time wave function distinguishing phase objects single photon phase damage exposure query loss limits Mitchison Massar
site:arxiv.org lower bound minimum integrated excited state population Rabi quantum gate scattering spontaneous emission coherent control detuning phase gate
site:arxiv.org "Las Vegas" query complexity quantum state conversion cost overlap continuous Hamiltonian fractional queries
site:arxiv.org interaction free measurement lower bound damage phase object semi transparent quantum absorption minimal photons orthogonal Grover
site:arxiv.org Rosen Zener pulse exact integral time excited state evolution phases detuning sech complete return formula inverse scattering soliton
site:arxiv.org "minimum" cost integrated probability time spent in channel discrimination interferometer two arbitrary unitaries phase transition dwell time
site:arxiv.org sensing action exposure probability absorbed photons sample damage phase estimation integrated occupation time discrimination phase object
site:arxiv.org quantum metrology exposure cost probing target parasitic scattering two hypotheses time integral occupation ground state overlap
site:arxiv.org phase discrimination quantum sample complexity "Las Vegas" expected subroutine probability weighted Belovs Yolcu continuous query Hamiltonian 2026
site:arxiv.org "phase" "Las Vegas" quantum query unknown phase two complex unitaries 2025 exact solution lower bound
site:arxiv.org photon damage minimal absorption "Mitchison" discrimination semitransparent phase 2025
site:arxiv.org dwell time overlap identity Smith scattering phase delay cross states internal probability one resonance coupled temporal mode lossless
site:arxiv.org hyperbolic secant pulse analytical solution "tanh" Rosen Zener phase CNOT Economou two state time dependent
site:arxiv.org exact quantum query complexity Hamiltonian continuous time adversary method state conversion fractional cost 2026
~~~
