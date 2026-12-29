# 35P · Can we infer a common action scale without putting one in?

29 December 2026 UTC · [Source 6fc2924](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6fc292431eacf81215a3ad31b1b60b505bfd1ad0)

[35L–O](paths-proof.md) supplied an action calibration and a relationship between a physical delay and an energy measurement. Remove both from the statistical argument. Work in measured energy and seconds. Use the smoothing coordinate of the harmonic extension of the time drawing. A component at angular frequency $\omega$ has amplitude multiplied by $e^{-\omega u}$ at depth $u$. Require mean absorbed energy to follow the filtered wave energy. Compare the energy drop with the integrated squared speed of the square-root law and the integrated energy variance over a **finite** interval, pooled over preparations. Ask whether equality forces a common scale and which physical premise would enforce equality.

## Closest results

* [35N's references](ramp-protocol.md) cover classical statistical speed and efficient exponential families. [Nicholson et al., Nature Physics (2020)](https://doi.org/10.1038/s41567-020-0981-y), [Eq. 9 and section on saturation](https://arxiv.org/pdf/2001.05418#page=4), give the time-information relation and linear equality condition. Ito and Dechant, [Eq. 1, Appendix A5–A8](https://arxiv.org/pdf/1810.06832#page=17), already give the probability tilt. The integrated inequality is direct Cauchy–Schwarz. [Kernel approximation of Fisher–Rao gradient flows, §2](https://arxiv.org/pdf/2410.20622#page=7) gives gradient and dissipation background. Treat these as prior ideas. Smoothing is a preparation coordinate here, not necessarily elapsed time.
* [33U](../ActionScale/height-proof.md), [33V](../ActionScale/spectrum-proof.md), [34A](../RayGeometry/clock-proof.md) and [35O](paths.md) give the source of the mean curve and transform. They impose either ray kinematics or separate speed bounds and a unit. [33Y](../ActionScale/boost-proof.md) uses observer symmetry to motivate a frequency weighting but leaves the scale unspecified. [26M](../Fields/energy-proof.md) and [35J](portion-protocol.md) discuss gain, occupancy and energy calibration. In monochromatic direct absorption the standard shot-noise ratio variance/mean already estimates an effective jump size. No originality claim for that technique.
* Searched geometric speed limits and equality, integrated variance, imaginary-time flow, optical power and gain calibration, shot-noise spectra, detector performance and related later studies. Some journals available via preprint or excerpts. The narrow aim is a finite smoothing interval with no given action in the probabilities, including a quantitative endpoint test and a control distinguishing local from pooled efficiency. No priority claim.

## Comparison fixed before calculation

1. Let the energy readings be any nonnegative real random variables. Establish the two scales in physical units, their ordering, equality law and a finite discrepancy bound if possible. Compare a single wave with a family, including different carrier frequencies, a broadband wave, vanishing energy, detector gains, coarse records, and mean calibration only at the endpoints. Look for an ordinary quantum source violating the equality, and a continuous record that passes a weaker version. Test full efficiency as an additional premise.
2. Use numerical energy and time units fixed independently. Cases are a coherent monochromatic reference of angular frequency 1, mean 1, and another of frequency 3, mean 3. Draw both from the unit-action model first, then change only the higher frequency to twice the action scale with the same initial mean. Include depth interval $[0,1/2]$, an attenuated single with initial transmission .8, a two-color total, and a held-out initial transmission .35. Check integrals by independent quadrature and square-root chords, refining intervals and numerical support separately. Require analytic checks to $10^{-9}$, sampled finite differences within $10^{-4}$ once refined. Include false variations.
3. Freeze the first source as reference. Measure $\exp(-E/3)$ on the second source at zero depth. Compare the shared unit with the doubled unit at fixed mean, using a midpoint threshold, .003 adverse absolute bias and .01 directional risk for each. Give a lower bound test on the scale disagreement from a finite number of sampled distributions if possible. Treat endpoint transform measurements separately from calibrating the path. No data have been supplied.

## Search ledger

~~~text
n8300  determine Planck constant from shot noise laser energy fluctuations variance to mean photon calibration optical power absolute gain photon transfer curve coherent states metrology frequency
n8301  estimate Planck constant from photon shot noise radiation pressure energy variance classical radiation measurement optics quantum noise absolute calibration standard
n8302  Fisher information photon counting calibration energy variance coherent efficiency Poisson laser classical source estimate Planck constant gain measurement amplitude dependence information loss
n8303  Fisher information geometry uncertainty product probability law parameter signal response fluctuation upper limit noise two sources statistical efficiency Poisson exponential dispersion Tweedie
n8304  statistical efficiency Poisson point process information sensitivity loss quantum Fisher permode photon detection signature gain Fano factor Swank factor variance quantum detection efficiency photon transfer
n8305  constant coefficient of variation Poisson photon transfer curve gain measurement single-photon response random marks calibrated signal information geometry ideal observer detectability DQE
n8306  "Planck's constant" "shot noise" measurement optical power photodiode mean variance photon shot noise calibration photon energy direct method
n8307  photon transfer "Planck constant" energy flux shot noise photo detector calibration photon number fluctuation calorimeter variance to mean single photon energy measurement gain energy
n8308  site:arxiv.org Fisher information photodetection detector quantum efficiency number resolving Poisson classical photon estimation intensity gain excess noise ideal observer DQE
n8309  site:arxiv.org Fisher information lower bound covariance Cramer Rao exponential family parameter uncertainty equality score variance shot noise gain signal speed stochastic Ito Dechant linear response
n8310  site:arxiv.org energy resolution quantum limit photon detector shot noise rate measurement effective photon energy variance power quantum capacitance calibration
n8311  site:arxiv.org natural exponential family Poisson constant variance mean equality efficiency dispersion Fisher information scaled Poisson source parameter
n8312  integrated speed limits time integrated variance Fisher information time average covariance integral observable change Cauchy Schwarz optimal path equality exponential family thermodynamic uncertainty information geometry
n8313  time-integrated variance Fisher information classical speed limit inequality "integrated variance" stochastic process observables exponential tilt globally constant proportionality
n8314  site:arxiv.org speed limits "time-averaged" variance temporal Fisher information observable speed limit mean change equality integrated Cauchy Ito Dechant Nicholson geometry
n8315  site:arxiv.org Fisher information time integral of variance average entropy production speed limits arbitrary observables quantum classical states Cauchy Schwarz inequality time series integrated
n8316  variational principle minimum Fisher information density evolution integrated energy variance imaginary time Schrödinger Euclidean action gradient flow Fisher Rao energy dissipation equality Gibbs states
n8317  minimum energy dissipation Fisher Rao metric exponential density tilt gradient flow speed squared action Cramer Rao variational equality probability path imaginary time
n8318  Fisher Rao variational energy dissipation identity square metric derivative squared slope variance Boltzmann exponential tilting gradient flow measure linear functional
n8319  statistical speed limit time integral variance observable fisher information optimal saturation exponential relaxation speed information geometry
n8320  imaginary time quantum speed limit energy fluctuations variance Fisher information dissipative evolution speed limit classical probability dynamics integrated variance
n8321  determination photon energy resolution power meter shot noise thermal laser optical calibration photon transfer without photon hypothesis precision Planck constant
~~~
