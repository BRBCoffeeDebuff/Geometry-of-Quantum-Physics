# 63E · How soon can two gaps be distinguished if a mark must remain reliable at every time?

31 December 2026 UTC · [Source 80ab266d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/80ab266d9831f151452879fc0aab05fbff3da4eb) · [Plan](../RESEARCH_PLAN.md)

## Comparison before computation

Keep [63D](arc.md) and cap the down probability of the stable bit by $\eta\le 1/2$ under each hypothesis. Compare a complete record of absence probabilities with a phase-sensitive final decision. Derive the minimum duration for unit probability difference and a restored mark with ideal common instantaneous changes of basis. Test whether one down direction and two marked directions suffice. Try approximating the radial speed limit with a finite number of rotations. Separately, put a bound on the strength of any coupling across the two sectors. Charge all finite pulse time and avoid transferring an ideal guarantee to finite rotations without proof.

* [Mochon Eq. 9 and the Gram restrictions in 63D](arc-protocol.md), [63C](exposure-protocol.md) and [63B](borrow-protocol.md) cover accumulated cost, speed and reversible probes. [Optimally controlled quantum discrimination, Eqs. 1–4](https://arxiv.org/pdf/2007.09729#page=2), [PR Research 2](https://doi.org/10.1103/PhysRevResearch.2.033396), optimizes final trace distance with common control. [Selective spin pulses §4](https://arxiv.org/pdf/1810.07134#page=9), [PRA 98](https://doi.org/10.1103/PhysRevA.98.043421), has different targets. Our extra condition is a bound on occupation at every intermediate time and a mandatory restored bit.
* [Speed limits for leakage and decoherence, Eqs. 6–7](https://arxiv.org/pdf/1505.07850#page=2), [PRL 115](https://doi.org/10.1103/PhysRevLett.115.210402), bound leakage and fidelity loss. The elementary probability-current inequality is already in [62U](slope.md). A cap on loss constrains which projected Gram matrices are allowed, independently of a norm bound on the Hamiltonian. Selected preprints and citation searches only. No priority claim for the intersection of disks or any resulting specialization.

## Fixed checks

Use separation one, cap $1/4$ as primary. Also test $0.01,0.05,0.1,0.375,0.49,0.5$. Compare numerical minimization of the time integral with the proposed analytic switch, and fixed unitaries compiled in advance with independent replay on each input. Vary the number of steps independently. Retain comparisons with a free, unsteered response for the same duration and a complete read of both occupation histories. At primary cap use eight steering steps. Test a finite implementation by realizing common rotations with constant generators over distinct widths. Inspect interior populations, endpoint errors and the physical rate constraint. Include at least 128 random three-dimensional tests at seed 630501, accuracy $10^{-8}$ for ideal identities. No intermediate measurement feedback.

For the primary ideal comparison use final positive and down probabilities and a preselected random-time absence check on each hypothesis for each design. Allow 10,000 independent launches per rate, 0.005 systematic budget, total sampling risk 0.001 across twelve event rates. A random-time sample tests an average. Separately specify how to bound a peak experimentally when the coupling is bounded.

## Search log

~~~text
site:arxiv.org quantum discrimination minimum time with constrained population maximum probability ancilla qubit excited state time-optimal population cap controlled gates energy occupation
site:arxiv.org quantum speed limit "maximum population" excited state minimum time optimal transfer constraint intermediate population lambda system optimal
site:arxiv.org quantum metrology "population" maximal occupation single excited state counterfactual sensing finite time phase discrimination phase damage probability per channel query oracle
site:arxiv.org optimal rate distinguishability quantum trajectories measured populations fidelity derivative classical Bhattacharyya coefficient different Hamiltonian continuous time
site:arxiv.org quantum speed limit control subspace leakage population tolerance minimum time transfer bright dark states STIRAP limited maximum excitation
site:arxiv.org quantum quantum computation oracle Hamiltonian maximum instantaneous query probability minimum evolution time overlap Mochon state conversion
site:arxiv.org unitary discrimination quantum paths "interaction free" maximum instantaneous probability "weak trace" presence time
site:arxiv.org speed limits "population" "minimum time" maximum single excitation occupation quantum loss time optimal controls 2026
site:arxiv.org "intermediate state" "maximum population" optimal control bound resonant energy constraint lambda population transfer Stefanatos
site:arxiv.org "Optimally controlled quantum discrimination" quantum speed bounds Hamiltonian two possible fields protocols 2025
site:arxiv.org "leakage" "subspace" angle speed limit upper probability time occupation Hamiltonian operator norm Albeverio
site:arxiv.org "bound on the population" "intermediate" levels optimal protocols quantum control transfer loss
site:arxiv.org quantum algorithms memory limited query magnitude instantaneous query cost variable time adversary low subspace 2025
~~~
