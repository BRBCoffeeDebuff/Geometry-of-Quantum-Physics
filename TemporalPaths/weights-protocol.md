# Note 20 · Prior work and comparison before computing

27 December 2026 · [Source 9923a50](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/9923a502918ea0221c5c2906321849382e123b63) · [Active plan](../RESEARCH_PLAN.md)

**Question.** For three or more output modes, hold one outgoing wave fixed and redistribute the rest losslessly. What can the unchanged port reveal about hidden shares if its entire local record is insensitive to that redistribution? Compare a tag prepared before the setting and available only on one channel with a tag testable alongside two different channels.

## Literature screen

Locations refer to public manuscripts. Journal links indicate published work. Screen included web and scholarly queries, reference chains from Gleason extensions to later analyses of additivity, from the fuse model back to the ratio characterization and Yellott, and from survival functions to Williamson transforms. Coverage is selective. I used search indexes and public texts, without exhaustive forward citation or paywalled searches. No priority claim.

| Work and exact location | Overlap and decision |
|---|---|
| [Saunders, Theorems 4 and 7](https://arxiv.org/pdf/quant-ph/0211138), Proc. R. Soc. A (2004) · [Busch, theorem on p. 1](https://arxiv.org/pdf/quant-ph/9909073), [journal](https://doi.org/10.1103/PhysRevLett.91.120403) · [Caves et al., Theorem 1 and first proof step](https://arxiv.org/pdf/quant-ph/0306179), [journal](https://doi.org/10.1023/B:FOOP.0000019581.00318.a5) | Existing operational and effect-based probability derivations. The comparison of a pair of effects with their sum is standard. Use only a scalar special case with a specified wave network. |
| [Zhang, §II, Definitions 6–7](https://arxiv.org/pdf/2603.06211), [journal](https://doi.org/10.1103/mqy7-s2db) | Normalizing the identity and demanding sums over every complete test are different assumptions. Explicitly retain the latter as a premise. |
| [Sassoli de Bianchi, end of §7.2 and Appendix Theorem 1, Step 1](https://arxiv.org/pdf/2612.07917), December 2026 preprint · [Earlier source map](../RELATED_WORK.md) | The race has uniform normalized lengths if it gives the stipulated rates at all splits, even for dependent lengths. Independent exponential lengths require stronger premises. This is prior work. Skip rerunning Kadri's single-measurement selector. |
| [McNeil & Nešlehová, Definition 3.1 and Proposition 3.3, Eq. 3.2](https://arxiv.org/pdf/0908.3750), [journal](https://doi.org/10.1214/07-AOS556) | Exact probability theorem needed. A joint survival function of the sum of nonnegative thresholds characterizes a uniform simplex direction independent of radius. Apply to *ratios conditioned on a detector tag*. No new probability characterization claimed. |
| [Moulton & Jiang, Theorem II.1, proof for each coordinate](https://arxiv.org/pdf/1809.04052), [journal](https://doi.org/10.1109/ICDM.2018.00050) | Exact same-seed overlap for two exponential minima, including a specified winning port. Use this as a bound for the response of a single observable tag. Their sampling problem does not require a physical meter. |
| [Colbeck & Renner, Theorem 1](https://arxiv.org/pdf/1005.5173), [journal](https://doi.org/10.1038/ncomms1416) | A comparison about side information with specific free-choice and quantum assumptions. Here there is one apparatus and one specified hidden race. Neither theorem about remote measurements nor any interpretation of free choice is required. |
| [Heinosaari & Miyadera, Eq. 1](https://arxiv.org/pdf/1402.4263), [journal](https://doi.org/10.1103/PhysRevA.91.022110) | An observable leaves open which compatible channel is realized. Include an explicit repeated-measurement control. |

**Remaining application.** Decide exactly when an extra reading at an untouched port could depend on the configuration of rival shares, and whether the same reading can pass that test at two ports. Bound the change for a fixed pair of settings. A common random seed across counterfactual settings in a calculation is unobservable. A difference of measured event rates would be observable.

## Test definitions

* Assume a normalized linear propagation map to orthogonal outputs. Demand one exhaustive record, no output on a zero field, and invariance of each port's probability under arbitrary redistribution and rephasing of the other fields at fixed local magnitude. Check how many assumptions the squared rule needs. Use binary analyzers, aligned trine, mixtures and a physical split of an output. Test the alternative proportional to fourth powers and a repeat measurement with different state updates. Require algebraic numerical agreement within $10^{-12}$ for ideal checks.
* For the tag test keep three physical residual modes and use the established minimum-ratio rule. Freeze the joint law of the shares and a binary pre-existing tag, independent of the settings. Record the event “port 1 wins and tag is set” on **all** launches. Use gain fractions $(.25,.65,.10)$ and $(.25,.10,.65)$. Hold out $(.25,.45,.30)$ and $(.25,.30,.45)$. The standard comparator is an isolated port with unchanged reduced state and readout. Its joint rate is constant for a setting-independent external tag and a mixer acting only on the other modes.
* Test tags $X_1<.10$ and $X_2>X_3$ with uniform shares. Check a noisy second tag with independent flip probability .10. Compare geometric area by polygon clipping with direct sampling by uniform spacings at $2^{14},2^{17},2^{20}$ draws per setting, seed 200019. Use independent sets for the settings. Reject an analytic prediction if clipping differs by $10^{-12}$ or more. For the Monte Carlo check use a simultaneous 99% two-sided Hoeffding band over all 36 cell estimates. Keep numerical, statistical and possible experimental errors separate. No new detector transducer is assumed.

## Query record

Search runs w8 and w11 used a scholarly index. Others used web search. Included unsuccessful and broad queries.


~~~text
w1  Born rule derivation beam splitter branching additivity splitting noncontextual amplitude detectors consistency fine graining qubit Gleason Saunders Wallace arxiv
w1  site:arxiv.org derive Born rule beam splitters equal amplitude splitting arbitrary weights non context additivity Cauchy Gleason POVM projective effect
w2  site:arxiv.org exponential race categorical Dirichlet hidden measurement ratios all gains converse uniform simplex Kadri Oliynyk probabilities outcome partition uniqueness
w2  choice probabilities determine distribution of utility differences discrete choice random utility additive error logits Yellott Luce common shift identification proof cdf arbitrary dependent shocks logit
w3  site:arxiv.org Yellott converse multinomial logit utility differences distribution identifies CDF all choice probabilities additive random utility Gumbel dependent
w3  "choice probabilities" "distribution of utility differences" identification logit CDF random utility discrete choice shock differences identification variation differences utilities all alternatives
w4  site:arxiv.org "Gumbel" consistency splitting merging choice alternatives min aggregation exponential race counterfactual coupling refinement max stable
w4  site:arxiv.org Gleason POVM qubit noncontextuality effects frame functions Busch Caves Fuchs Schack Born rule probability derivation beam splitter
w5  site:arxiv.org Gumbel max trick probability agreement two distributions shared noise correlated sampling coupling maximal Jaccard collision probability exact formula minhash exponential race
w5  site:arxiv.org exponential race joint probability counterfactual stability Gumbel max sum max p j p i q j q i shared gumbels coupling Oberst
w6  site:arxiv.org "race of burning fuses" outcomes converse uniqueness ratio Born rule exponential distribution arbitary dependence simplex influence
w6  site:arxiv.org qubit three outcome Born probabilities uniform membrane arbitrary splitting detector noncontextuality redistribution of amplitudes functional equation Gleason qubit ancilla
w7  site:arxiv.org stability Gleason theorem approximate Born rule finite precision epsilon POVM additive function Cauchy restricted interval simplex noncontextuality
w7  approximate additivity Cauchy bounded interval Hyers Ulam stability probability finite simplex restricted domain bounds local additivity
w8  site:arxiv.org "Born" quantum probability fine graining detector splitting branches no signaling invariant splitting modes Gleason beam splitter unitary amplitudes
w8  site:arxiv.org quantum probabilities noncontextuality unitary two outcomes split subspace derive Born rule measurement neutral amplitudes three dimensional
w9  site:arxiv.org Archimedean survival l1 symmetric sum survival functions simplex Dirichlet Williamson theorem McNeil Neslehova densities distribution
w9  site:arxiv.org Born rule race fuses outcome independence timing conditional hidden variables remote settings accessibility no signaling conditional hidden information context split measurement neutrality
w10  site:arxiv.org conditional quantum probabilities side information no signalling constraints quantum probabilities hidden variable Born extension accessible information contextuality Colbeck Renner
w10  site:arxiv.org quantum probabilities race exponential waiting times hidden variables record outcome mark context measurement fuses timing tests setting dependence
w11  site:arxiv.org "survival" "l1" Archimedean simplex joint distribution conditional ratios uniform proportions splitting conditional variables property neutral proportions Dirichlet
w11  "race of burning fuses" clock hidden timing no signaling information conditional probability proportion detector noncontextuality outcome
w12  conditional Born probabilities outcome race 'hidden' record conditional distribution competing rates side information invariant marked winner given rivals redistribution survival simplex Archimedean conditional
w12  site:arxiv.org generalized Luce choice axiom conditional information alternatives distribution same utility conditional probabilities invariance random utility dependence normalized simplex
w12  site:arxiv.org "burning fuses" race measurement noncontextuality hidden proportions invariant timing outcome
w13  site:arxiv.org consistent probability sampling maximal coupling joint distribution Gumbel two models overlap correlated samples discrete choices counterfactual Oberst
w13  site:arxiv.org Born rule deriving probabilities equal amplitude Saunders beam splitter noncontextuality additivity probability of one outcome other outcomes redistribution consistency split unitary
w14  site:arxiv.org quantum measurement instruments sequential single Kraus POVM same effects different disturbance repeatability Luders theorem qubit Holevo model measure and prepare
w14  site:arxiv.org measure prepare instrument identical POVM same statistics different post measurement states sequential repeatable qubit
w15  site:arxiv.org splitting beam quantum Born rule noncontextuality amplitudes strictly detector De Raedt Deutsch Wallace Zurek same probabilities alternative trine POVM outcome projective dilation squared norm splitting
w15  site:arxiv.org born rule quantum probabilities geometric derivation measure invariance arbitrary redistribution amplitudes other outcomes Gleason probability single projector function overlap
~~~
