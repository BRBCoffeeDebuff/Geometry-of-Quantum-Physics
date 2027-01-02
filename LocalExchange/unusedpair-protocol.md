# 88V · Which changes on the other two paths suffice to enforce projection symmetry?

2 January 2027 UTC · [Source 34a63544](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/34a635441201b505c0f623948493cd2ee545b01d) · [Plan](../RESEARCH_PLAN.md)

## Comparison

Keep the two three-path frames and joint tagged response of [88T](threerays.md). Work in coordinates relative to each frame, using Bob's analyzer ray up to common phase. Replace the symmetry assumption by invariance tests on the two coordinates **other than the tag**. Compare arbitrary delay phases alone, real mixing alone and their combination with a fixed balanced mixer. Test the cost of comparing two analyzers of identical projection. A second version permits a single phase on any chosen superposition of the other two paths. Distinguish testing a matrix from trusting equivalence of its implementations.

## Prior art

* [Garner et al., New J. Phys. 15, 093044 (2013)](https://doi.org/10.1088/1367-2630/15/9/093044), [discussion of projective phase groups, p. 5](https://arxiv.org/pdf/1304.5977#page=5). [Garner, Müller and Dahlsten, Proc. R. Soc. A (2017)](https://doi.org/10.1098/rspa.2017.0596), [§3, branch locality](https://arxiv.org/pdf/1412.7112#page=4), discuss leaving states invariant on an unoccupied branch. Compare [Hardy on ontic indifference](https://arxiv.org/abs/1205.1439), [published version](https://doi.org/10.1142/S0217979213450124). Here the premise concerns probabilities of records jointly with a remote tag. We do not assume an unchanged hidden state.
* [Ivanov, Torosov and Vitanov, Phys. Rev. A 75, 012323 (2007)](https://doi.org/10.1103/PhysRevA.75.012323), [§III B, Eqs. (21)–(22)](https://arxiv.org/pdf/0712.1272#page=4), give the single generalized Householder operation between two vectors exactly. Treat this transformation as prior. [Bouland and Aaronson](https://doi.org/10.1103/PhysRevA.89.062316) analyze the universality of fixed beam splitters, [Hamada](https://doi.org/10.1098/rsos.140145) counts fixed-axis rotations. Ordinary two-mode synthesis by delays and balanced mixing is known. The question here is the error and failure cases of applying a small set of such comparisons to the six separate probability functions.
* Searched branch locality, empty paths, unitary stabilizers, Born-rule derivations, phase masks, fixed rotations and optical synthesis. Reviewed earlier [53H](../OpticalStates/disjoint.md) on disjoint switches. Public sources and selected texts only. No priority claim.

## Checks

Require an explicit finite sequence, exact lower bounds if claiming minimality, and a bound valid for small per-comparison error. Check each removed operation separately using a nonnegative table that keeps both no-signalling marginals, or prove it unnecessary. Compare explicit complex propagation with the target through $10^{-10}$, including endpoints and unknown phases. Retain controls that expose analyzer history or leak calibration settings. State what has been assumed about the apparatus and whether this actually reduces assumptions.

## Search log

~~~text
site:arxiv.org Born rule derivation "stabilizer" unitary groups invariance transition probabilities stabilizer of ray unused modes detector implementation no disturbance
site:arxiv.org phase group general probabilistic theories branch locality beamsplitters phase transformations unoccupied branch interferometry quantum measurement phase subgroup
site:arxiv.org derivation Born rule unitaries act on orthogonal complement unchanged states measurement probabilities noncontextuality measurement detector unused paths Hossenfelder phase gates
site:arxiv.org locality quantum measurement derivation probability no-signalling local unitary invariance measurement context Wallace Deutsch Born weights unused ports interferometer
site:arxiv.org quantum foundations phase group generalized probabilistic Hardy locality empty paths phase transformations relativity interferometers branch locality 2026
site:arxiv.org no influence unoccupied paths beam splitter Born rule single particle remote unitary invariance unused probes derivation locality Nenashev
site:arxiv.org Mach Zehnder interferometer two balanced beam splitters universal two mode unitary transformation arbitrary SU2 phases constructive
"branch locality" phase group "interferometer" single particle which path probability Garner Dahlsten inherent quantum interference locality phases
"branch locality" "phase group" "interferometer" Hardy Garner single path invariance unused subspaces empty arm locality quantum theory no signalling
site:arxiv.org "Born rule" local causality Mach Zehnder beam splitters single particle probability Born rule derivation local optical network no signalling contextuality outside modes independence beam splitter
site:arxiv.org phase shifters Mach-Zehnder universal linear optics two mode phase decomposition Clements Reck off balance errors exact support MZI
site:arxiv.org 2026 universality phase mask single beam splitter imperfect reflectivity exact incomplete mixing rotation SU(2) number turns Lowenthal rotations threshold
site:arxiv.org "Born" no signalling "noncontextuality" causal history measurement projective effect probabilistic derivation Saunders measurement context transformations
site:arxiv.org "stabilizer" measurement effects homogeneous spaces probability transformations No restriction maximal stabilizer transition probabilities Gelfand pair quantum mechanics Galley
site:arxiv.org quantum householder transformation generalized complex map arbitrary vector to another single phase state preparation formula Ivanov Vitanov
site:arxiv.org "Hardy" "Ontic indifference" unoccupied branches operation projective quantum state invariant optical paths Spekkens psi epistemic
site:arxiv.org optical quantum foundations empty path phase shift remote steering probability measurement "ontic indifference" stabilizer projector conditional outcome
site:arxiv.org "Gleason" optical Born rule derivation "stabilizer" subgroup projection symmetry empty paths unitary invariant probability envariance conditional qutrit
site:arxiv.org "generalized quantum Householder" state transfer arbitrary states phase shift minimal pulse sequence unitary reflection overlap
site:arxiv.org minimal number rotations two fixed axes SU(2) state transfers Lowenthal Hamada spinor phase plates minimal operations
~~~
