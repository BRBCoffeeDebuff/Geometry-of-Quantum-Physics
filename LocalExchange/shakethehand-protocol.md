# 86R · How well can a continuous shared phase coordinate two counters after a private phase shift?

2 January 2027 UTC · [Source f778a962](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f778a9629f2d3108069a75d86342f910834f4f5d) · [Plan](../RESEARCH_PLAN.md)

## Prior theorem and proposed instrument

Replace the finite label in [86Q](nextsplit.md) by a uniform phase available to the second receiver, with a known independent random shift hidden from that receiver. Its only shared input is through that noisy phase. Allow the first receiver arbitrary side information correlated with the original hand. For a fixed split and specified marginal rates find the least double rate under arbitrary local response, including reversals. Test whether a single split suffices and whether a programmed finite list of shifts is safe.

* [Baernstein, pp. 33–37](https://doi.org/10.1080/17476938908814351), Complex Variables (1989), gives the circle rearrangement theorem. [Christ & Iliopoulou, Theorem 1.5, Eq. (1.18)](https://arxiv.org/pdf/1808.08368#page=5), [American Journal of Mathematics](https://doi.org/10.1353/ajm.2022.0032), explicitly allow three functions with values in $[0,1]$, replacing them with centered intervals of the same masses. Credit the extremal theorem including randomized responses. [De et al., pp. 1–2](https://arxiv.org/pdf/1701.01485#page=2), manuscript, place Gaussian thresholds under noninteractive simulation. [45K](../OpticalStates/quietshare-proof.md) optimizes mutual information over coupling laws. Here the phase channel is prescribed.
* [58B and neighboring noisy angle tests](../OpticalStates/noisyangle-proof.md) address common-input support and shifted Gaussian readers. [86N screen](fewthresholds-protocol.md) covers prior beam splitter comparisons. Searches included optical detector noise, subsequent rearrangement results, noninteractive agreement and phase jitter. Selected full texts, excerpts and abstracts, including citations. No priority claim for the optical consequence.

## Precommitted comparison

Balanced split, direct counting without recombination, common marginal target .475. Independent uniform perturbation between minus and plus .10 turns, applied only in one arm. Compare an ideal continuous distribution, no shift, a whole turn of randomization and a finite equally spaced digital implementation. Hold out an asymmetric .70/.30 splitter, .75 efficiency and a triangular shift density. Use analytic overlap, independent small-circle exhaustive optimization and direct draws. Include a perfectly shared bypass and higher harmonics as controls. Tolerance $10^{-9}$ for analytic formulas, separate discretization, seed 8618. Compare [86O's](ninecuts.md) benchmark with 0.001 pairs, dark probability .0001 per counter, 95% efficiency. Primary 50,000 independent balanced gates. Bound A and B below, both above at total .01 using exact binomial limits, allow .001 absolute error per field and separately .002 total variation in shift law. Reject only if the lower coincidence bound exceeds the upper count limit. Report a sufficient sample and what a physical calibration must measure.

## Search log

~~~text
site:arxiv.org "Riesz-Sobolev" compact connected abelian groups circle arcs extremizers probabilities rearrangement
Baernstein convolution rearrangement inequality on circle symmetric decreasing functions integral arcs theorem
site:arxiv.org "rearrangement" noise stability "circle" spherical caps noninteractive simulation noisy phase maximal anticorrelation two events
site:arxiv.org "non-interactive simulation" circular distribution torus correlated random variable noise stability Borell spherical threshold
site:arxiv.org sharp coincidence probability phase jitter "single photon" classical wave local detector model shared phase beam splitter
site:arxiv.org optical threshold detector "phase noise" anticorrelation single photon classical beamsplitter experiments phase time threshold hidden variables
site:arxiv.org single-photon "phase jitter" detectors classical hidden phase wave detector beam splitter anticorrelation coincidence calibration
site:arxiv.org noise stability sphere symmetric decreasing kernel wrapped gaussian circle caps minimum joint probability opposite threshold
site:arxiv.org "common randomness" noisy phase circular random variables non-interactive agreement distillation periodic phase synchronization binary
site:arxiv.org "circle" spherical rearrangement "polarization" kernels nonlocal spheres Baernstein equality cases convolution probability symmetric decreasing
"Inequalities of Riesz-Sobolev type" Christ Iliopoulou "Theorem" circle arxiv arcs spectral
"Convolution and rearrangement on circle" heat equation symmetric decreasing rearrangement extension nonlocal circle inequality Baernstein arcs
site:arxiv.org "spherical rearrangement" correlated probability optimal noise operator spherical caps kernel north pole two functions
site:arxiv.org "classical" "single-photon experiment" event based phase simulations single photon anticorrelation detectors phase memory
site:arxiv.org classical "anti-coincidence" "phase" published wave anticorrelation model beam splitter Grangier threshold
site:arxiv.org detector "common randomness" noise stability circle "noninteractive" sphere agreement by shared Gaussian signs
site:doi.org "Inequalities of Riesz-Sobolev type" "Abelian" American Journal Math Christ Iliopoulou
site:arxiv.org circle "symmetric decreasing" convolution rearrangement "Baernstein" circle theorem Cabré periodic
site:arxiv.org "randomness" "circle" maximal antipodal probabilities two events fixed marginals phase correlation classical synchronized clocks click
"Convolution and rearrangement on circle" "Theorem" polarization circle strict kernels functional inequality Cabré
"Inequalities of Riesz-Sobolev" "10.1353" Iliopoulou DOI compact connected groups published
"randomization" local detector phase noise injection coherent classical correlations noninteractive simulation noise spreading "circle" disagreement lower bounds
site:arxiv.org "maximal correlation" detector phase scrambling perturbation beam splitter classical wave coincidences threshold anticorrelation added phase diffusion reference
site:arxiv.org "correlated" spherical noise binary phase detector disagreement noise sensitivity lower bound rearrangement variables outputs arbitrary noise
site:arxiv.org "Riesz-Sobolev" "noise stability" circle polarization exact stability Baernstein noise injection non-interactive
~~~
