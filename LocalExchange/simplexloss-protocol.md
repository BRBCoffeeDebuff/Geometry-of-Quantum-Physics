# 66U · Which joint efficiency laws make single marks follow the exact power shares?

31 December 2026 UTC · [Source a58eff9c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a58eff9cab535305c4bdef68359fa2ee515e12c4) · [Plan](../RESEARCH_PLAN.md)

## Screen

Remove the same-trial matching in [66T](samegain.md). Allow shared, setting-independent random attenuators with efficiencies $\eta_i\in[0,1]$ before ordinary on/off counters. Coherent product inputs of means $x_i$, no dark events, independent Poisson thinning given the attenuators. Ask for exact proportionality of all sole-mark probabilities to $x_i$ throughout an open set of means for any finite number of ports. Test a uniform division of one total efficiency and seek a converse, including possible random totals. This is a restricted detector model with differing efficiencies on a given launch.

* [Oliynyk, Eq. (4.10)](https://arxiv.org/pdf/quant-ph/0504019) and [Kadri](https://arxiv.org/abs/2612.10051), preprint, have the original minimum comparison. [Prior record](../PRIOR_ART.md) and [30N](../Absorption/locality-proof.md) distinguish selecting a single winner from local field responses that must also prevent coincidences. [La Cour and Williamson, Eqs. (51)–(52)](https://doi.org/10.22331/q-2020-10-26-350) condition on single detections. No selector is being revalidated here.
* [McNeil and Nešlehová, Proposition 3.2 and Theorem 3.1](https://arxiv.org/pdf/0908.3750#page=11), [Annals of Statistics](https://doi.org/10.1214/07-AOS556), already characterize the survival geometry for a nonnegative radius times an independent uniform simplex point. Uniform simplex moments are standard. The remaining optical comparison is whether the sole-mark identity under conditional exponential blank laws forces exactly this geometry, and what it costs in missed trials and coincidences.
* [Grangier, Roger and Aspect, Eq. (7) and Fig. 2](https://doi.org/10.1209/0295-5075/1/4/004) already demonstrate triggered anticorrelation. [Sekatski et al., §3.1](https://arxiv.org/pdf/2112.11370#page=3), [Quantum](https://doi.org/10.22331/q-2022-12-13-875), benchmark single-photon sources with explicit detector models. Randomized linked attenuators require separate calibration. Public searches on later work, shared losses, threshold theories, simplex probabilities and distribution theory did not establish priority.

## Predeclared comparison

Primary case is a coherent pulse with mean one, 70/30 fixed lossless splitter, total efficiency one divided uniformly between the two ports on each launch. Compare the four outcomes with **the same** coherent source and independent local uniform efficiencies, constant efficiencies .5, and a separately specified number-one source at the same mean and shared attenuators. Check equal split, three outputs with mean vector $(.2,.3,.5)$ and a random total of .25 or 1. Hold out a bright total of four at 70/30. Break uniformity with equal random swaps of .2 and .8. Keep all trials.

Integrate the response directly on a simplex at two or more resolutions. Compare the identity with independent moment sums to $10^{-10}$. Sample physical attenuators and Poisson counts independently of the formula. Report all probabilities including coincidences. Allow .002 adverse calibration bias on the probability of both marks in either source, including dark, missing and false events. Two million independent launches per source, seed 66021. Reject the ideal one-photon coincidence benchmark above .006 and the uniform coherent model below its predicted value minus .006. Neither test is against standard optics.

## Search log

~~~text
"Born rule" "Dirichlet" detector efficiencies random anticorrelated threshold classical waves single detection coherent beamsplitter simplex
"Born rule" independent Poisson photodetection "efficiencies" conditional on single clicks complementary efficiency detector intensity threshold random Malus law
site:arxiv.org correlated random detection efficiencies anticorrelated detector efficiencies photocount coherent pulses single click conditional probability selection detectors beam splitter Malus
site:arxiv.org "single-detection" "Born rule" La Cour detector shared randomness nonlinear classical field detector selection single click efficiency variations
site:arxiv.org simplex uniform weighted minimum Born rule hidden measurement Oliynyk Sassoli Kadri probability quantum geometric distribution
site:arxiv.org multivariate survival function depends only on sum l1 symmetric vector mixture of uniform simplex Archimedean copula Williamson transform McNeil Neslehova
site:arxiv.org characterization uniform distribution on simplex random proportions moments Laplace transform divided differences exponential Hermite Genocchi B spline
site:arxiv.org detector anticorrelation after beam splitter single photon classical correlated losses Grangier detection loophole classical conditional photoelectric effect efficiency random source
site:arxiv.org 2026 conditional single click selection random attenuation optical detection probability Dirichlet coherent detector fluctuations quantization Born rule
site:arxiv.org Dirichlet random proportions characterization mixed moments uniform simplex exchangeability random weights Dirichlet proportions common random total
site:arxiv.org receiver randomized efficiencies "Born" simplex single mark probability Malus response Poisson splitting shared detectors coherent beam local randomness efficiencies
site:arxiv.org classical light "correlated losses" beam splitter Bell photon statistics fluctuating efficiency attenuation detectors click correlations multiplexing nonclassicality 2026
site:arxiv.org simplex random detector hidden measurement minimum Born Kadri review new probabilities threshold clicks coherent classical light 2026
~~~
