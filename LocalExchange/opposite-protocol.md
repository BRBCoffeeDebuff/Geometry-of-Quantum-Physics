# 67O · Can one signed reading per lamp be enough?

31 December 2026 UTC · [Source 70044122](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70044122f427d0e810e1d62cd9d2e855aa566bfc) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use [67N's run penalty and closed energy balance](tworeaders.md). On each direct gate let a low reading at B request an estimate of A, and conversely. The issue is a request for both. Seek a conservative finite correction, no separate pilot thermometer, and a calibration stated on the cross terms that actually enter the comparison. Can zero covariance replace conditional calibration?

* [Sperling et al., Eq. (6)](https://arxiv.org/pdf/1603.01389#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.117.083601), and [Bohmann et al., Eq. (4) and Fig. 2](https://arxiv.org/pdf/1905.12645#page=3), [PR Research](https://doi.org/10.1103/PhysRevResearch.1.033178), test conditional click statistics and no-click covariance for classical optical mixtures. [Nunn et al., Eq. (3)](https://arxiv.org/pdf/2301.10702#page=2), [PRA](https://doi.org/10.1103/PhysRevA.107.043711), study mean intensity conditional on no photons in a tap. Treat using the opposite detector as a selector as prior. Here a low indication can be followed by a large reading in the very same receiver at a later gate using stored energy. We seek an unconditional inequality for local irreversible heat with adaptive inputs and memory.
* [67M](reserve-protocol.md) and [67N](tworeaders-protocol.md) cover using separate observations to guard against maximization bias, and the danger of shared thermal fluctuations. Searches of accessible papers and abstracts include opposite-port conditioning, correlated noise and post-selection. No priority claim.

## Design before derivation

Use the 67N switch, $K=.5$, $c=1.5$ and the threshold .5. If exactly one direct reading exceeds the threshold, take it clipped above at $c$, and use that name for run counting. If both are high use zero. Try a debit of twice the absolute error bound if both are low. Neither equal category changes the remembered name. Always include the bright signed check capped above. Include the initial bright allowance and audit all energy. Require a finite-sample bound for errors controlled given actual heat and prior history. Retain the case without a debit to test its derivation. Check fractional demands, clipping, correlated rounding and conditional error even at zero covariance.

Photon benchmark as in 67N with one thermometer per active output, independent uniform errors of half-width .5. Hold out half-width .51, .60 and absorption .95 separately. Use 4,000 blocks of 192, threshold .013, .003 aggregate adverse change, primary false risk below .001 and miss risk below .05. Seed 67015. Enumerate photon fates, compare uniform integrals against independent numerical integration at $10^{-9}$ and compare simulations within five sampling errors. Quantify how imperfect cross calibration affects the inference.

## Search log

~~~text
site:arxiv.org classical light test negative correlations detectors conditional heralding on zero clicks conditional nonclassicality correlated noise independence arbitrary detector two ports
site:arxiv.org "zero photon" conditioning single photon other detector port no-click intensity conditional classical nonclassicality
site:arxiv.org optical nonclassicality with arbitrary detectors anticorrelation wave splitting pair covariance independent probability readout electronics crosstalk 2026
site:arxiv.org photon thermal calorimeter conditional correlation two ports shot noise beamsplitter witness hidden detector calibration noise independent systems cross selecting
site:arxiv.org "independent" "selection bias" conditional split data pairs complementary condition noisy unbiased measurement cross-fitting estimation electronics
site:arxiv.org "correlated errors" "conditional expectation" uncorrelated nonlinear estimator measurement dependent Gaussian pair signal variable conditioning detector selection
~~~
