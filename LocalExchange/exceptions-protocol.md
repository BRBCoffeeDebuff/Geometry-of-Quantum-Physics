# 61F · What fraction of local instructions must violate optical order?

31 December 2026 UTC · [Source 5941f8a7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5941f8a747281cffa8e00b6fa3acb9bf9b92688c) · [Plan](../RESEARCH_PLAN.md)

## Candidate

For the [nine-setting experiment](open.md) take the minimum, over exact local reproductions of all four cells at every setting, of the weight on pairs of deterministic cards where one or both sides would fire with a polarizer and stay silent when open. Establish a check for zero cost using the two open bits. Try to attain the lower bound from the old optical score. Test when it fails. Ordinary nonlocal tables have no admissible decompositions for this question.

## Screen

* [Clauser–Horne and Arvind–Mukunda](open-protocol.md) use per-draw no-enhancement. [D. Rodríguez, arXiv:1111.4092v50 (2014), Eq. 18 and §III A](https://arxiv.org/pdf/1111.4092#page=6) constructs violating local instructions with additional open-polarizer flags. This is direct prior work for the possibility in 61E, located in follow-up searches and added to that study. The cited version is a preprint, journal publication unverified. An example of a violating model does not minimize the exceptional weight subject to all our cell constraints.
* [Fine, PRL 48, 291 (1982)](https://doi.org/10.1103/PhysRevLett.48.291), see [Halliwell, Phys. Lett. A 378, 2945 (2014), Eqs. 1.1–1.7 and following paragraph](https://arxiv.org/pdf/1403.7136#page=2), [DOI](https://doi.org/10.1016/j.physleta.2014.08.012). For two binary settings on each side with consistent, nonnegative marginals the eight CHSH bounds are sufficient for a joint law. Apply only after checking positivity of each reconstructed block.
* [Abramsky, Barbosa and Mansfield, PRL 119, 050504 (2017), Theorem 1](https://arxiv.org/pdf/1705.07918#page=3), [DOI](https://doi.org/10.1103/PhysRevLett.119.050504) bound the contextual fraction by normalized inequality violations and obtain equality for a suitable witness. Here even the exceptional part is required to be Bell local, and the preferred part is subject to extra constraints on optical response. This is a different pair of sets. Normalizing a violation, minimizing a weight by linear programming and using a dual witness are standard. Citation searches in both directions are limited to indexed texts. No priority claim.

## Before calculation

Use the already computed three exact nine-setting tables. The design is retrospective. Test necessity and sufficiency of the order criterion on mixed local strategies by direct feasibility using 25 vertices, including singular cases with one or more empty open blocks. Optimize independently on 64 strategies and require agreement within $10^{-8}$ for the three primary tables. For a sharp positive result require an exact rational construction or an analytic existence proof with rational inequalities. Also retain a counterexample to a universal claim based on one score. Interpret the previous statistical rule for an upper null allowance on the exceptional fraction. Do not count this as an additional prospective test.

## Search log

~~~text
Clauser Horne no enhancement assumption fraction of enhanced events minimal probability bound hidden violation "enhancement" "local" inequality ER
minimum fraction hidden variables violating "no enhancement" detection loophole enhanced events CH inequalities detection rate Rodríguez
Fine theorem necessary sufficient conditional CHSH coincidence with no enhancement local hidden model Clauser Horne polarizers removed detection inequality no-enhancement probability polytope
site:arxiv.org no enhancement CHSH conditional event ready polarizer removed Clauser Horne "enhancement" detection probability sufficient inequality
site:arxiv.org contextual fraction CHSH "nonlocal fraction" linear program constraints minimum local nonlocal probability Bell fraction EPR2 2026
site:arxiv.org CHSH "minimum" relaxation local hidden variable assumptions fraction trials detection dependence signal causality contextual hidden order measurement monotonicity detector
no enhancement "enhanced" CH violations Rodriguez detection loophole no enhancement probability ensemble local hidden variables no detection efficiency paper arxiv
site:arxiv.org "contextual fraction" Abramsky upper bound violation theorem noncontextual fraction LP normalization
Fine 1982 necessary sufficient conditions Bell inequalities CH joint probabilities CHSH proof Halliwell fine theorem arxiv
site:arxiv.org Bell "fraction" CHSH inequality tight bound probability contextual binary 2x2 BFK maximal violation free fraction 2026
site:arxiv.org detection "enhancement" Rodriguez local model "no-enhancement" fair sampling probabilities enhanced instruction sets 2026
Rodríguez detection loophole "enhancement" event unpolarized coincidence probability "local" hidden Bell arxiv unpolarized contribution
"no enhancement" violation detection probability local model "unfair sampling" Rodríguez "enhancement" polarizing beamsplitter arxiv loophole JP
"Detection probability" "enhancement" "Rodríguez" unfair sampling in Bell inequalities 1111.4092 published doi 2025 2026 "minimum" violation
~~~
