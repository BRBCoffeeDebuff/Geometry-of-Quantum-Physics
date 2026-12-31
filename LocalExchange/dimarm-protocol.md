# 66V · Do power ratios without coincidences fit a dim arm whose response stays fixed?

31 December 2026 UTC · [Source d1583ca4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d1583ca46575974bd3579c8a26837646c06a2ffb) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior

Drop the efficiency model of [66U](simplexloss.md) entirely. Use arbitrary two-bit outputs and allow any correlations. Keep the illumination of B fixed and change only A. Require a stable unconditional B marginal and the prescribed ratio among sole marks. How few coincidences are possible? Ask for a sharp finite tradeoff using just the records, then a separate consequence for arbitrary joint number responses probed by phase-randomized coherent states.

* [30N](../Absorption/locality-proof.md) already studies arbitrary local fields with settings of fixed total and forbids multiple events in its target. [30L](../Absorption/lamps-protocol.md) and [Grangier, Roger and Aspect, Eq. (7), Fig. 2](https://doi.org/10.1209/0295-5075/1/4/004) examine triggered anticorrelation. [Dada and Andersson](https://arxiv.org/abs/1108.0752) and the fair-sampling literature concern the dangers of conditioning. We allow changing total as the other arm varies. The stronger four-event bound sought here should follow from ordinary probability bookkeeping. No assertion of novelty.
* [Brida et al., Eqs. (1)–(3)](https://arxiv.org/pdf/quant-ph/0606201#page=1), [Optics Letters](https://doi.org/10.1364/OL.31.003508), write the joint on/off laws in the number basis. [Wang and Chau, Eqs. (1) and (4)](https://arxiv.org/pdf/2610.04581#page=3), preprint, give Poisson mixtures with general yields. Use the elementary shift of a Poisson weight by one. Public later searches on conditional statistics, local marginals, detector correlations and number tomography give no priority guarantee for the comparison.

## Test before computing

Coherent local means $(0,.5)$ as control and $(4,.5)$ as test. Vary A by an independent shutter after splitting. Use two independent groups of 200,000 launches, seed 66022. Register all four patterns. Check unconditional B rates across settings first, then the coincidence rate and the signed sole-mark score $D=P(A\text{ alone})/9-8P(B\text{ alone})/9$ at the bright setting. Reject zero on any comparison above .014 absolute, with adverse bias allowance .003 per contrast. Treat missing and off-time reports explicitly. These checks are one family.

Compare uniform complementary efficiencies from 66U with the sharp tradeoff and a deliberately global exclusive selector. Check the tradeoff independently by linear optimization over all four probabilities, target error $10^{-9}$. Try fixed total, weak B response and failed remote independence. Test the number-sector result at the original lower-power 70/30 setting with one-photon sensitivity .5. Keep this diagnostic separate from the direct finite test.

## Search log

~~~text
site:arxiv.org coherent state detector tomography Poisson product yields arbitrary multimode Fock basis probabilities decoy-state optical information processor coherent probes multiphoton tomography
site:arxiv.org fake Born rule single clicks double click events inequality threshold detectors nonlocality loss efficiency detection loophole photon number source independent detector statistics
site:arxiv.org joint calibration photon number yields detection efficiency measurement correlated random losses multiplexed on off detection anticorrelation local marginal classical beams
site:arxiv.org detector squashing probabilities randomized assignment double clicks local photon number measurements threshold detector Born law proportional number random one photon universal model
site:arxiv.org beamsplitter anticorrelation no signaling photon detection efficiency loophole hidden detector correlated loss local classical sources nonclassicality test conditional Grangier
site:arxiv.org Poisson point process size biased identity factorial Palm integration by parts one count Poisson Stein Mecke formula
site:arxiv.org 2026 local photon response efficiency detection anticorrelation single click exact postselection coincident nonlocal detector Born rule classical threshold power
site:arxiv.org "single" coincidence detection fair sampling efficiency no signaling marginals background conditional rates inequality post-selection local detection model
site:arxiv.org "single click" "coincidence" coherent local detector hidden variables fair sampling loophole efficiencies raw marginals bound optical power detector threshold
site:arxiv.org local no signaling raw counts singles coincidence quantum optics threshold model Malus law nonlinear power ratio no clicks inequality 2026
~~~
