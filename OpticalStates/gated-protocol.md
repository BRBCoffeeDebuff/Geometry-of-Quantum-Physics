# 37X · A separate signed meter

29 December 2026 UTC · [Source 37f0e2b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/37f0e2b6c1d1fdbde7ce158b83cba8279830806b) · [Timing obstruction](deadline.md)

## Question

Instead of representing the full orientation by a simultaneous rotation of norm one, simply accumulate half the signed area integrand $f g'-g f'$ for two real primitives. Does this give a stable gated record controlled by the full [33G action](../ActionScale/boundary-proof.md)? Test a smooth gate and a past reference value averaged over an interval. Can continuously measured contributions with a fixed maximum time span sum to the correct area on every pulse? Compare a gain-adjusted [37V](mixer-proof.md) bank.

## Prior work

* [37T Eq. 1](turning-proof.md) and its [sources](turning-protocol.md) give the full derivative pairing of the standard current. [Higher P-symmetric Ekeland–Hofer capacities p. 5, definition of A](https://arxiv.org/pdf/2102.00600#page=5) writes the half-Sobolev signed area on a periodic loop as a difference of squares. [Massless scalar in 1+1 dimensions](https://arxiv.org/pdf/math-ph/0511064#page=3) treats changes of test space including constants and charges. Infrared dependence of field primitives is familiar.
* [Brasco, Gómez-Castro & Vázquez, Lemma 5.1](https://arxiv.org/pdf/2007.08000#page=17) gives logarithmic cutoffs of vanishing seminorm at the critical exponent, including $n=1,s=1/2,p=2$. Treat this obstruction to an absolute reference as known. [Chen's identity, Lemma 1.2](https://arxiv.org/pdf/1903.03779#page=3) gives the cross term in concatenating paths. The earlier references there and [later work on rough-path locality](https://arxiv.org/abs/2609.05974) concern iterated integrals and rough signals. Our inputs can be smooth. No stochastic path hypothesis.
* Search included compact multipliers, capacity, symplectic actions, geometric paths, chiral fields and later literature. Locations use arXiv versions. Limited abstract or extract access to some references. No priority claim. Residual problem is the simultaneous demand of finite temporal span, action stability and additive accumulation under the proposed optical rule.

## Fixed comparisons

1. Full real pulses have zero-integral fields, zero primitive before and after, and no duration bound. Compare the full area, a weighted gate and an independently centered version subtracting a mean measured before the gate. Test removing the anchor, an imposed low frequency, a longer pulse and reversing orientation. Verify whether the full area can be accumulated causally without a bounded finite window. If claiming an impossibility for a wider class, specify locality, regularity, combination rule and counterexamples upon removal.
2. Use $f=M$ for $|t|\le2$ with logarithmic taper to zero at $2e^L$, $M=\sqrt{L/\pi}$. Gate $\chi=(1-t^2)_+^3$, $g=t\chi$. Anchor by the mean on $[-2,-1]$. Primary case $L=\pi$. Hold out $2\pi$ and change the sign and width. Compare a full integral and a reference measured locally. Use a separated rectangle as a second test of additivity. Try to falsify simple bounds by direct quadrature and an independent energy calculation. Target $10^{-9}$ on algebraic identities. Separate time support, bandwidth and discretization.
3. Primary analogue readout is gated signed area in fixed action units. For the one specified test encode a meter value $z$ as probability $(1+z)/2$ for $|z|\le1$ only. Compare a long-running integrator to the anchored meter. Fixed midpoint decision, .005 absolute bias per probability and .01 one-sided risk. Compare standard signal processing and the calibrated complete optical phase without assigning a count law to the gate.

## Search ledger

~~~text
n9407  localized symplectic form chiral current circle cutoff half Sobolev H1/2 test function multipliers constants infrared gauge local algebra U(1)
n9408  homogeneous fractional Sobolev H1/2 R zero capacity of compact sets logarithmic cutoff critical dimension constancy approximation product compact supported smooth multiplier bounded
n9409  rough paths Levy area H^1/2 critical Besov space symplectic integral continuity fractional Sobolev preservation localized area half derivative loop integral
n9410  harmonic analysis H 1/2 commutator localized area distribution Jacobian compensated compactness BMO sharp Sobolev estimate symplectic action
n9411  site:arxiv.org critical capacity fractional Sobolev logarithmic cutoff W^{s,p} sp=n constants homogeneous Sobolev 1/2 density capacity compact sets
n9412  site:arxiv.org H1/2 symplectic action functional fractional Sobolev loop area differentiability continuous closed curves Floer theory
n9413  site:arxiv.org chiral boson current massless scalar field infrared problem test functions constants half space localization entanglement Sobolev
n9414  site:arxiv.org action closed curves symplectic area H1/2 path area endpoint discontinuity Levy area at critical regularity bounded variation
n9415  site:arxiv.org multiplication cutoff homogeneous Sobolev spaces critical s=d/p BMO fractional Poincare constant multiplier
n9416  site:arxiv.org fractional Sobolev compact homogeneous H1/2 logarithmic energy capacity interval half derivative Moser Trudinger real line fractional logarithmic cutoffs estimate sharp
n9417  site:arxiv.org 2025 2026 symplectic area localized phase space gate cutoff half fractional Sobolev infrared constant reference chiral scalar field
n9418  Brasco Gomez Castro Vazquez homogeneous fractional Sobolev spaces critical dimension sp=n constants logarithmic cutoff null sequences
n9419  Pistoia Martinazzi fractional Moser Trudinger one dimensional sharp fractional Laplacian half norm Moser function extremal logarithmic sequence H^{1/2}
n9420  Hofer Zehnder Ekeland Hofer index symplectic action functional H 1/2 loop space Fourier modes H1/2 form
n9421  massless scalar field two dimensions infrared zero modes Weyl test functions chiral algebra constants current vacuum sector
n9422  site:arxiv.org Chen identity Levy area concatenation closed loops piecewise polygon antisymmetric second level path signatures cross terms increments
n9423  site:arxiv.org finite memory approximate area phase cocycle additive bounded local density rough paths Chen relation Holder 1/2 obstruction Levy area critical
n9424  site:arxiv.org temporal locality symplectic form density current cohomology compact interval chiral bosons charge transporter localized symplectic form
~~~
