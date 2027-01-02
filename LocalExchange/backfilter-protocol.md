# 68N · What does approximate angular agreement predict for an unmeasured return?

31 December 2026 UTC · [Source 0c2a29bd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0c2a29bdf60ccf15dea03109043757f8f5582826) · [Plan](../RESEARCH_PLAN.md)

## Retain the known parts

* For a leak at the poles, the single-meridian finite-speed inequality is already [Il'in and Lychkovskiy, Thm. 1, (4)–(6)](https://arxiv.org/pdf/1805.04083#page=2), [IJTP](https://doi.org/10.1007/s10773-020-04458-5), with fixed input density and a moving projector, Hamiltonian zero. [Albeverio and Motovilov, Thm. 3.6](https://arxiv.org/pdf/2111.05677), [J. Phys. A](https://doi.org/10.1088/1751-8121/ac6bcf), bound the maximal angle in subspace evolution. Apply the former to a 70/30 preparation, 1% speed slack and .001 total pole transmission. State which hypotheses remain.
* [Galvão and Brod (2)–(3)](https://arxiv.org/pdf/1902.11039#page=2), [PRA 101, 062110](https://doi.org/10.1103/PhysRevA.101.062110), constrain three pure overlaps. [Russell, Prop. 3.6 and Remark 3.7](https://arxiv.org/pdf/1905.06223#page=15), [JMP](https://doi.org/10.1063/1.5115010), treat three equal-rank tracial projection correlations including dimension dependence. Traces here are divided by rank. Use these as prior work on triples.
* [Kribs, Mammarella and Pereira, Thm. 4](https://arxiv.org/pdf/1912.10100#page=3), [Operators and Matrices](https://doi.org/10.7153/oam-2021-15-38), characterize isoclinic spaces. Compare [this project's earlier common response assumption](../ProjectionGeometry/README.md). [Badea, Grivaux and Müller, introduction p. 2](https://arxiv.org/pdf/1006.2047#page=2), [journal version](https://doi.org/10.1090/S1061-0022-2012-01202-1), review norm convergence for alternating projections, going back to Aronszajn and Kayalar–Weinert. The moment step is standard polynomial majorization in the spirit of extremal moment bounds. Search included later speed limits and self-testing, synchronized correlations, sequential products and moment inequalities. Access to indexed and retrieved texts only. No priority claim.

## Remaining comparison before proof or sampling

Take three equal-rank filters $P,Q,M$. With equal illumination of the first, measure the three pairwise transmissions on separate runs. Bound the **unconditional** survival on going from P through Q and then through P, using these pairwise numbers alone, with no derivative bound or topological calibration. The intermediate filter is ideal projection with no rotation, dephasing or preparation of a fresh output. Compare against a filter which instead resets a pass into a shared direction. Try a sharp rank-independent upper bound by principal angles, the largest trace on a rank-limited subspace, and a quadratic majorant of the fourth power on $[0,1]$. Check attainability and the failure of bounds on individual modes. Do not call a standard wave effect a departure from quantum mechanics.

Target pair transmissions .25 and .745 twice, use one randomized attempt per launch, including failures, .002 systematic allowance on the final score, false rejection and miss below .001. Fix the rule before simulated trials. Compare with the exact symmetric case. Check direct propagation, an independent moment optimization on refined grids, a deliberately disturbed intermediate pass, common bases, finite leakage and zero coupling. Use seed 68014, $10^{-9}$ for identities and five standard errors on grouped diagnostic trials.

## Search log

~~~text
site:arxiv.org sharp triangle inequality principal angles subspaces overlap normalized trace Grassmannian chordal projection kernel arccos root inner product
site:arxiv.org triangle inequality "principal angles" Grassmannian symmetric gauge angles Neretin Thompson Li Mathias
site:arxiv.org distance normalized Hilbert Schmidt affinity square root metric angle arccos fidelity superfidelity subspaces triangle inequality
site:arxiv.org quantum speed limit projector expectation leakage angle time dependent Hamiltonian principal angles survival probability subspace bound
site:arxiv.org optical transmission bound known overlap projector triangle cross talk mode sorting finite precision angles principal angle gate infidelity
site:arxiv.org Grassmannian "overlap" "triangle inequality" subspaces three projections projection distance arcsin 2026
site:arxiv.org Hilbert space projections transition probability triangle inequality Wootters mixed states normalized overlaps subspaces quantum oblique angles sharp
site:arxiv.org Bures angle quantum speed limits distance Born probabilities classical distributions projective measurements Wootters statistical distance triangle Inequality
"projector" "quantum speed limits for adiabatic evolution" Loschmidt echo subspaces angles arccos overlap expectation
site:arxiv.org "quantum speed limit" "observable" expectation probabilities projector Mandelstam Tamm arcsin bound projection
site:arxiv.org "subspace" Albeverio Motovilov "quantum speed" distance main theorem angle operator norm
site:arxiv.org Grassmannian tri inequality normalized trace projection "arccos" angles subspace root mean square sines
site:arxiv.org quantum speed limit overlap projector time dependent rate population differential inequality projector arcsin leakage Hamazaki
site:arxiv.org "quantum speed limit" subspace "partial" principal angles mixed 2025 2026 endpoint leakage limit
site:arxiv.org pairwise overlap bounds three mixed quantum states Galvão normalized trace identical ranks projector overlaps
site:arxiv.org three state overlap bounds unmeasured overlap T cycle graph classical quantum coherence pure 3 states Galvao Brod
site:arxiv.org three projections overlaps trace polynomial inequalities projections synchronous quantum correlations pairwise tracial rank two projections fidelity elliptope
site:arxiv.org "overlaps" "rank" "projectors" "triangle" Hilbert Schmidt correlations quantum tracial overlaps Gram constraints normalized Hilbert Schmidt
site:arxiv.org overlap bounds equal rank subspaces projection quantum angles coherent optical modes distinguishability dimension independent overlaps
site:arxiv.org "synchronous" "three" "elliptope" characterizing quantum correlations projections Dykema Russell 3 binary outputs equal marginals
site:arxiv.org "overlaps" cyclic graphs quantum violations quantum bounds indistinguishability 3 states noncontextuality 2025
site:arxiv.org isoclinic projections equality three subspaces principal angles Ky Fan variational weighted sum eigenvalues overlap
site:arxiv.org "mixed" "overlaps" Galvão conjecture three overlap inequalities generalized state overlaps dimension independent proof
site:arxiv.org "overlap inequalities" spectral conditions mixed states cycle coherence proof Galvao Brod conjecture 2026
site:arxiv.org robust self testing qubit overlaps three projectors extremal temporal correlations tracial almost isoclinic projections Pauli matrices triangle saturated overlaps angle anticommutation
site:arxiv.org self testing trine measurements projectors synchronous correlations maximally entangled states three inputs robust measurements equal rank
site:arxiv.org self-testing weighted CHSH XOR three outcomes triangle graph projectors robustness tracial correlations elliptope extremal
site:arxiv.org approximate isoclinic subspaces projections inequalities triple principal angles stability transition probability nearly saturated
site:arxiv.org sequential self testing via overlaps measuring states relational Gram robustness qubit prepare measurements untrusted overlaps triangle
site:arxiv.org alternating projections rate of convergence moment bounds principal angle average contraction trace slow pole Friedrichs angle Kayalar Weinert
site:arxiv.org Ky fan "principal angles" orthogonal projectors eigenvalues sum singular values P+Q
site:arxiv.org sharp moment problems powers [0,1] first two moments majorant 3-convex extreme distributions two point upper bound
site:arxiv.org projection repeated measurement survival probability principal angles Zeno P Q P first second moment overlaps return Lüders
site:arxiv.org sequential product power projection transition probability trace after repeated measurements isoclinic subspaces
"Isoclinic Subspaces and Quantum Error Correction" doi
"The rate of convergence in the method of alternating projections" doi Badea
"3-convex" "moment" higher convex order discrete upper principal representation Karlin Studden 3 convex upper distribution two moments [0,1]
~~~
