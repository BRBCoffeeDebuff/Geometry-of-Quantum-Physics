# 34L · Can a silent monitor determine a probability distribution?

29 December 2026 UTC · [Source d2cf2dd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d2cf2ddb1ec511f1860b04ab248e2053e3f0d3e4)

**Smallest question.** Treat the released energy as an unknown positive random variable. Suppose an adjustable filter leaves undisturbed energy on its silent branch with a calibrated exponential survival likelihood at definite energy. State explicitly the extra joint-law consistency required on general preparations. If the conditional mean energy equals the classical mean for a harmonically smoothed pulse, what energy histogram follows? Does the inference need to assume the spectral probability postulate? Compare with the spectral law of [33V](../ActionScale/spectrum-proof.md), the sheet in [34J](budget-proof.md), and the additivity argument of [20](../TemporalPaths/weights.md).

## Prior work to use

* [Rossi et al., photon reconstruction by on/off measurements, Eqs. 1–2](https://arxiv.org/pdf/quant-ph/0405139#page=1) and [Zambra et al., experimental follow-up](https://arxiv.org/pdf/quant-ph/0502060#page=1) use the vacuum generating function. [Moroder et al., detector decoys, §II](https://arxiv.org/pdf/0811.0027#page=5) use a finite list of efficiencies to bound photon yields. These are prior techniques.
* [Nunn et al., zero-photon subtraction, §II Eqs. 1–3](https://arxiv.org/pdf/2112.11990#page=2) gives the conditional mean, its derivative in terms of variance and the ratio to unconditioned attenuation. See the [subsequent analysis](https://arxiv.org/pdf/2301.10702#page=2) of transformations between super- and sub-Poissonian light. The tilted mean and photon-number generating function are established, as is recovering a Laplace transform from its logarithmic derivative. The issue here is which observation and instrument premises suffice on continuous energy, how the harmonic boundary enters, and whether a finite comparison is decisive.
* Indexed searches covered conditional attenuation, imaginary time, natural exponential families, detector decoys and alternative operational derivations. [Noncontextuality in the Born problem](https://arxiv.org/pdf/1202.2728#page=2) is a different premise. Limited access to selected papers. No priority claim.

## Before calculating

Define filter depth $u$ so the silent likelihood for energy $E$ is $e^{-2uE}$ and the classical amplitude at angular frequency $\omega$ is multiplied by $e^{-u\omega}$. This is a designed filter. Distinguish it from a generic waiting time or detector delay. Start with mean two in one mode. Use transmission $T=1,1/2$ to calibrate both silence probability and conditional mean. Try to keep both exactly with a perturbation of the first five bins of the Poisson reference. Preselect a change of −0.07 in bin four if nonnegative and a held-out test of silence at $T=.1$. Use .001 absolute probability bias and .01 one-sided risk for the two simple laws. Test dark counts and unregistered absorption. Determine the limitation of any finite list. Keep every launch.

Include the broadband real pulse of 34J and an independently computed positive-energy spectrum or mixture. Check an analytic limit, the tilted law, integration from the measured mean and an alternative with the same unfiltered mean. Refine support, quadrature and response separately, targeting $10^{-8}$ on deterministic identities. Specify a finite-data bound for at least one event and the null it can reject. No claim of a deduction of individual outcomes or a universal readout law.

## Search ledger

~~~text
n7661  photon number distribution reconstruction variable quantum efficiency vacuum probability no click on off detector Rossi Paris photon statistics generating function
n7662  no count conditional state backaction arbitrary photon number probability Mandel Kelley Kleiner no click photodetection quantum trajectories binomial attenuation
n7663  no click postselection coherent states attenuation noiseless attenuation vacuum heralding quantum filter photon subtraction zero photon subtraction beam splitter
n7664  imaginary time evolution continuous energy measurement thermal filtering Esscher tilt exponential distribution quantum Laplace transform reconstruction weak measurement
n7665  quantum nondemolition non detection conditional energy distribution hazard Bayesian probability no count attenuation filter trajectories emission conditional update prior
n7666  coherent state photocount distribution characterization Poisson law invariance under zero photon subtraction attenuation conditional mean photon statistics no click
n7667  Born rule from continuous measurement quantum jumps no detection probabilities variance mean energy law consistency alternative probability quantum measurement Bayesian
n7668  site:arxiv.org zero-photon subtraction mean photon number noiseless attenuation no count probability logarithmic derivative transmittance conditional mean coherent states proof Poisson
n7669  site:arxiv.org exact relation conditional mean photon number no click probability zero photon subtraction generating function differential equation attenuation photon statistics
n7670  site:arxiv.org quantum conditional mean no jumps survival probability derivative photon counting no-click waiting time distribution conditional intensity operator Davies Srinivas
n7671  site:arxiv.org reconstructing photon statistics no click probability variable efficiency generating function inversion Mandel Rossi Paris theorem on off detector limits finite
n7672  site:arxiv.org attenuation bosonic field frequency dependent weak measurement no-jump energy spectrum heat Laplace transform exponential tilting selective energy measurement quantum
n7673  site:arxiv.org conditional imaginary time evolution probability normalization partition function energy expectation thermodynamic integration postselection filter Born Gibbs
n7674  site:arxiv.org classifying probability rules from measurement symmetry continuous quantum trajectories martingale Born probability Bayes noncontextuality alternatives
n7675  "zero-photon subtraction" K(R) Poissonian photon statistics reconstruction mean attenuation invariant generating logarithmic Noiseless 2025 2026
n7676  site:arxiv.org zero-photon subtraction "Poissonian" mandatory K(R) equality converse arbitrary states mean coherent 2024 2025
n7677  site:arxiv.org detector decoy generating function analytic bounds finitely many efficiencies vacuum photon number distribution exact bounds Vandermonde decoy states finite Nakata
n7678  site:arxiv.org no count trajectories quantum state imaginary time evolution survival probability unnormalized relation partition function energy imaginary-time filter probabilities
n7679  site:arxiv.org alternative derivation Born rule probabilities Bayes rule conditional weak measurement sequential filters consistent probability quantum logic Gleason noncontextual selective
n7680  site:arxiv.org semigroup exponential tilt natural exponential family mean determines distribution Laplace transform variance function Poisson compound Lévy measures
~~~
