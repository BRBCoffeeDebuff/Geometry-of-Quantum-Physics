# 79M · Can two angular averages rule out a range of polarizations without any edge assumptions?

1 January 2027 UTC · [Source cb1fbae2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cb1fbae2c4ca62cd2503a87f72c5027bed98a64b) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim and overlap

Keep independent source and meter, the full two-mode sphere and one nondecreasing scalar response. Let $U$ be the actual unit wave's forward polarization with mean $A$. Let $Y=\pm1$ be the plus/minus record and let $z$ be the independent, uniform analyzer's height. Use only $A,L=3E[zY]$ and $D=7E[P_3(z)Y]$. Conventional pure projection has $(L,D)=(1,0)$. Can a finite range of $A$ be excluded even if the noise is atomic, the response is discontinuous, and the tilt azimuth is arbitrary?

* [79J](oneknob.md) gives the Legendre factorization and [79K](tiltedge.md) computes the first and third moments of one failed example. [79L](switchdegrees.md) classifies regular pairs through their high-degree tails. Those results do not by themselves give a finite-error exclusion interval for arbitrary laws. [79I](justtheshares.md) provides the distinct flag and cubic controls.
* [Santos, discussion after Eq. 9, p. 6](https://arxiv.org/pdf/quant-ph/0401003#page=6), [Physics Letters A](https://doi.org/10.1016/j.physleta.2004.04.065), considers monotone detection probability after polarizers, with two correlated polarization angles in a Bell test. Here we consider one complete binary output, a full sphere and an independent input polarimeter. The polynomial support-line and variance bounds used here are elementary moment inequalities. The [addition formula](https://dlmf.nist.gov/14.18.E1) and its optical use were screened in [79J](oneknob-protocol.md).
* Searches include positive angular moment restrictions in transport, qubit simulation, threshold optics and subsequent work. I found no exact equivalent measurement comparison in the accessible results. No priority claim.

## Registered checks and follow-up design

Try the supporting tangent of the cubic at $A$ and the variance of the squared threshold after writing a monotone response as a threshold mixture. Check a candidate gap from $\sqrt{3/5}$ to $5/6$, offset constants, arbitrary tie handling, clipped versus unclipped response, loss of purity, and exact equality for the two measured coefficients alone. Test the whole curve separately. Include a correlated selector and a partially polarized input to try to break the assumptions. Use the ordinary wave fractions and projective photon predictions at identical analyzer settings. The actual incoming polarization is a classical receiver premise, separate from a photon label.

Use independent finite moment optimizations over distributions on refined grids, deterministic angular integration and seed 79013 with 250,000 or more independent trials per design. Check the two deterministic moments within .001 at finest resolution and grid bounds within .0002, and simulated angular moments within .025. Preserve every failed control. Preselect $A=.8$ with exact target $L=1$, $D=0$ for a precision design. Conservative comparison at underlying $A\in[.798,.802]$ and $L\ge.995$ should imply $D\le-.007$. Use one simultaneous decision with joint false rejection below .01 including random uncertainty, contingent on the stated systematic limits. Account for the cost of resolving weak harmonics.

## Search log

~~~text
site:arxiv.org qubit hidden variables symmetric response polarization Malus law first third Legendre coefficient allowed polarization visibility single measurement rotationally invariant threshold
site:arxiv.org Legendre polynomials positivity constraints first third moment hidden variable model qubit detection probability Bloch sphere angular harmonic Malus law
site:arxiv.org spherical convolution independent detector polarization hidden state monotonicity first order third harmonic leakage spherical cap probability qubit calibration steering
site:arxiv.org thresholds optical polarization partial visibility scalar response qubit finite accuracy Legendre coefficient inequality nonlinear detector moments
site:arxiv.org Legendre function first third harmonic link Malus qubit weak values inverse polarization detector hidden classical optical local realism
site:arxiv.org spherical harmonic first third moment constraints Legendre polynomials positive distribution angular transport physical realizability scattering moments
site:arxiv.org hidden variable qubit monotone single index detector spherical harmonics first third polarization inequalities 2026
site:arxiv.org "Legendre" hidden-variable models proof correlation polarization detector response threshold third harmonic
site:arxiv.org quantum steering hidden state continuous measurement linear inequalities qubit certainty Legendre spherical harmonic detector bound 2026
site:arxiv.org positive scattering Legendre moments realizability sharp forward scattering quadrature angular distribution finite first third moments Jensen
site:arxiv.org finite Legendre moments bounds realizability condition first third moment truncated hausdorff bounds radiative transfer positivity Kershaw angular moments arbitrary order
site:arxiv.org spherical kernel first third harmonic Legendre coefficients threshold hidden variable model minimum detector fidelity approximation monotone qubit
site:arxiv.org third Legendre coefficient separation qubit Born Malus polarization classical optical threshold first moment robust calibration visibility
site:arxiv.org robust non-contextuality inequalities photon polarization hidden variable model visibility sharp parameter space 2026
~~~
