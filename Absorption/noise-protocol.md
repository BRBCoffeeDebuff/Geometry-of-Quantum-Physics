# 30P · Can added optical noise set a resolution limit?

28 December 2026 UTC · [Source 064d82d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/064d82d336c2e21fc388cc613fcda9064df45f4c) · [30O conditional response bound](shuffle-proof.md)

## Screen before calculation

Can independent Gaussian displacement of every admitted field mode hide small differences between nominally identical local pulses while preserving a gap in the **unconditional** four-station count score? Test the weaker claim based on the measured noise histogram alone.

* [Cohen, Rosenfeld and Kolter, ICML 2019](https://proceedings.mlr.press/v97/cohen19c.html), [Appendix, Lemmas 3 and 4 and Theorem 1](https://arxiv.org/abs/1902.02918). The Neyman–Pearson half-space comparison already covers arbitrary binary decisions on Gaussians of equal covariance. [Yang et al., ICML 2020](https://arxiv.org/abs/2002.08118), §2 and following, generalize the smoothing problem. Neither assumes a physical four-station score. Use the Gaussian result as prior work.
* [Mogilevtsev, Shchesnovich and Korolkova, preprint](https://arxiv.org/abs/1302.3838), Eqs. (2)–(3), give the single-mode thermal no-click transformation with noise **before** loss. Followed back to their refs. 17–18 including [Rockower, PRA 37 (1988)](https://doi.org/10.1103/PhysRevA.37.4309) and forward to [Harder et al., PRL 113 (2014)](https://doi.org/10.1103/PhysRevLett.113.070403), [Eqs. (1)–(4)](https://arxiv.org/abs/1409.8076), including real mixing and imperfect matching. [Van Herstraeten et al., AVS Quantum Science](https://doi.org/10.1116/5.0129704), [Table I](https://arxiv.org/abs/2209.08384), give the loss and amplifier representation of classical added noise. Use an ideal displacement **after** known loss. The displacement pump supplies its energy.
* [30N](locality.md) and [30O](shuffle.md) give the local field alternatives. The remaining comparison pairs the cost in added reports with the conditional local resolution. It also asks whether the conditions can be inferred from marginal tests. Search included later work through the date above. Some results and older citations available only in previews. No priority claim.

## Fixed design

Uniform fresh pair from four sites. Same independent launches as 30N with probabilities .03, .96, .01 of 0, 1, 2 photons in one input and vacuum elsewhere. Split equally, apply .75 transmission, then independent circular displacement in **every** admitted mode at each site, including inactive sites, followed by ideal on/off detection with independent .0001 extra flag probability per site. One mode per site for the primary comparison. Compare also ordinary independent particle allocation with the same single-mode count law. Count the full four bits. Score +1 for just one active report with all others silent, 0 for no report and −1 otherwise.

Local continuous-field alternative as in 30O, with independent displacement replacing rotation and attenuation. At fixed common variables the Euclidean diameter of possible active fields for each site over partners is at most .004 in amplitude units with squared norm in units of one photon energy after loss. Private independent Gaussian displacement has standard deviation .025 per real component. Detectors may use prior variables and their own resulting field only. Test a revealed noise draw, a finite menu, and a marginally indistinguishable control.

* Compare projected density integration and the half-space bound. Compare oscillator matrices and independent quadratures to the number law. Enumerate every count pattern. Vary standard deviation over 0, .005, .01, .025, .05, .1, .2 and dimension over 1, 2, 4, 64. Hold out .037 and dimension 7. Absolute probability target $10^{-9}$, refinement $10^{-7}$. No sampling required.
* One proposed test. Reject the conditioned field alternative for a sum at least 2,620 in 4,096 independent launches. Budget .02 adverse systematic shift of each mean. Require size below .01 and power above .95. Withdraw the hardware claim if isolation, mode control or conditional calibration lacks support. All variants are diagnostics only.

## Search ledger


~~~text
m5566  Gaussian additive optical noise single photon discrimination threshold detection displaced Fock states thermal noise photon counts no click probability additive noise channel
m5567  thermal noise continuous variable Gaussian random displacement on off detector photon counting statistics translated Fock state no-click probability quantum efficiency
m5568  additive Gaussian optical noise dark counts displacement assisted single photon on-off detectors multimode efficiency thermal light background measurement statistics vacuum random fields
m5569  randomized smoothing Gaussian total variation arbitrary classifiers detector robustness additive Gaussian perturbation Neyman Pearson distributions shifted means Lipschitz
m5570  data processing Gaussian convolution exact total variation equal covariance norm normal distribution two means maximum effect sensitivity inequality translate
m5571  displaced photodetection random classical fields local hidden variables threshold detectors additive Gaussian noise Born rule photon measurements anticorrelation optical contextuality
m5572  mode independent optical thermal noise photon counting statistics weak coherent displacement single photon antibunching stochastic signal detector thresholds detection resolution 2026
m5573  conditional detector model timing distinguishability secret random noise shared reference measurement contextuality single photon Gaussian hidden oscillators phase sensitivity
m5574  additive Gaussian channel bosonic P representation random displacements relation pure loss quantum limited amplifier Fock probabilities normal ordering formulas
m5575  detector tomography noise-assisted probing thermal probes practical calibration single photon detector response mixed noise modes independent Gaussian displacement 2026
m5576  Cohen Rosenfeld Kolter 2019 certified adversarial robustness randomized smoothing Theorem 1 Gaussian shifts 2026 follow-up multiclass
m5577  thermal no click operator measurement vacuum photon counting displacement random Gaussian Banaszek thermal noise mixed thermal probes tomography no click thermal distribution
m5578  combining on off detectors and thermal noise thermal backgrounds attenuation displaced detector single photons Bobrov tomography by noise
m5579  bosonic additive classical noise channel random displacement thermal vacuum state additive Gaussian noise Fock vacuum displacement formula photon counting
m5580  single photon hidden variable model displacement gaussian additive noise four detector contextuality simultaneously energy local classical signals randomized smoothing tag sensitivity tests 2026
m5581  Rockower 37 4309 1988 photon statistics thermal noise random background radiation Rockower  Phys Rev A optical photoelectron statistics
m5582  Mogilevtsev Shchesnovich Korolkova tomography by noise  thermal noise for quantum state inference 2014 experiment no click statistics thermal noise 2026
~~~
