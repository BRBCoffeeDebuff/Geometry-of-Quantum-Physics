# 85Y · Can one fixed meter test the sweep before fitting any means?

2 January 2027 UTC · [Source 4a27cd27](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4a27cd27286960efd161712c8d9cf674fe9796d0) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior

Retain the [85W geometry](manymeters.md) and [85X chord](twogroups.md). The intended simplification is a necessary test of the sweep, without recovery of the whole sharing score. Pick one group of ports before the experiment and let $Q$ be its continuous action fraction in one launch, normalized independently. Ask for an explicit rejection rule using this one fraction alone. [77I](singlemeter.md) changes the connection to test actual splitting. Here the meter is fixed and the question is different. Measured center and complement remain valuable for diagnosing a split.

* [Seron et al., §2, binned counts on p. 3](https://arxiv.org/pdf/2212.09643#page=3), [Quantum](https://doi.org/10.22331/q-2024-09-19-1479), and [experimental binning](https://doi.org/10.1088/2058-9565/adecbc) group optical outcomes. Photon counts and the proposed continuous fractions have different sampling laws.
* [Waudby-Smith & Ramdas, Eq. (5) and preceding Ville argument](https://arxiv.org/pdf/2010.09686#page=7), [JRSS B](https://doi.org/10.1093/jrsssb/qkad009), give prior sequential tests via products for bounded observations. Here there are two possible inequalities depending on an unknown mean. The interest is an especially simple physical rule with calibration intervals. Search included optics, coarse measurements, sequential testing and composite nulls. No priority claim.

## Fixed tests

Preselect the first port of the three-port 60/30/10 model at duration eight. Try a 1% anytime test with no tuning on the observed data. Compare the continuous sweep, an exclusive assignment at the same population means, an all-zero first port, and a violated independence assumption. Test exact and bounded-error observations and hold out 128 launches. Check thresholds against an independent binomial calculation where applicable. Retain all incomplete trials, including a deliberately missing reading. Passing one fixed test cannot establish the entire array score.

## Search log

~~~text
site:arxiv.org "coarse graining" "measurement" quantum classical Fisher information binary grouping qubit projection distinguishability
site:arxiv.org intensity detectors beam splitters bucket detectors classical waves photon detection correlation two channels g2 anticorrelation inequality Grangier
"coarse graining" linear optics detectors binning boson sampling grouped counts random binning correlations two bins
site:arxiv.org boson sampling binned photon number distribution bins characteristic functions interferometer photon counts grouped partition
site:arxiv.org "bucket detectors" normalized intensities split binary port classical fields correlation convexity indivisible photons split
site:arxiv.org finite sample estimating probability no successes exact bound one sided binomial confidence upper Clopper Pearson rule of three bounded random variables Hoeffding Chernoff
site:arxiv.org "Estimating means of bounded random variables by betting" predictable plug in betting martingale Ville confidence sequences
site:arxiv.org "e-values" union null minimum e-value intersection union hypothesis test Ville supermartingale
"union of null hypotheses" e-values "minimum" e process intersection union test composite martingales
site:arxiv.org testing "union" minimum of e processes valid under optional stopping merging nulls Ramdas
site:arxiv.org probability estimation factors hypothesis testing Bell tests e-values bounded observations products quantum correlations
"Estimating means of bounded random variables by betting" doi JRSS Waudby Smith 2024
~~~
