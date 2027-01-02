# 63U · Does a change of observer eliminate the remaining exponential bias?

31 December 2026 UTC · [Source b5dee12b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b5dee12b2266961c9092c3bf50a3c4eed92217b7) · [Plan](../RESEARCH_PLAN.md)

## Prior and smallest test

Start with a collinear, single-polarization, right-moving plane pulse in vacuum as in [33Y](../ActionScale/boost-proof.md). Classical spectral energy density $I(\omega)$ transforms into $I(\omega/a)$ for Doppler factor $a>0$. Compare the normalized measures arising from $I/\omega$ and $I$ under [63R](balancebias.md). Ask whether one nontrivial rescaling removes the remaining slope, and whether that premise follows from Lorentz covariance of a measurement made with a detector carrying its own rest frame. Separate an invariant **total** from a normalized probability law.

* [33Y, Eq. 1 and §3](../ActionScale/boost-proof.md) and [33Z](../ActionScale/bend-proof.md) in the repository cover the invariant quadratic form and a nonquadratic counterexample. [Gross, §§2–3](https://arxiv.org/pdf/1811.07257), [Nuclear Physics B](https://doi.org/10.1016/j.nuclphysb.2019.114685), covers the Maxwell norm and a Euclidean action. [Białynicki-Birula, Eqs. 5.1–5.3](https://arxiv.org/pdf/quant-ph/0508202#page=23), [Progress in Optics 36](https://www.sciencedirect.com/science/article/pii/S0079663808703160), explicitly motivates the photon norm using energy per photon. That assumption cannot be used to derive the action of one event.
* [Relativistic transformation of temperature revisited, Eq. 48](https://arxiv.org/pdf/2606.00521#page=13), [Physics Letters A](https://doi.org/10.1016/j.physleta.2026.131860), illustrates a Lorentz scalar exponential built from a four-vector and momentum. That example has a thermal interpretation. Our response slope need have none. [40L](../OpticalStates/doppler-proof.md) separates a change of state from a calibrated scale action on the whole apparatus.
* The exponential family is prior work. Its dilation equation is elementary. Public searches including newer references are incomplete. Retain only the test of which normalization and bias are fixed by the combined assumptions.

## Prospective comparison

Use $I(\omega)=\omega$ on two equal-width intervals $[1,1.125]$ and $[2,2.125]$ and zero otherwise. Apply scales 1 and 2, holding out 1/2 and 3. Compare zero slope and $\log 2$ in inverse frequency units, fixed in the measurement frame versus attached to a reference that transforms with the experiment. Check the absolute energy and action totals as well as the lower-bin fraction. Test a steep slope to look for saturation. Require agreement to $10^{-8}$ on the exact identities under mesh refinement.

Use 20,000 independent single-excitation trials per primary scale. Record every invalid trial as zero for the lower event. For each specified two-rate model reject either absolute discrepancy over 0.03 with a 0.01 per-rate bias allowance including response and preparation errors. A laboratory rescaling can be implemented by preparing new spectra in the same apparatus. It need not implement a change of inertial coordinates.

## Search log

~~~text
site:arxiv.org Lorentz invariant photon number action norm Maxwell plane pulse Zeldovich spectral weighting probability Doppler observer detector
site:arxiv.org Lorentz invariant Boltzmann distributions light photons Doppler temperature four vector beta four momentum massless states relational velocity frame
site:arxiv.org relativistic statistical mechanics KMS temperature four-vector Lorentz covariance moving body radiation spectrum photon energies 2026
site:arxiv.org relativistic photon wave function photon detection momentum probabilities energy density Lorentz boosts energy normalized photon number wave function Bialynicki Birula
site:arxiv.org photon energy weighted probabilities localization directional momentum measurements detector frame boost frequency quantum Born energy density 2026
site:arxiv.org Lorentz covariance Born rule probabilities frame independent derivation quantum energy conservation relativistic locality quantum observer
site:arxiv.org Gross electromagnetic norm photon number Lorentz invariant Euclidean harmonic extension Maxwell 2026
site:arxiv.org derivation quantum probability relativistic boost covariance massless observer Born rule unitarity invariant inner product momentum
site:arxiv.org scale covariance energy frequency detection probability Boltzmann exponential tilt time dilation commuting convolution light Doppler
"Photon wave function" Bialynicki Birula Progress in Optics 1996 doi chapter
site:arxiv.org transformation law temperature four-vector attributed covariant energy Gibbs states e beta P relativistic KMS timelike detector Becattini four inverse temperature
site:arxiv.org Lorentz invariance Born probabilities photon massless cone invariant measures k photon energy distribution one-dimensional collinear boost probability scalar invariant
site:arxiv.org "Born rule" "Doppler" photon frequency probability energy density wave functions localization boost Bialynicki-Birula 2026
~~~
