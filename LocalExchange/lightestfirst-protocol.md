# 81Q · If the payment fluctuates, how often can two pads share it?

1 January 2027 UTC · [Source 92229537](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/92229537d6f965010a4e9d63e648876fd34281cf) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Remove the fixed total in [81O](pursemeter.md). The apparatus sees one unlabelled qubit and produces nonnegative raw deposits $A,B$ plus an optional record. Allow any finite mean and include zero. Test whether calibrated dark-port means alone fix a count of shares or a size per launch. Then use the measured total $S=A+B$ on a balanced probe. With common mean total, compare the sharp energy-weighted band constraint with the most launches compatible with that **whole histogram**, or just a variance bound. In both cases check simultaneous attainability by one positive quantum measurement. Also seek a bounded statistic that does not require a source cutoff.

## Literature checkpoint

* Pellonpää, [Theorem 1 and Remark 2](https://arxiv.org/pdf/1308.3154), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/5/052002). A joint observable with a rank-one measurement gives a classical smearing. Dark ports here constrain the first energy moments, without a recorded pole when both are empty. [26R](../Fields/chords-proof.md) already treated a complete record with an exact binary terminal label.
* Żukowski, Laskowski and Wieśniak [abstract](https://arxiv.org/pdf/1508.02368), [PRA](https://doi.org/10.1103/PhysRevA.95.042113), use the per-trial normalized Stokes difference and distinguish it from intensity averages. Orsucci et al. [Definition 2](https://arxiv.org/pdf/1908.11123#page=9), [Quantum](https://doi.org/10.22331/q-2020-03-02-238), identify strong fair sampling using a trivial quantum subfilter. Energy weighting here uses every launch and need not represent an acceptance probability. [73U](splitdepth.md) uses a different conditional fluctuation law with an action scale.
* Renes [§2.2, Eq. 1 and Lorenz curves](https://arxiv.org/pdf/1510.03695#page=3), [JMP](https://doi.org/10.1063/1.4972295), gives the standard two-distribution testing region. The lowest-cost launches come first by Neyman–Pearson. The variance restriction follows from the Hammersley–Chapman–Robbins bound [Nishiyama, Eq. 4, preprint](https://arxiv.org/pdf/1907.00288#page=2) applied to the event indicator, or elementary covariance. Neither classical bound on its own constructs a joint qubit apparatus with the required moment and histogram.
* The positive second-moment inequality in [81O](pursemeter-protocol.md) remains the conventional starting point. Screened later papers, optical detection, normalization, classical statistics and measurement theory using indexed accessible sources. No priority claim.

## Held tests

Use $a=1/4,C=.9$ with mean total one, variable size, test a binary size law .5 and 1.5 with equal probability, compare variance alone, a constant, zero atoms, three or more sizes, unequal contrasts, thinner band, large variance, vanishing errors and a missing state-independent gain. Simulate direct joint readings and use an independent angular optimization over positive effects at allowed sizes including zero. Compare at two or more resolutions, target .001 maximum absolute probability error on regular cases. Validate the explicit measurements to $10^{-10}$, sample tolerance .007 on large trials, seed 81017. Use one predeclared .01 bounded comparison for the middle band with weights clipped at two mean units and fixed slope .9. Retain zero, saturation flags and missed readings. No extrapolation from clipped data to raw means.

## Search log

~~~text
site:arxiv.org positive operator valued measure rank one observable post processing smearing refinement no information rank one joint measurability Pellonpaa
site:arxiv.org quantum detector calorimetry energy resolution measured output deposits classical noise single photon anticorrelation mean energies two detector dark ports positive POVM threshold
site:arxiv.org qubit measurement discrimination unambiguous state discrimination inconclusive outcomes no-error POVM projective subspace orthogonal states efficiency detector
site:arxiv.org POVM "dark counts" rank-one refinement measurement error robust postprocessing quantum effects energy unbounded probabilities wrong port discrimination measurement
site:arxiv.org coarse graining rank 1 POVM classical refinement approximately rank one gentle measurement post-processing robust trace distance POVMs
site:arxiv.org instrument rank one POVM conditional preparation postprocessing complementary channels energy measurement calibration finite moments supports
site:arxiv.org quantum measurement distinguishability which path fringe visibility trade off Englert distinguishability pure classical probability total variation bhattacharyya measurement probabilities positive
site:arxiv.org balanced detectors single photon anticorrelation classical energy fluctuations hidden variable detection threshold continuous energy Grangier beam splitter single photon calibration no click
site:arxiv.org Born rule energies classical detector models continuous wave threshold mean excitation fixed energy pulse fractional signal photon counts Grangier
site:arxiv.org moment measures observable first moment positive operator integral refinement rank one effects energy conditional distributions calibration qubit
site:arxiv.org measurement energy weighted outcome POVM first moment positive quantum estimation size biased distribution joint meter average normalized total qubit
site:arxiv.org "size-biased" "POVM" probability weighted intensity energy quantum measurement photon detector first moment operator normalized
site:arxiv.org applied probability size biased distribution total variation exact upper bound original event probability given conditional mean and variance length bias Cauchy Cantelli
site:arxiv.org tight bound binary event probabilities chi squared divergence change of measure variance density ratio size bias extremal distribution sharp finite
site:arxiv.org quantum state estimation measurements selected losses unbiased measurement power weighting ratio of expectations no detection loophole postselection POVM fair sampling
site:arxiv.org normalized intensities rates singles coincidences photon number operators intensity rates average trojan taking ratio total polarization Bell inequality vacuum normalized Stokes Wieśniak Zukowski
site:arxiv.org coincidence probability bound calibration measurement of energy two detectors dark single excited state classical field anticorrelation postselection second moment single photons
site:arxiv.org measurement efficiency postselected amount response qubit detector calibration constraints unresolved null total energy variance mean quantum metrology calibration
site:arxiv.org effect postselection filter POVM normalized expectation total efficiency independent state loss detection fair sampling Orsucci
site:arxiv.org sharp Cantelli divergence change of measure event probability chi square binary data processing sharp bound 2025 2026
site:arxiv.org "chi-square" "Hammersley" "Nishiyama" tight bound mean variance binary two point distributions chi squared divergence data processing
site:arxiv.org "Hammersley-Chapman-Robbins" event difference probability sharp binary chi-squared divergence Sason f-divergence moments
site:arxiv.org "Normalized Stokes operators" "rates" 2025 intensity correlations bright light quantum optical measurements ratio energy
site:arxiv.org "Pellonpää" "post-processing" rank one POVMs refinement smearing meters 2025 2026
site:arxiv.org Lorenz curve lower partial moment probability mass constraint sharp inverse Lorenz bathtub principle trimmed cumulative income risk dual stop loss
site:arxiv.org "Lorenz curve" "Neyman-Pearson" size biased distribution test optimal hypothesis mass energy mean inequality lower partial moment
site:arxiv.org "Lorenz curves" "conditional" "relative majorization" integral hockey stick divergence Renes thermodynamics change measure tradeoff function
site:arxiv.org size-biased distribution "Lorenz" lift zonoid average quantile stop-loss characterization partial expectations
site:arxiv.org "lorenz curve" "qubit" measurement probabilities distributions optical intensity photons majorization samples detector 2026
site:arxiv.org sharp probability bound truncated expectation partial moment quantile Lorenz optimal transport trimmed mean Rockafellar Uryasev conditional value at risk
site:arxiv.org Renes relative submajorization Lorenz curve testing region Neyman Pearson lemma optimization 2016
site:arxiv.org "lorenz curve" "integrated quantile functions" stop-loss expectation partial conjugate Gushchin Borzykh
~~~
