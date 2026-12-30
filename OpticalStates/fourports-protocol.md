# 45F · Can a passive split extend the cancellation law to strong paths?

30 December 2026 UTC · [Source a6d673e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a6d673ec48e87e52acdb39de505c62ab03051ab3) · [Plan](../RESEARCH_PLAN.md)

## Question and originality

Fix the list $X$ already entering a selected output. In [45E](darksum-proof.md) a dark-test argument determines the ideal single-lamp rate $p(t)=q(\sqrt t X)$ for $0\le t<1/4$ as a constant times $t$. Here $t$ is power transmission before a detector and the amplitude calibration is independent. Drop exclusivity, perfect efficiency and a prescribed photon number. Can one deduce the global single-port rate and joint records by comparing different output **groups**? Assume an unconditional joint record exists in each splitter experiment. Test which subset unions must have the same probability as the corresponding unsplit light fraction, independently of detector count. This is a physical comparison across apparatuses.

* [Grangier, Roger and Aspect (1986), p. 174, Eq. (7), Fig. 2](https://doi.org/10.1209/0295-5075/1/4/004) and [Sekatski et al., Eqs. (1)–(2) and Appendix B](https://doi.org/10.22331/q-2022-12-13-875) are prior on anticorrelation and source characterization. See [30L](../Absorption/lamps-protocol.md) for the local quantum vacuum argument and [the original instrument comparison](../PhaseRouting/FollowUp/experiments.md). Quantum one-excitation kinematics give exclusivity directly under ideal conditions. [37K](split-proof.md) uses a different score and a sharp energy premise.
* [Sperling et al., Eqs. (1)–(3)](https://doi.org/10.1103/PhysRevLett.118.163602) consider a multiplexed detector, including arbitrary responses to a coherent state. Compare [click statistics inversion, §III](https://doi.org/10.1103/PhysRevA.110.023717) and [39H](pairs-proof.md) on counts of possible yes answers among receivers. Related work includes [recent thresholds from two detectors](https://arxiv.org/abs/2506.18391). The question here uses unions of actual records on the same launch. No assumption of independent stations or effects linear in energy.
* Ordinary union inequalities, inclusion-exclusion, frame-function arguments and multinomial optics are known. Search included output coarsening, optical tests of single excitation and subsequent splitter work, with some access limited to excerpts. No claim of priority.

## Frozen comparisons

1. Try two equal outputs, two arbitrary ones and three or four equal outputs. Separately impose union consistency at each sibling split and between arbitrary groups with the same input. Seek the fewest ports within this class and a **finite** list of physical settings. Include silence and multiple events. Test stability under bounded calibration error and compare direct attenuation with a splitter. Try to construct a grade-two alternative passing two-way comparisons but failing a larger joint test. Identify exactly which premise changes for a coherent threshold or multiphoton source.
2. Check analytic relations against probability linear programs on the full binary outcome strings, including asymmetric alternatives. Refine attenuation lists separately. Seek sharp constants for propagation of coincidence bounds. Compare a one-excitation state, vacuum admixture and independently delivered two excitations with the same mode, independent dark pulses, dead time and loss. Target $10^{-8}$ for resolved count identities.
3. Primary readout is four equal ports at total transmission one, probability of at least two recorded clicks. Compare a single incident photon to a mixture with 10% two-photon contamination and otherwise one. Per-photon efficiency .80 and independent dark probability .002 per port, .005 aggregate bias each, midpoint cut, one-sided size and miss below .01. Include all trials. Distinguish a source diagnostic from a fundamental test.

## Queries

~~~text
1 site:arxiv.org absolute probability Born rule detector splitting equal outputs additivity fine graining measurement click probability beam splitter probability qubit
2 site:arxiv.org splitting click detector probability invariance beam splitter blank coincidences hierarchical photon number multiplexing tree Sperling
3 site:arxiv.org HBT anticorrelation single photon beam splitter Grangier Roger Aspect 1986 detector coincidences click loss classical inequality dark count analysis
4 site:arxiv.org single photon statistics Hanbury Brown Twiss photon number bounds from no click multiplexed adaptive source certification detector tomography two detectors
5 site:arxiv.org additivity under beam splitting derivation Born rule Feynman Sorkin equal weights detector multiport spatial split passive probability model
6 quantum measure Born rule derivation from balanced splitting probabilities attenuation consistency independence photon counts
7 site:arxiv.org single photon click anticorrelation quantitative approximate bound distance single photon state uncalibrated multi photon attenuation detector loss fair sampling no postselection
8 site:arxiv.org consistency click count blocking grouped outputs coarse graining exchangeable detection beam splitter multiplexing click tree measurement single photon overlaps
9 site:arxiv.org Hanbury Brown Twiss benchmark single photon source click autocorrelation empty joint multiphoton model-independent Sekatski 2022 coincidence
10 site:arxiv.org detecting photons click detector split binary tree single photon certification permutation symmetry spatial multiplexing Sperling theoretical model loss
11 site:arxiv.org probability measure coarse graining quantum verification single quanta rare events coincidence exchangeable splitting additivity beam splitters Born rule
12 site:arxiv.org frame function splitter Born rule optical coarse graining preserved probability addition splitting device noncontextual detector joint outputs reconstruction
~~~
