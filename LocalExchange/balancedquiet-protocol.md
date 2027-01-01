# 71V · Can a random split cancel arbitrary source brightness in a test of one action?

1 January 2027 UTC · [Source 998d6098](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/998d6098f629ee5b2472f60b9e9f9faaf55095f9) · [Plan](../RESEARCH_PLAN.md)

## Minimal comparison and nearest results

Use one calorimeter and an on/off counter on opposite outputs of an achromatic controllable splitter, unused input empty. Target a specified action $J_0$ and choose inverse energy s. For calorimeter efficiency $\eta(\omega)$ set the probability of counting one incident photon on the other port to $\eta(\omega)(1-e^{-sJ_0\omega})$. Keep both devices live. Use the product of the quiet flag and the exponential of minus s times the energy. Test for nonnegative curvature between fractions 0, 1/2 and 1, even if brightness and spectrum vary together. Ask whether coherent illumination can be dropped. Check what an exclusively single-photon experiment would miss.

* [On/off detection, (1)](https://arxiv.org/pdf/quant-ph/0601175#page=2), [Laser Physics (2006)](https://doi.org/10.1134/S1054660X06020320), gives the generating function in the efficiency. [Sperling et al., (6)](https://arxiv.org/pdf/1701.07640#page=3), [PRL (2017)](https://doi.org/10.1103/PhysRevLett.118.163602), and [multinomial treatment](https://doi.org/10.1103/PhysRevA.96.013804) give response covariances for multiplexed measurements. Their classicality criteria use different nulls. Here the meter is specifically calibrated and a Fock input should be included.
* [64A](pairedmark.md) uses a calibrated Poisson count and a joint deposit in one arm. [64C](twoprices.md) assumes a specified one-mark spectrum. [71U](onecalorimeter.md) permits changes of brightness to trigger the stability test. A variable splitter and a matched quiet response aim to remove that confound. Search included shot-noise calibration, efficiency tomography, subsequent multiplexed criteria, mixed meters and conditional moments. No priority claim. The optical thinning and generating functions are established.

## Predeclared design

Only after launch, choose the fraction toward the calorimeter 0, 1 or .5 with probabilities .25, .25 and .5. Put sign + on endpoints and − at half. Multiply this sign by the product score minus .5. All shots count. Conditional response must be fixed before the switch, and routing, efficiency and additive backgrounds calibrated independently of the unknown payment.

Primary comparison. Unit frequency and target action 1, $s=\log 2$ in inverse energy units. Two incident photons, common per-launch action .10 or 1.90 equally for the alternative. Calorimeter efficiency .90, counter efficiency .45, independent dark probability .02. Reject fixed action for a mean signed score above .006 in 240,000 trials, requiring both errors below .001 with .001 total mean bias including optical mismatch, loss, timing, dark changes, resolution, carryover and missed outcomes. This is a response-model stress test. No claim that variable-quantum sources are available.

Check analytic curves against direct random routing and an independent binomial Fock calculation at counts 0, 1, 2, 5. Include a fluctuating coherent intensity, color-dependent efficiency, correlated two-color brightness changes, an uncalibrated detector, opposite deviations within one pulse, a deliberately hidden one-photon mixture and a response selected after the switch. Hold out unequal populations. Require exact methods to $10^{-10}$ and sampled means at 24,000 and 240,000 within five standard errors plus $10^{-10}$, seed 71022.

## Search log

~~~text
quantum optics calorimetric energy and silence no click adjustable efficiency split coherent pulse covariance intensity fluctuations energy per photon Laplace transform Chernoff score
site:arxiv.org photon energy calibration single bolometer and click photodetectors intensity fluctuations no-click probability attenuation coherent mixed gain characterize hbar
site:arxiv.org multiplexing detectors arbitrary detector response classical variance square expectation beam splitter mixtures coherent states no click moments positivity detector independent nonclassicality
site:arxiv.org "detector-independent" moment matrix covariance multiplexing detection Sperling classical states positive semidefinite click counting arbitrary response quantum optics
site:arxiv.org general click moments unequal efficiency nonidentical detectors covariance measurements coherent states nonclassicality inequality optical correlations noise
site:arxiv.org "conditional" "square" independent repeated measurements orthogonality kernel conditional mean Pearson latent variable multiple views independent outcomes
site:arxiv.org photon statistics calibration absolute variable efficiency thermal detector energy photon counter beam splitter pulse energy common intensity shot noise analogue detector
site:arxiv.org shot noise absolute optical power calibration photon counting integrated current comparison correlated noise fluctuations Planck constant
site:arxiv.org projective measurement coherent state total energy photon number no-click equivalence Laplace energy transform thinning Poisson detector efficiency
quantum optical detector arbitrary splitting programmable attenuation one photon energy sensitive click probabilities and beam splitters calibration thermal calorimetry coherent response scales
site:arxiv.org generating function energy of coherent light and probability of vacuum photon counting unknown brightness variable attenuator statistical inference nonclassical states
site:arxiv.org analytic photon number distribution multiplexed photocounting finite detection efficiencies coherent light no-click statistics relation moments matrix
site:arxiv.org "no-click" "beam splitter" variable transmissivity two detectors joint probability efficiency photon statistics classical mixture nonclassical arbitrary input
site:arxiv.org "unequal efficiencies" no-click probability joint transmission variable beam splitter joint probability vacuum calibrate photon detector
site:arxiv.org "no click" variable beamsplitter "calibration" efficiency two detectors product joint arbitrary photon statistics
site:arxiv.org "multiplexing" "no-click" convex function detection efficiency Poisson binomial attenuation nonclassical classical detector
site:arxiv.org generalized photon detector "moments" two multiplexing layouts detector responses quadratic forms normally ordered moments Sperling arbitrary input
site:arxiv.org Bernoulli thinning of photons joint probability conservation variable beam splitter photodetection click counting factorial moments calibrated nonlinear response bolometer
optical quantum detector calibration variable beam splitter two detectors "no-click" balancing efficiency one source absolute photon number fluctuation
site:arxiv.org attenuation binomial "Bernstein" joint generating function of two outputs photon distribution vacuum beam splitter arbitrary photon numbers
~~~
