# 85U · Can two pointer settings directly bound the sensitivity of the original residual model?

2 January 2027 UTC · [Source ab6bd216](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ab6bd21696447a985b9fc4fcf67b1a8cda7e43b0) · [Plan](../RESEARCH_PLAN.md)

## Originality and restriction

Use the uniform complex pair modulo overall phase of [Note 22](../TemporalPaths/record.md), the Fubini–Study distance on that ray sphere, and one fixed real shift $x$ with Lipschitz constant at most $K$ in that distance. No density, mean or upper support restriction on the shift. Compare the probabilities of the dark result after half a turn and after one full turn per unit of $x$. Ask for the **sharp** minimum full-turn result at fixed half-turn rate over every such map. No discontinuous threshold or external random seed. These are two instrument settings with the same underlying preparation and coupling.

* [Nakajima, Theorem 1.1 and §3.1, after Gromov](https://arxiv.org/pdf/1706.01258#page=2), [published](https://doi.org/10.2969/jmsj/78177817), gives the maximal distribution on the round sphere under the Lipschitz order. [Nakajima & Shioya, Theorem 1.8](https://arxiv.org/pdf/1801.01302#page=6), [published](https://doi.org/10.1016/j.aim.2019.04.043), relates this principle to isoperimetric comparison. The earlier [Note 22 screen](../TemporalPaths/record-protocol.md) applied spherical expansion to two threshold sets.
* The single-crossing argument for comparing expectations of convex functions at equal means is also standard, see [Ohlin's lemma in Wąsowicz's lecture](https://www.saske.sk/MI/confer/lsrf2016/StaraLesna2016/Wasowicz_ICRFT16_talk.pdf#page=11). Here the tested quantity is a second harmonic and the constraint fixes the first, with periodic folding allowed. Search included rearrangement, maximal variance and gradient constraints. Selected results only, no priority assertion.

## Frozen checks

Test balanced and .70 half-turn rates first, then .10 and .95. Compare a proposed optimum on the ray sphere to direct propagation of a pointer with Haar-distributed inputs, and test unrestricted, non-axisymmetric smooth maps and deliberately discontinuous changes. Separate quadrature refinement and random error. Check the small- and large-sensitivity limits and use a finite dataset example with errors on both rates. Try to remove the common deterministic map assumption. An ordinary integer distribution with any prescribed odd probability gives zero full-turn dark rate before errors. Standard wave theory with the prescribed shift uses the same two phase readings.

## Search log

~~~text
site:arxiv.org "Lipschitz" "sphere" isoperimetric domination iso-Lipschitz order distance function sphere maximum variance Nakajima
site:arxiv.org maximal variance function 1-Lipschitz round sphere rearrangement cap measure quantile extremal variance monotone transport
site:arxiv.org "observable variance" Lipschitz functions "sphere" measured metric space distance distribution maximal
site:arxiv.org "spherical rearrangement" Lipschitz modulus of continuity cap symmetrization Polya Szego sphere
"sharp" "Lipschitz" functions sphere prescribed mean maximum convex function clipped extremizer probability isoperimetric
site:arxiv.org phase field fixed mean spherical isoperimetric Allen Cahn minimum gradient constraint Lipschitz double well
site:arxiv.org Ramsey detuning criterion continuity sphere hidden variable integer phases dispersion visibility first second harmonic test
"maximal variance" Lipschitz functions sphere "distance" Gromov isoperimetry convex function observable Nakajima Shioya
site:arxiv.org "iso-dominant" sphere Lipschitz order distribution push forward rigidity maximum
"iso-dominant" "Nakajima" sphere distribution Lipschitz maximal variance metric measure
"Lipschitz order" maximal element sphere Nakajima Shioya Lipschitz pushforward Gromov measure S^n
"variance" sphere "Lipschitz functions" maximal variance isoperimetry Bobkov theorem extremal functions geodesic
"modulus of continuity" "spherical rearrangement" Lipschitz Baernstein Taylor sphere
"variance" "sphere" "Lipschitz" "extremal" Lipschitz measure metric space Gromov observable variance Poincare max
site:arxiv.org "iso-dominant" "sphere" Lipschitz rigidity
"optimal" Lipschitz sphere "convex order" rearrangement single crossing mean distance distribution Ohlin lemma convex functions
site:arxiv.org "Ohlin" crossing lemma convex order proof integral inequality mean
"Isoperimetric rigidity and distributions of 1-Lipschitz functions" arxiv
"The maximum of the 1-measurement" sphere arxiv Nakajima Theorem
"1-measurement" "sphere" Nakajima theorem metric measure isoperimetry maximum sphere
"Ohlin's lemma" convex functions distribution functions one crossing theorem arxiv
"maximal variance" "Lipschitz" sphere Shioya theorem distributions
"Isoperimetric rigidity and distributions" theorem 1.2 doi Nakajima Shioya
~~~
