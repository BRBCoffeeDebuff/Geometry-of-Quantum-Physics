# 61D · Which click tables can a monotone receiver produce from a classical pulse?

31 December 2026 UTC · [Source c60a9c57](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c60a9c573852f1a146d0eb81d8ebf5b2d293eeba) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Fix a finite list of nonzero positive two-by-two matrices in each laboratory. A setting $i$ delivers the scalar power $F(s)^\dagger H_i F(s)$ to the same local receiver. No setting gives it a separate label. Does pointwise monotonicity, with arbitrary time structure and unrestricted source energy, leave **exactly** the local binary tables whose hidden instructions respect $H_i\preceq H_j$? The sufficiency question requires a single fixed optical response per side that works for all instructions, including simultaneous equality constraints. No physical priority claim.

## Screen

* [Clauser and Horne, Phys. Rev. D 10, 526 (1974)](https://doi.org/10.1103/PhysRevD.10.526) give the no-enhancement assumption and an optical Bell inequality. Verified via [Larsson, J. Phys. A 47, 424003 (2014), §3.3, Eqs. 41–43](https://arxiv.org/pdf/1407.0363#page=25), [DOI](https://doi.org/10.1088/1751-8113/47/42/424003). Inserting any one polarizer cannot improve the conditional click probability relative to removing it. This is exactly one partial order considered here. Use the coincidence version in Eq. 42. Neither that restriction nor the resulting inequality is a discovery here. The 1974 typeset article was not verified directly.
* [Stanley, Discrete Comput. Geom. 1, 9–23 (1986), Definition 1.1 and Corollary 1.3](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf#page=4) gives the vertices of an order polytope as indicators of upward closed sets. [Brunner et al., Rev. Mod. Phys. 86, 419 (2014), Eqs. 17–18](https://arxiv.org/pdf/1303.2849#page=8), [DOI](https://doi.org/10.1103/RevModPhys.86.419), explain the convex combination of deterministic local tables, citing Fine. These supply the necessary direction. Neither constructs optical pulses.
* [Sajeed et al., Sci. Rep. 10, 13205 (2020), Tables 1–3](https://arxiv.org/pdf/1902.03197#page=4), [DOI](https://doi.org/10.1038/s41598-020-70045-7), study how particular optical devices emulate correlations with polarization control. Their settings, output conventions, detector physics and efficiency constraints differ. Here we ask about the entire all-pump binary table under a broad monotonicity hypothesis at a single selected output. There is no conclusion about controlling a particular commercial receiver.
* Search extended from optical tests to matrix order, monotone classification, later optical models and local polytopes. The matrix order test and Boolean use of maxima and minima are elementary. Limited indexing, preprint access and citation coverage preclude any conclusion about originality. The remaining task is an explicit sufficiency construction with physically positive power histories and a fixed local law. See also [60Z](profiles.md) for a special case.

## Checks fixed before construction

On the twelve local settings of [60Y](angles-filter.md) at A, enumerate the assignments, then try to recover every permitted one from explicit complex waves, using direct projections. Repeat with two independent rank-one analyzers and a fully open bucket, and with that bucket attenuated by 1%. Test duplicate and full-rank effects, a common unitary change of frame, and a deliberate failure of simple integration. Check positivity and the matrix order by trace and determinant independently of the eigenvector construction. Use $10^{-9}$ numerical tolerance away from accidental near equalities. Compare extremal scores with enumeration of all local binary assignments including forbidden ones. Keep energetic or timing costs visible.

The next optical test, **separate from this classification**, is whether the old no-enhancement comparison has a strict advantage over ordinary locality on all nine settings for the squeezed source. This first step concerns the possible class of records only.

## Search log

~~~text
optical classical waves reproduce local hidden variable correlations monotone detection response pulses time slots detector control polarization Bell inequalities blinding Lydersen
polarization fake state generator pulse control classical bright detector Bell test arbitrary local correlation efficiency loophole threshold six states
quantum theory order preserving deterministic local model Bell inequalities POVM effect "partial order" LOEWNER constraints noncontextuality logical Bell order polytope
order preserving functions poset probability mixture increasing binary assignments Stanley order polytope theorem vertex upper sets
Loewner order positive semidefinite matrix test rank one quadratic forms effect partial order optical polarization monotone detector temporal power
site:arxiv.org bright light detector control entanglement witness time dependent polarization local hidden model Bell state fake faked states arbitrary correlations 2025 2026
Clauser Horne 1974 No enhancement inequalities partial polarizer absent polarized CHSH coincidence ratio R with both analyzers removed optical Bell test Freedman 1972 derivation Eq
Bell test "no enhancement" nonideal analyzer multiple photons two mode squeezed vacuum polarizer removal inequalities CH single channel detectors no postselection
site:arxiv.org Bell no-enhancement Bell violations "analyzers" removed bound optical tests biphoton 2026 inequalities
monotone Boolean function monotone increasing classifier separating poset finite vectors upper set temporal profile sensor optical detector hidden variables isotonic extension multivariate dominance classifier
site:arxiv.org convex hull restricted locality Bell "no-enhancement" low efficiency assumption polarizer distribution polytope coincidence
site:arxiv.org Bell Clauser Horne 1974 no-enhancement for parametric downconversion effects Hong Mandel multipair detectors polarization control
2025 2026 "no enhancement" "Clauser" Bell assumption detectors inequalities fake polarization response
"Experimental consequences of objective local theories" "enhancement" 1974 Clauser Horne Eq. (4) (5) polarizer CH inequality pdf physrevD
Clauser Horne 1974 "no-enhancement" Eq (4) (5) no polarizers R(a,b) Clauser experimental consequences PDF
optical classical model "no-enhancement" Bell "polarizers" pulsed wave time detection threshold hidden local inequalities Bell no enhancement supplementary photocount wave model 2025
polarization faked states classical optical temporal pulses detector fake model Bell "no enhancement" order preserving Loewner photocount local realistic monotonic
finite poset effects "no-enhancement" nonlocality "Loewner" monotonicity general Bell local optical gated detector wave functional pulse classical polarization
"Corollary 1.3" Richard Stanley "filters" order polytope vertices pdf 1986 poset doi
R.F. Werner Bell inequalities local behaviors convex polytope local deterministic strategy review Brunner PRX 2014 Section II deterministic Bell correlations
~~~
