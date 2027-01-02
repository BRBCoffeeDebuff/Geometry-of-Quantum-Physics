# 83S · Do the same quiet-port data have different limits for separable sources and compatible devices?

2 January 2027 UTC · [Source 326b2d8d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/326b2d8d2953f2aa6f748913ce2bd6cf838eedaf) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

Return to [83R](pairlabel.md). Assume exact dark vacuum and known independent photon efficiencies, zero false positives, untrusted binary tag on the signal, no energy cap and one signal mode. Keep the probabilities of tag and reference silence on direct launches, and double silence on return launches at one tap efficiency. Find the full attainable interval at fixed direct data, first for a joint label and beam, then for an originally separable pair. Include constructive realizations, limiting points and a calibrated thermal example. Count only these data. No assumption of complete tomography on either marginal.

## Prior work before analysis

* [Asbóth, Calsamiglia and Ritsch, p. 2 after the discussion of the auxiliary vacuum](https://arxiv.org/pdf/quant-ph/0411164#page=2), [published](https://doi.org/10.1103/PhysRevLett.94.173602), use the fact that a separable split with one input vacuum requires a coherent mixture in the other. [Holevo, Shirokov and Werner, Lemma 1 and Definition 1](https://arxiv.org/pdf/quant-ph/0504204#page=2), preprint version, allow probability measures over products in separable Hilbert spaces.
* [Kovtoniuk, Bohmann and Semenov, Sec. III A, Eqs. (17)–(23)](https://arxiv.org/pdf/2601.13869#page=3), [published](https://doi.org/10.1103/pknl-24xd), already give the classical convex region in terms of no-click probabilities at two sensitivities. Credit this curve and its tangents. [Fiurášek, Lachman and Filip](https://doi.org/10.1088/1367-2630/ac0b03), published, treat a related Gaussian-mixture boundary. The first observation here is conditional on a tag only in one arrangement. The other is a single unconditional frequency. The point is which input sources and measurement pairs could realize these data, including an arbitrary joint extension.
* [83R screen](pairlabel-protocol.md) covers apparatus and instrument compatibility. Searches also followed citations of the above works and looked for the discrete all-state region. Records in several databases are incomplete. Neither convex geometry nor a search miss warrants priority.

## Challenges and checks

Keep the primary squeezed family at $x=1/4$, $y=0.9$ for reference efficiency. Scan the signal efficiency down from 0.9 and try to break any claimed separation. Use $x=0.1,1/2,2/3$ for sensitivity. Start with the matched tap, then vary it within the range below the effective reference efficiency. Compare bounding curves with independent linear programs at several cutoffs, exact mixtures in finitely many sectors and coherent-state Poisson sums. Require $10^{-8}$ agreement on converged identities, check points near the unattained diagonal and show where a mean-only or square-root inference fails. No claim from exact silence about finite data. Carry forward a concrete comparison needing finite error control.

## Search log

~~~text
"beam splitter" "vacuum" input entanglement output if and only if classicality coherent state mixtures entanglement potential splitter nonclassical states
site:arxiv.org "nonclassicality" "vacuum" beamsplitter separable output implies classical input theorem Asboth Jiang splitter equivalence positive P
"no-click" "nonclassicality" "inequality" two detector efficiencies probabilities attenuation witness convex hull photon statistics Jensen
"no-click" "convex hull" "nonclassicality" optical measurements two attenuation settings coherent state bounds single photon
site:arxiv.org no-click probabilities attenuation two transmittances "classical" nonclassicality Lachman Filip vacuum click witness quantum optics convex hull
"no-click probabilities" "two" nonclassicality Jensen inequality photon number distribution beam splitter attenuator coherent states
"no-click" "linear programming" "photon number" detector decoy attenuation finite settings generating function convex probability sharp bounds
"vacuum probability" classical states transmission "no-click" beam splitter nonclassicality attenuation criteria Fiurasek quantum optics
"photon-number distribution" convex hull "attenuation" classical state click probabilities log convexity optical click detector inequalities
"no click" probabilities inequalities classicality coherence threshold photoelectric detection Chebyshev click correlation three attenuation settings optical state moment problem
"source entanglement" "measurement incompatibility" conditional no-click correlations beam splitter vacuum projection pure loss coherent measurements threshold photo-detection
"beam splitter" "joint measurability" coherent probabilistic vacuum conditional label threshold detector entanglement verification quantum channel marginals
"Nonclassical photocounting statistics with a single on-off detector" "Fock" quantum boundary convex combination 2026 follow up Kovtoniuk
"nonclassicality" "on-off" "two efficiencies" photon number Fock convex hull quantum region sharp bound probabilities binary detector
"no-click" probabilities convex hull Fock states optimal quantum "two" single detector attenuator bounds photon number phase insensitive discrete convex
"click" "Fock" attenuation efficiencies accessible region all quantum states two threshold detectors convex hull discrete Fock vertices
"vacuum" state attenuation photon probabilities convex quantum bounds Fock two transmittance on-off classical convex hull quantum boundary Klyshko
"separable" "beam splitter" "conditional" reference monitor entanglement detection separable explanation classical joint extension bosonic dark alternative detector
"entanglement potential" beam splitter coherent input theorem vacuum arbitrary pure product converse photon number separable infinite input Asboth
"infinite-dimensional" "separable states" barycentric integral representation Holevo Shirokov Werner separability product measure theorem
~~~
