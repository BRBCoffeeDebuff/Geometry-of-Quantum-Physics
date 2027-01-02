# 77D · Can one comparison of two circuit orders bound the distance to ordinary linear waves?

1 January 2027 UTC · [Source e487be5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e487be5be6a72e09c27cc7f5508b0f38031ee270) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparator

[77C](endpowers.md) restricted the interaction. Instead feed two **independent** complex Gaussian preparations to two copies of one deterministic wave device. Compare mixing them equally before and after the devices by interfering the outputs of the two circuits, using calibrated equal copies of the known launches. Does mean energy in the difference outputs bound the mean squared error of the best single linear unitary? Avoid derivative and degree limits. Try the weaker test in which one input is blank. Separate equality in the mean, almost everywhere, and uniform agreement.

## Existing ingredients

* [Fleming and Yoshida, Thm. 1 and Algorithm 1](https://arxiv.org/pdf/1909.03391), [ITCS 2020](https://doi.org/10.4230/LIPIcs.ITCS.2020.22) tests additivity with distance measured by disagreements. Followed to [Low Degree Testing over the Reals](https://arxiv.org/abs/2204.08404). Our observations are squared errors under a chosen preparation. Exact additivity and linearity are familiar.
* [O'Donnell, Analysis of Boolean Functions, Props. 11.30–11.37](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=338) gives the needed orthogonal expansion and correlated Gaussian average. [Mollén et al., Eq. (28)](https://arxiv.org/pdf/1711.02439#page=5), [IEEE TWC](https://doi.org/10.1109/TWC.2018.2861872) uses the same degree dependence for complex amplifier distortion. [Demir and Björnson, Thms. 2–3](https://arxiv.org/pdf/2005.01597), [IEEE SPM](https://doi.org/10.1109/MSP.2020.3025538) gives complex and matrix Bussgang decomposition. These establish the main mathematical ingredients.
* [Earlier two-copy study](../OpticalStates/copyblank.md) probes fluctuations of a source. Here the random inputs are controlled and the contact is unknown. Compare [independent systems](../Composition/contact.md). No identification of a direct sum with a tensor product. Indexed and open sources. No priority claim.

## Registered checks

Test a norm preserving canonical map, then weaken those premises individually. Compare expected squared error to the best ordinary complex unitary, normalized by mean input action. Use independent exact Gaussian inputs, a direct evaluation of both circuits and a separately evaluated optimal linear fit. Try a power-dependent phase, a shared rotation with action dependence, a noncanonical device and complex conjugation. Test common copy errors, rare disturbances, hidden references and a limited dynamic range. Seek an explicit bounded score via sampling proportional to total incident action. Refine sample counts and use an independent analytic prediction to .01 absolute accuracy. Seed 77004.

One reserved comparison, two modes, independent circular complex Gaussians with mean action one per mode before reweighting. Test a unitary against a nonlinear phase on mode one of .5 radians per action unit. Preserve all inputs, including zeros and failed readings. Score the total fraction of both circuits' energy in the difference ports. Use 2,000 independent bounded scores, total absolute mean bias .002 with joint calibration risk .001, one-sided sampling risk .001. Seek .95 power. Other comparisons diagnostic. State which findings carry over to a one-excitation quantum prediction and a quantized nonlinear oscillator.

## Search log

~~~text
Gaussian linearity testing real-valued functions L2 Gaussian Hermite additivity f(x+y/sqrt2) noise stability BLR continuous domain
quantitative Cauchy functional equation Gaussian L2 stability rotation independent copies 45 degree orthogonal additive Hermite expansion
testing linear functions Gaussian Rn Kothari Haramaty Rubinfeld Cauchy equation stability gaussian L2 self correction
site:arxiv.org continuous Gaussian measure linearity testing real functions Hermite L2 Gaussian Poincare testing linear
Gaussian beam splitter covariance commutation identical copies nonlinear optical maps Gaussian unitaries characterization quadratures
site:arxiv.org Gaussian unitary channels commuting beamsplitter copies convolution symmetry characterization passive linear optics
site:arxiv.org Bussgang decomposition distortion noise correlated Gaussian input Hermite coefficients covariance nonlinear complex phase equivariant amplifier
Gaussian noise stability Hermite degree decomposition exact correlation Ornstein Uhlenbeck Mossel O'Donnell proposition
site:arxiv.org Distribution-free Testing linear functions Rn Gaussian additivity Fleming Yoshida
site:arxiv.org testing linear functions gaussian real Rn degree-1 polynomials L2 test Hermite
site:arxiv.org Hermite expansion spatial correlation distortion complex nonlinearities amplifiers polynomial MIMO powers Itô-Hermite orthogonal
site:arxiv.org Gaussian operation two copies beamsplitter commutation quantum Gaussification Gaussian channel symmetry Wolf Eisert
"Distribution-Free Testing of Linear Functions" DOI 2020 Fleming Yoshida
"Spatial Characteristics of Distortion Radiated" DOI 2018
"The Bussgang Decomposition" DOI basic theory 2021
site:arxiv.org follow-up distribution free testing low-degree polynomials real line Gaussian Fleming Yoshida 2023
~~~
