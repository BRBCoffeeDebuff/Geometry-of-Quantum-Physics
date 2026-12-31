# 64O · What must one delay preserve for a color label to destroy a timing beat?

31 December 2026 UTC · [Source 5eb804f9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5eb804f967fddf0600ed96b589662ce02faddf93) · [Plan](../RESEARCH_PLAN.md)

## Screen and gap

Take two nonoverlapping, translated frequency bands. Record one color label and the time modulo the beat period on the same mark. Compare closed and open recombination with a common delay and a calibrated phase compensation. The object to preserve is the mean **tagged clock histogram**, summed over exits. This is stronger than [64B's time-integrated splitting](colorcost.md). Test whether sharp color forces a uniform beat clock even for a nonlinear record, using only the two alignments of one delay. Start with exact phase steps on two modes. Keep errors from finite bands separate.

* [Kiukas, McNulty and Pellonpää, Proposition 1, Eq. (1)](https://arxiv.org/pdf/2011.07239#page=2), [Physical Review A](https://doi.org/10.1103/PhysRevA.105.012205), already bound each off-diagonal coherence by the classical overlap of the other marginal's distributions. [26R](../Fields/chords.md) treats equal mixtures and the entire classical record. Take quantum joint-measurement complementarity as established. The gap is whether a much more restricted physical balance of recorded means can force a corresponding conclusion without already assuming a positive operator for every event.
* [Van Enk, Eqs. (37)–(40)](https://arxiv.org/pdf/1705.09033#page=5), [Physical Review A](https://doi.org/10.1103/PhysRevA.96.033834), gives the time-dependent spectral measurement by a filter and time windows. [Qu et al., p. 2](https://arxiv.org/pdf/1905.01823#page=2), [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.123.243601), discuss physical color erasure. A filter label is not an independent measurement of a sharp deposited energy. [Earlier harmonic counterexample](../OpticalStates/fourcopies-proof.md) concerns path sums.
* Searches followed the compatibility, time-frequency optics and phase-law references, earlier ideas and indexed later work. Only accessible papers or excerpts. No priority inferred. The mean balance at a time gate must account for the physical delay even if the output totals do not.

## Prospective design

Take equal input action in the two modes, band separation one in angular units, common square spectral envelope of full width .2 and independent relative phase. Fold time modulo $2\pi$. Use relative arm phase $2\pi/3$ between the two carriers. Compensate at one carrier or the other. Compare a quadratic filter and clock with a model that draws the color and clock independently conditional on the incident field. Give both identical time-integrated label rates with symmetric confusion 0, .01, .10, .50. Include a delay equal to half a beat as a control. Check the first harmonic after three attenuations, and try to prove absence of every nonconstant harmonic at zero error.

Generate the closed outputs by two balanced couplers and the open ones by keeping the arms separate. Compare analytic circular moments with quadrature to $10^{-10}$ in the exact two-mode operation. Refine the within-band grid separately for a literal delay. For the primary .01 case compare the real first moment of the blue tag, centered at the middle arm phase, closed minus open, with compensation at red. One launch gives the cosine on that tag and zero otherwise, even for a missed launch. Use 50,000 independent single-excitation launches per configuration, seed 64015, fixed relative phase zero. Challenge tagged balance for an absolute difference above .04 if the total calibration bias is at most .005. Distinguish detector power, label leakage, time jitter, losses and mode errors. Other checks are diagnostics.

## Search log

~~~text
site:arxiv.org time frequency joint POVM energy resolving single photon detector timing visibility interference distinguishability overlap energy resolution photodetection
site:arxiv.org joint measurability POVM time energy covariance phase number sharp observable smearing joint distributions coherence matrix Hellinger
site:arxiv.org energy time resolved photodetector photon interference temporal beat visibility distinguishability two frequencies spectral response joint detection
site:arxiv.org trade off coherence incoherent observable joint measurability Bhattacharyya coefficient phase energy observable Hadamard product
site:arxiv.org time and frequency resolved photon counting spectroscopy single photon simultaneous measurement uncertainty Gabor transform detector time of arrival energy
site:arxiv.org two color single photon interference which frequency measurement temporal quantum beats color erasure detector efficiency visibility 2026
site:arxiv.org measurement of single-photon arrival time frequency POVM Propp van Enk filtering spectrogram time energy resolution 2026
site:arxiv.org Kiukas "coherence" "incoherent" joint measurability structure matrix phase observables Hellinger
site:arxiv.org "Hellinger" "coherence" joint measurability POVM maximally coherent phase Pellonpää
site:arxiv.org which path information interference visibility Bhattacharyya coefficient measured distributions optimal erasure general measurement two slit
site:arxiv.org time resolved energy coherence tradeoff photodetectors two frequencies photon spectral response oscillations energy spectrometer POVM 2025 2026
site:arxiv.org number-phase joint measurement coherence phase matrix compatibility phase observable theorem Busch Lahti energy phase space sharp marginal
site:arxiv.org two-color spectrometer "time-dependent spectrum of a single photon" energy detection uncertainty 2026
site:arxiv.org Born rule derivation balanced interferometer single delay photon joint time frequency measurements functional equation parallelogram optical coherence spectral fringes
site:arxiv.org deriving Born rule from beam splitter interferometric phase sinusoidal visibility higher harmonic phase covariance superposition principle
site:arxiv.org frequency bins phase measurement covariance harmonic higher Fourier components maximum spin rotation correlations positivity quantum
site:arxiv.org functional equation quadratic forms restricted parallelogram rotation phase dependent beam splitter probability conservation two modes Gleason bounded
site:arxiv.org "Amount of quantum coherence needed" phase time observable interference compatibility dynamic uncertainty Hellinger 2025 2026
site:arxiv.org "frequency bins" time-resolved interference beating which frequency spectrum energy measurement photon single temporal probability 2026
site:arxiv.org random walk finite cyclic group convolution cosine equation invertible harmonics averaging roots of unity detector phase relation
site:arxiv.org single photon time frequency phase detection interferometer two frequency modes optical clocks beat measurement temporal coherence time resolved tag
site:arxiv.org "higher harmonics" "Born rule" optical interferometer two paths nonlinear detector functional equations phase addition single particle
site:arxiv.org frequency bin qubit phase interferometer which frequency spectrometer time measurement complementarity single photon Mach Zehnder oscillation spectral switches optical heterodyne
~~~
