# 78A · Can one of three counters light every time after a random change of basis?

1 January 2027 UTC · [Source bbf40276](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bbf402766456cd740d92034099f545925d75139e) · [Plan](../RESEARCH_PLAN.md)

## Test before calculating

[77Z](priceofquiet.md) can pay for all marks at two analyzers from a single wave. Change the actual basis on every scheduled launch. Three input paths pass through a fresh independent Haar-distributed complex three-port unitary, acting equally on every temporal, spatial, spectral and polarization mode in the resource. The field and any hidden seed are fixed before the choice. Each output registers if and only if its integrated action meets the same positive threshold on that launch. Allow arbitrary brightness, any unresolved coherence matrix, and any common threshold fixed before the choice. No later coordination or vetoes. Test whether the exact largest probability of one mark is $6/7$ for a rank-one field and whether mixed modes can do better. Include equality, blank and multiple events, two outputs, and separate thresholds as controls.

## Prior work and limits

* [Holst, On the lengths of the pieces of a stick broken at random, J. Applied Probability](https://doi.org/10.2307/3212956), abstract and indexing, is prior work on uniform spacings. Rank one is a uniform simplex, the ingredient in [the earlier selector](../COMPARISON.md). Counting exceedances there uses elementary inclusion and exclusion.
* [Defosseux, Theorem 1, type a](https://arxiv.org/pdf/0802.4183#page=3), [C. R. Math.](https://doi.org/10.1016/j.crma.2008.05.016), gives uniform interlacing eigenvalues of the minors for a fixed complex Hermitian orbit. [Coquereaux et al., §2, discussion of Schur's problem](https://www.lpthe.jussieu.fr/~zuber/MesPapiers/cmsz_JSM19.pdf#page=6), [J. Stat. Mech.](https://doi.org/10.1088/1742-5468/ab3bc2), recall the piecewise polynomial diagonal density. Use these as prior mathematics. Seek a uniform optimum for the event of exactly one threshold crossing.
* [Grånström, PDF pp. 43–47](https://3dhouse.se/ingemar/exjobb/hg-lic.pdf#page=43), public manuscript, studies how many real orthogonal triples a particular partial coloring can cover. [77Z's threshold references](priceofquiet-protocol.md), [qubit hemispheres](../Receivers/hemisphere-protocol.md) and [67P's heat test](brightest-protocol.md) cover related questions. An arbitrary assignment of colors, a rank-one field with postselection or a heat budget is a different premise. Searched backwards and forwards through these topics, using open texts and indexed excerpts. No priority inference.

## Conventional and numerical tests

Quantum comparator is exactly one photon, any state in the three paths, passive lossless mixer, no unobserved outcomes by design, nominal uniform end-to-end reporting efficiency .95. At most .015 harmful events per launch conditional on the past on each side, including calibration failures within gates, with .001 additional joint calibration risk. Keep every launch. If a ceiling below the protected reference survives, use 1,600 attempts with .001 conditional upper-tail risk and .95 power target. Assess which apparatus assumptions this actually tests. A digital setting list needs a separate discrepancy argument before applying a Haar result to it.

Check by independent complex matrix draws, integration over the known orbit law, a mesh of spectra and thresholds and held-out repeated or nearly repeated eigenvalues. Check analytic formulas to $10^{-8}$ where exact. Report sampling and mesh error separately and retain broken controls. Seed 78001.

## Search log

~~~text
classical optical threshold detectors Haar random interferometer exactly one click probability unknown brightness energy threshold random unitary single photon detector anticorrelation classical wave
site:arxiv.org noncontextuality maximum probability exactly one color random orthonormal basis Kochen Specker geometric coloring cap appleby complex rays qutrit threshold
probability exactly one component above threshold Dirichlet uniform broken stick one spacing given length maximum single hit coverage
Haar random conjugate Hermitian matrix diagonal 3 by 3 density Schur Horn orbital measure Gelfand Tsetlin honeycomb joints threshold distribution
site:arxiv.org distribution diagonal entries Haar unitary random U A U* 3x3 Horn problem piecewise density Duistermaat Heckman Schur Horn
site:arxiv.org Haar unitary measurement probabilities mixed states qutrit distribution exactly one value threshold caps avoiding orthogonal triples Gleason Kochen Specker
site:arxiv.org random single click threshold model detector unitary invariance light fields critical efficiency classical particle wave postselection hidden variables
maximal exactly one black vector random complex orthonormal basis Kochen Specker appleby threshold 6/7 optimal coloring Granstrom qutrit
"Kochen-Specker" "6/7" coloring maximal success threshold random basis qutrit Appleby fraction contextuality
probabilistic Kochen Specker maximum probability exactly one value 1 in random basis "coloring" complex projective almost all orthonormal bases
site:arxiv.org "Schur-Horn" "piecewise" Zuber 3 diagonal measure unitary SU(3) orbital density coordinates formula
site:arxiv.org uniform Gelfand Tsetlin pattern uniform orbital measure minor process Hermitian corners Baryshnikov interlacing eigenvalues
site:arxiv.org distribution Dirichlet exactly k components greater than x ordered uniform simplex broken stick inclusion exclusion largest spacing
site:arxiv.org contextuality single photon detectors classical threshold qutrit Haar Kochen Specker detection loophole approximate colorings incomplete coloring maximum fraction orthonormal bases
"Orbit measures and interlaced determinantal point processes" Defosseux 2008 DOI Theorem 1
"Schur's problem" Zuber SU(3) hexagon diagonal PDF formula maximum constant Horn projection density 3
"Kochen-Specker" probability random basis valid colouring all but fraction appleby north pole projection assignment orthogonal triad Kent Granstrom
"On the lengths of the pieces of a stick broken at random" Holst distribution equation DOI
site:arxiv.org 2026 optimal approximate Kochen Specker colouring fraction bases orthogonal triples high dimensions Appleby coloring qutrit
~~~
