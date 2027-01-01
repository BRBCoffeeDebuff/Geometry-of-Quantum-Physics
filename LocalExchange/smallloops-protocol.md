# 72R · Do small square loops determine the phase for every rectangle?

1 January 2027 UTC · [Source 68fd6fb8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/68fd6fb8ea2be39965a0d42624bbb7ce6aea77b9) · [Plan](../RESEARCH_PLAN.md)

## What will be tested

[72Q](areatest.md) assumes the Weyl law. Start further back with two local strongly continuous one-parameter unitary groups, each calibrated additively within its own family. Require only that the commutator around each of a sequence of shrinking squares return a separating reference state to its own ray. No value is assigned to the phase. Does the signed area rule for arbitrary rectangles follow? Try replacing exact return with errors smaller than every power on that same input, using a compact coordinate and a rarely occupied cut. Identify the remaining free scale. The proposal concerns dimensionless pulses, with no detector action assumed.

## Prior work and limits

* [Fulsche and Galke, Eq. (1) and following display](https://arxiv.org/pdf/2308.02078#page=5), [JFAA](https://doi.org/10.1007/s00041-024-10140-9), give the alternating bicharacter of a projective representation of a locally compact abelian group. See also [Baggett and Kleppner](https://doi.org/10.1016/0022-1236(73)90075-X), JFA, abstract consulted. This supplies the area law once the projective representation exists. The starting data here are two separate groups and one vector tested only on squares.
* [Witten, p. 12](https://arxiv.org/pdf/1803.04993#page=12), [RMP](https://doi.org/10.1103/RevModPhys.90.045003), explains why the vacuum separates local operators given cyclicity in a disjoint region. The operator implication of an exact vector identity is standard. [Bagarello, Inoue and Trapani, Prop. 2.6 and Remark 2.7](https://arxiv.org/pdf/1110.6543#page=5), [JMP](https://doi.org/10.1063/1.3660682), cite counterexamples to deducing Weyl relations from an infinitesimal commutator. We test actual unitaries on a separating state.
* [Bonneau et al., periodic boundary condition on p. 4 and §5.3](https://arxiv.org/pdf/quant-ph/0103153#page=4), [AJP](https://doi.org/10.1119/1.1328351), and [angle uncertainty at a cut, Eq. (2)](https://arxiv.org/pdf/quant-ph/0506238#page=2), [J. Phys. B](https://doi.org/10.1088/0953-4075/39/9/C01). Compact-coordinate failures and sensitivity to boundary density are old. The target comparison is a faithful input matching the entire small-square expansion yet failing at a held-out finite rectangle.
* [Zhao et al., Eqs. (2)–(3)](https://arxiv.org/pdf/1912.02449#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.124.190503), and [a subsequent photonic test, Eqs. (1)–(2)](https://arxiv.org/pdf/2505.03290#page=2), arXiv version, compare opposite orders of displacements and use the Weyl phase. A controlled inverse sequence with a bypass suffices here. See also [the earlier loop search](areatest-protocol.md). No advantage in metrology is claimed.

I screened semigroup commutation, group multipliers, approximate commutator tests, optical angular uncertainty and subsequent phase experiments. Some texts were available only as abstracts or indexed extracts. The exact implication may be elementary folklore. No assertion of priority.

## Comparison set before calculation

* Use a unit circumference circle and the line as control. Translate by s and apply a phase ramp of slope minus t. On the line the phase is $-st$. A cut on the circle can change the result. Use position density proportional to $\exp(-1/(x(1-x)))$ on the unit interval, and uniform density as an edge control. Check a separating purification analytically. Compute the four pulses directly on wave arrays, independently integrate the predicted dark probability and refine sampling separately from spatial error. No estimate of a scale from the held-out counts.
* Take positive squares of sides $2^{-j}$ for j from 1 to 6, their orientation reversals, and both signs of the phase. Use spatial grids 256, 1024, 4096 and a separate quadrature. Require absolute probability agreement at final resolution within $10^{-6}$ and preserve a high precision estimate when cancellation makes direct floating point output unreliable. Test a nonseparating packet, a broken additive drive and a commuting pair. Check a finite grid of square sizes against the exact theorem.
* Hold out two equal-area rectangles $(s,t)=(1/4,2\pi)$ and $(1/2,\pi)$ with a bypass phase of $-\pi/2$. The line predicts zero dark fraction for both. The compact model predicts zero then one half for symmetric density. This also compares two ordinary optical phase masks and translations. Only the second rectangle is primary. With independent binary launches at 128 and 1,024 repetitions use 128 for orientation only, reject the registered line model at a dark fraction of at least .25 for the larger run. Demand each risk below .001 with absolute systematic error at most .02 per probability including losses. Seed 72018 and five standard errors plus two counts for the simulation. Independently calibrate the pulse group rule, translation, ramp, reference phase, boundary population, aperture, path interference and readout. No claim about real light moving in an additional time dimension.

## Search log

~~~text
Weyl relations one parameter groups commute up to phase bicharacter Heisenberg projective representation R2 multiplier theorem
square commutators U(t)V(t) Weyl relation equal parameters weak Weyl pair commute one parameter groups
commutativity of one parameter groups unitary operators commute for each same time parameter implies pairwise commute
projective representation locally compact abelian groups multiplier bicharacter Kleppner Mackey R^n Weyl operators theorem
commutation relations group commutator displacement closed loop area geometric phase gates quadrature measurement
site:arxiv.org projective representations R^n twisted translation bicharacter canonical form Weyl relation
same time commutation of semigroups implies commutation of generators commuting semigroups
site:arxiv.org commutator phase Weyl operator displacement superposition coherent control geometric phase area metrology
group commutator one parameter strongly continuous unitary groups identical parameters commute sequence converging to zero
rectangular loop same parameter unitary groups "Weyl" "bicharacter" continuous multiplier on vector space
operator commutation C0 semigroup U(t) V(t)=V(t) U(t) t=s operators commute for all t s
"Multiplier representations of abelian groups" commutator map theorem Kleppner Rn alternating bicharacters mathematical physics
site:arxiv.org Bargmann multiplier theorem Weyl Heisenberg representations bicharacter symplectic abelian groups
site:arxiv.org Reeh Schlieder theorem vacuum separating local algebra bounded operator vacuum
site:arxiv.org geometric phase coherent displacements area square loop Weyl commutator measuring commutation order bosonic
Quantum switch quantum gates measuring commutation phase space displacements Weyl canonical commutation relations photonic experimental scaling 2026
site:arxiv.org "quantum switch" "displacements" geometric phase Weyl relation experiment 2025
site:arxiv.org Weyl system continuous commutator bicharacter projective representation "Heisenberg" multiplier Fulsche
site:arxiv.org Witten notes vacuum vector separating Reeh-Schlieder entanglement quantum field theory
site:arxiv.org weak commutation relation Weyl forms unbounded operators Nelson counterexample CCR
site:arxiv.org strong convergence commutator formula Trotter group commutator simulation unitary loops error commutators
"is a bicharacter" "Kleppner" multiplier symplectic group commutator Theorem 2
"Surpassing the Global Heisenberg Limit" "switch" published journal DOI experiment 2026 displacement area
"Quantum harmonic analysis on locally compact abelian groups" bicharacter Fulsche arxiv Weyl Heisenberg
testing twisted commutator verification unitary groups state dependent approximate Weyl relation self-testing scale diagram approximate commutation
single parameter family canonical commutation relations equal arguments Weyl pairs U(t) V(t) exp(t^2) commutator
state dependent stability approximate Weyl relations self testing continuous variable quantum systems 2026
"commutator" "commute" one parameter unitary groups commuting near the identity common dense subgroup cocycle
quantum optics geometric phase simulation closed regions loops displacement tests scalar commutation group infinitesimal unitary square
angle angular momentum Weyl commutation compact support discontinuity states boundary angle operators commutator periodic translations
site:arxiv.org angle operator angular momentum Weyl commutator branch cut wave function boundary Canonical commutation relations
site:arxiv.org relation Weyl operators quantum mechanics circle momentum angle periodic position semigroup failure translation
site:arxiv.org nonintegrable Weyl relations dense domain exponential counterexample Schmudgen Fuglede Nelson commutator unbounded
small commutator loop exact asymptotic vanishing all orders faithful state Weyl relation counterexample state-dependent commutation
quantitative Reeh Schlieder separating state norm costs approximate operator detection uniform bound local vacuum
quantum switch measuring Weyl commutation operator area periodic phase space torus rotor group commutator
approximate Weyl commutation state dependent errors propagating words tracial norm lower bound self-testing twisted commutator
site:arxiv.org momentum interval boundary conditions standard CCR Weyl unitary translation coordinate interval [0,1] example angle circle momentum Bonneau
site:arxiv.org "angle" "angular momentum" uncertainty boundary wavefunction Barnett Jackiw intelligent Pegg
site:arxiv.org angle operator quantum circular variables discontinuity 2pi sawtooth on a circle Weyl algebra
"commutation" "Weyl" torus circle momentum translation boundary interval bounded position canonical pair periodic repair generator
~~~
