# 83Q · Can two settings with on/off counters replace the entropy and tail checks?

2 January 2027 UTC · [Source 8f1d0342](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8f1d0342aae9c28843d28121cc077de602d50425) · [Plan](../RESEARCH_PLAN.md)

## Proposed change

[83P](mixedlimit.md) allows only separate marginal checks before the splitter and incurs a very large calibration burden in one construction. Permit simultaneous local vacuum tests on the same original pair, on a random subsample **instead of** the channel. Record both kinds of mismatch and the reference vacuum frequency. In the channel setting, keep measuring darkness but also tap the bright port with a second threshold detector. Can one bound the largest source eigenvalue and rule out separability without energy measurements, photon resolution, inter-copy interference or a model for high-number probabilities? The local device, isolated reference and optical mode constraints stay in place. Try matching the no-hit weight on the tap to the overlap of two vacuum questions in each total-number sector.

## Prior results

* [Bai and Chiribella, Appendix D, Fig. 6](https://arxiv.org/pdf/1711.10240#page=12), [published](https://doi.org/10.1103/PhysRevLett.120.150502), use the reference and dark detector for a device benchmark with trusted source. See [83L](darkprobe-protocol.md) and [83M](quietpurity-protocol.md) for related optical tests. The new target is source purity with an unknown local channel and two extra local vacuum tests, one of them using a weak fraction of the bright beam.
* [Nielsen and Kempe, Theorem 1](https://arxiv.org/pdf/quant-ph/0011117#page=2), [published](https://doi.org/10.1103/PhysRevLett.86.5184), provide the prior local versus global spectral comparison for separability. Only its largest-eigenvalue part is needed, for which there is also a one-line product argument. [Song and Bae, abstract](https://arxiv.org/abs/2605.18243), October 2026 revision, assume two-qubit entanglement and a pure steered state and conclude steerability. Here the original entanglement is unknown, and a single pure conditional outcome by itself would allow classical mixtures.
* Vacuum effects after passive attenuation are standard optical counting theory. The two subspace angles and Cauchy–Schwarz are standard. The conditional pure-component direction is related to [83P](mixedlimit.md). Searches included related citations and complementary terms for heralding, steering, phase conjugation, purity and on/off detectors. Several articles were visible only in excerpts and citation coverage is incomplete. No priority claim.

## Disproof and design

Preselect $x=1/4$, 100,000 independent uses in each setting, overall one-sided size at most 1% conditional on calibration. Use 99% or better sensitivity on the two direct detectors, 90% for a dark-port photon, and effective bright efficiency at least $1-\sqrt{1/(1+x)}$ with independent number-diagonal responses. Examine power at effective bright efficiency 0.106 for an ideal squeezed pair and conjugator. Include possible false clicks on vacuum up to $10^{-5}$ per detector in inference. Count every launch. Seek distinct limits on source mixing and separability. Check $x=0.1,1/2,2/3$ separately for sensitivity. Try unobserved bright pulses, a disconnected or weaker tap, loss, a hidden classical wire, and a dephased separable pair. Compare number-sector operator identities with splitter exponentiation to $10^{-8}$ and number-distribution predictions with direct summation. Use finite altered channels and independent source states. Retain failed controls.

## Search log

~~~text
"beam splitter" vacuum "source purity" conditional dark mode conditional coherent state joint vacuum heralded certification entangled source
"dark port" "vacuum" entanglement certification approximate two-mode squeezed uncharacterized channel phase conjugation reference energy
"quantum steering" "vacuum" "pure conditional" self-testing pure entanglement correlated source pure steered states photon pairs steering erasure
"pure steered state" "steering" two-qubit steering conditional states purity source quantum mixed entanglement pure state
"two-mode squeezed" robust certification "vacuum" photon number correlation one-sided channel source purity optical beam splitter reference
"two-mode squeezed" two measurements "self-testing" vacuum projection number basis phase sensitive single photon entanglement direct measurement
"phase conjugation" benchmark phase coherent states vacuum probability conditional purity channel test two mode squeezed Bai Chiribella
"pure state" conditional vacuum source certification entanglement input mixed Gaussian states local channel untrusted entanglement robust optical vacuum heralding
"two projections" sum projectors landau pollak cosine angle state verification robust vacuum dark mode optical eigenvalue bounds
site:arxiv.org "self-testing" "steering" pure states pure conditional states entangled continuous variable robustness one-sided device independent
"photon number" "steering" vacuum conditioned state "purity" heralding statistics two mode squeezed vacuum separability test
"photon number" sum "beam splitter" vacuum output entanglement certification vacuum purity conditional photon-number correlations dark port theorem
"beam splitter" "source" unknown quantum channel vacuum coherence entangled steering purification certification threshold detectors photon pair number correlation loss
"source purity" "two-mode squeezed" "threshold" detecting entanglement photon counting probability vacuum correlations non Gaussian two modes purity lower bound
"measurement-device" "two mode" entanglement verification photon vacuum correlation purity witness conditional idler singles on off detector measurement
"beam splitter" "vacuum" heralded purity certification source photon number correlations passive threshold purity witness entanglement dark state output coherent separable
site:arxiv.org "sum of two projections" Jordan lemma principal angles two projectors eigenvalues rank one operator Landau Pollak uncertainty
site:arxiv.org "self testing" "continuous variable" two mode steering certification vacuum photon number 2026 non Gaussian device independent optical
site:arxiv.org "upper bounds" photon number tail probability "threshold detectors" click no click thermal source attenuations photon statistics linear programming
site:arxiv.org "certifying" "single photon" beam splitter vacuum detector calibration population witness no click Sekatski non Gaussian benchmark
site:arxiv.org "purity" "entanglement" local purity entanglement separability criterion reduction criterion Nielsen Kempe disorder states
site:arxiv.org "conditional states" one pure steered state quantum steering rank 1 2-qubit steering robustness entangled
"optical" certification purity entanglement of formation vacuum populations dark modes joint measurements single copy entanglement verification homodyne
"phase conjugation" "quantum benchmark" 2026 Bai Chiribella squeezed state vacuum projection preparation verification inverse bosonic Gaussian channel fidelity benchmark
"no-click" "two-mode" "purity" entanglement optical threshold detectors entanglement witness photon pair correlation two measurements attenuation no clicks vacuum separability
"no-click" vacuum correlations attenuation power Jensen moment photon statistics detector non classicality optical single photon click beam splitter threshold detection click witness POVM
"entanglement witness" coincidence vacuum beam splitter source purity threshold detectors multiplexed two-mode squeezing source entanglement pair one photon no-click criterion
"beam splitter" photon "no-click probabilities" Hoder inequality no-click probabilities ratio detector thermal states attenuation Jensen proof
"continuous variable" "entanglement" source verification two intensity measurements vacuum quantum steering single setting post-processing detectors
"click detection" "conditional purity" entanglement probability attenuations beam splitter photon source correlation witness joint vacuum
"photon" "purity" "no click" phase conjugator one-sided untrusted channel vacuum conditional purity certification dark port self-testing
~~~
