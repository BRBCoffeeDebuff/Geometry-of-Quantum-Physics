# 83X · Can just the mean energy after a delay filter force individual action amounts?

2 January 2027 UTC · [Source 2e66c82b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2e66c82bc7380760cdf2110ce0f0c98ed6b278ad) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

On a known positive finite band, compare one scalar conditional energy mean with the wave prediction after every finite delay cascade and uniform attenuator. Assume a common positive spectral action measure per launch with unspecified total and known spectral vacuum response given that measure. Does this force the measure itself to be an integer sample from the wave spectrum? No assumed distribution of the total, no pooling, no event-wise reference unit yet beyond the calibration of the response. Seek a proof that avoids assuming the probability of the conditioning event as a function of the incident wave.

## Prior results

* Konarovskyi, Lehmann and von Renesse, [Theorems 1 and 2, proof of Theorem 1 pp. 7–8](https://arxiv.org/pdf/1806.05018), [ECP 24 (2019) 8](https://doi.org/10.1214/19-ECP208), obtain integer mass parameters and empirical measures from a stochastic evolution via Laplace duality. For a concentrated start their transform gives the same power of a one-particle expectation after scaling. [Konarovskyi and Müller, Prop. 3.5](https://arxiv.org/pdf/2311.10006), [2024 journal DOI](https://doi.org/10.1007/s00028-024-01018-w), extend the duality. [Later preprint, introduction and Ref. 23](https://arxiv.org/pdf/2610.31319) treats atomic limits. The power obstruction and atomic endpoint are established prior mathematics. Our premises concern static filtering and a single average, without Brownian paths or a stochastic field equation.
* See [83V](pulsezeros-protocol.md) for partial divisibility and [83W](carrysizes-protocol.md) for diagonal filtering. [Nunn et al. §II](https://arxiv.org/pdf/2112.11990) gives the number update and resulting mean for monitored attenuation of a single mode. [35R Eq. 1](../OutcomeGeometry/retap-proof.md) assumes equality of blank probabilities for direct and serial taps conditional on a total. [71U](onecalorimeter.md) uses independent launches and dose pooling to test variation in the conditional response. [71X](quietoperator.md) addresses calibration failure when a readout does not commute with the filter. Here the only wave comparison is a mean of *energy* for a spectrum with several colors. The gradient of a log partition function is standard. A single directional derivative generally leaves an undetermined function of transverse controls.
* Also searched multinomial characterizations, point processes, survival and conditional specifications. Selected full papers and bibliographic hits, no exhaustive citation index or priority claim.

## Before calculation

Use $x=1,2,3$ with probabilities .45, .40, .15. Calibrate an action scale separately. Compare a fixed excitation to the same energy histogram with the middle energy supplied by half measures on the two outer frequencies. Try all plain exponential depth filters. Then preselect one signed delay $t=\pi$ with amplitude ratio $+1/2$. Use the joint all-blank flag and energy on success, zero score on failure. Design a 1% two-sided test with bias allowance .003 in energy score, range two and 100,000 independent launches. Keep a shared false blank control. A rejection concerns only the conditional mean with the detector assumptions.

Check the positive law for 1 and held-out 3 and 5 independent samples by enumerating routes, comparing actual complex transfer products and a separate simulation. Check a nonintegral spread model, varying totals, and a degenerate line. Require agreement below $10^{-10}$ deterministic or six standard errors sampled. Inspect whether assuming just a posterior mean **without** a response law suffices and state how to check the response. Count favorable and unfavorable branches.

## Search log

~~~text
characterization multinomial distribution exponential tilting mean natural exponential family functional equation covariance binomial empirical measure exponential tilts
site:arxiv.org Dean Kawasaki equation Laplace duality atomic measures integer particles normalized heat semigroup logarithm partition function Konarovskyi
site:arxiv.org "Dean–Kawasaki" martingale problem empirical measures rigidity integer mass 2025 2026 extensions
"random measure" Laplace functional exponential tilting posterior means binomial point process empirical measure normalized exponential family characterization
site:arxiv.org characterizing probability measure tilted mean one coordinate partial Laplace transform exponential family compact support determination conditional distribution
site:arxiv.org photon subtraction noiseless attenuation classical fields mean photon number transmittance cumulants generating functions photon statistics
"Dean-Kawasaki Dynamics" "Ill-posedness" DOI 2019 Konarovskyi Lehmann von Renesse quantized atomic
"multinomial" "characterization" exponential tilting natural exponential families multinomial cumulant multinomial distribution one mean tilted
site:arxiv.org characterization integer valued random measures via Laplace functionals empirical distributions binomial law positivity real powers
conditional distribution weighted survival multiplicative censoring "Laplace functional" fixed point independent random measure characterization functional derivative single statistic
site:arxiv.org "noiseless attenuation" changes "mean photon number" attenuation zero photon subtraction photon statistics experimental
site:arxiv.org "partial divisibility" Laplace transform characteristic functions complex zeros convolution powers Albeverio Gottschalk Wu
~~~
