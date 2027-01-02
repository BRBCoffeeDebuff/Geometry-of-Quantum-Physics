# 90T · What does one dim exit tell us about two individual readings?

2 January 2027 UTC · [Source 301b6d44](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/301b6d44191cc1cb0ab130e56bfc8a0d98c14b99) · [Plan](../RESEARCH_PLAN.md)

## Scope

Replace [90S](meterlimits.md)'s shutter by direct paired energy readings and measure only the difference output in the alternative setting. Does a single classical wave ensemble give both distributions? Test a simple one-sided inequality, then characterize full compatibility and the least unmatched mass for finite histograms.

## Screen and ancestry

* [Paul, Kamal and Qureshi, Optics Letters 45, 3204 (2020), (3), (11), (13)](https://arxiv.org/pdf/2003.04585) cover intensity, coherence and path asymmetry. [67F](twodark.md) already contains exactly the unsaturated lower bound at fixed total and uses a separate assumption about the cost of repeated marks. [90R](earlyfringe.md) treats a mean matrix. The underlying triangle inequality is prior mathematics.
* [Sperling et al., preprint, p. 2, classical model preceding Fig. 2](https://arxiv.org/pdf/1907.09836#page=2) use independent detector statistics conditional on the waves and a Poisson limit. [90J](README.md#research-record) allows much more general binary receivers. Here each output instead gives a known clipped energy on every launch, including the small one. The extra calibration needs a failure control.
* [Artstein, Israel Journal of Mathematics 46 (1983)](https://weizmann.elsevierpure.com/en/publications/distributions-of-random-sets-and-random-selections/) gives the selection-law theorem, restated in [Molchanov's lecture notes, Thm. 2.6](https://www.cemmap.ac.uk/wp-content/legacy/resources/molchanov_mc/lectures_sets.pdf#page=10). The latter location and the original abstract were accessible through indexed excerpts. [Unit-job scheduling with release times and deadlines](https://www.cs.utexas.edu/~plaxton/pubs/2008/icalp_scheduling.pdf) is a neighboring discrete application. Hall inequalities, flow cuts and interval scheduling are prior. I found no priority evidence for the optical combination. Aim for a simpler presentation and a precise detector boundary.

## Test fixed before simulation

Direct arm gives $(x,y)$, both energies clipped at one. Mixer gives the clipped energy $z$ in $(A-B)/\sqrt 2$. Select by a fresh fair coin, keep all launches. Assume complete linear matching and hard clipping. Compare a heralded single narrowband photon in the equal superposition with vacuum and two-photon contamination. For photon forecasts set $(p_0,p_1,p_2)=(.09,.90,.01)$, independent per-photon direct probabilities one half, difference probability .01, a common pre-choice erasure channel of transmissivity .8, and independent false signals .001 per recovered port. Force at least one counterexample to using only the lower mean and one with poor detector calibration. Check imbalance and missing outcomes.

Single primary event comparison at 500 launches, one-sided .005 risk. Direct high/low thresholds .81 and .01, difference threshold .25. Use an independently validated .03 allowance for upward systematic shift of the difference of event rates. Histogram optimization is diagnostic only. Check intervals against direct wave reconstruction including saturation. Compare an independently solved transport program to interval arithmetic over 100 random finite comparisons at $10^{-8}$, including unseen histograms up to 17 levels. Seed 90020.

## Search log

~~~text
classical interference dark port which way intensity difference square root fringe visibility inequality path predictability Hellinger distance single photon
classical wave test single photons anticorrelation difference intensity dark output interference nonclassical calorimetry sqrt inequalities
site:arxiv.org wave particle duality Hellinger distance Bhattacharyya visibility distinguishability interferometer two beams classical
site:arxiv.org complementarity classical optics intensity path difference visibility multimode two slit coherence inequality classical fields
quantitative nonclassicality wave particle duality two measurement settings direct double slit intensity fluctuations classical waves Sperling particle test interference inequality classical random waves individual measurements
random interval selection distribution inequalities containment capacity Artstein selection theorem countably intervals probability bounds coupling random sets one dimension
transportation problem interval restrictions marginal Hall Strassen random closed intervals containment Artstein theorem subset intervals
site:arxiv.org single photon intensity hidden variable distribution compatibility wave classical interference visibility calorimetric outcomes coupling optimal transport dark port
Artstein selection theorem random sets intervals subset equalities compact interval random convex sets Molchanov theorem 2.6 Artstein distribution 1983 DOI
Hall interval bigraph scheduling unit jobs time windows weighted interval maximum deficiency matching convex bipartite graph EDF overload min cut
site:arxiv.org Strassen theorem coupling deficiency failure probability marginal support optimal transport contextual fraction noncontextuality
~~~
