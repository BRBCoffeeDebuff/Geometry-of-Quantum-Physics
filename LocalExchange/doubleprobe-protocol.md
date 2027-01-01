# 72D · Can an apparatus that responds to a packet stay below a fixed particle cutoff?

1 January 2027 UTC · [Source 9f519264](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9f51926416f6f8543f74f5d9c7d13d6d95c9199d) · [Plan](../RESEARCH_PLAN.md)

## What is being tested

In [72C](largerscale.md) retain bounded product locality, polynomial cyclicity and the Maxwell Wick formulas. Try to copy a nonzero matrix element of one bounded local observable against a remote k-particle polynomial into a nonzero matrix element of **two separated copies** against a pure $2k$-particle packet. Check whether iteration rules out a common finite cutoff for apparatus products even if there is no sharp measurable scale. Keep the conclusion for a single operation distinct. Do not assume the invariant vacuum is unique or that products of spatially separated correlations factorize into numbers.

* [De Bièvre, §4.5 Theorem 1](https://arxiv.org/pdf/math-ph/0511037#page=35), [published chapter](https://doi.org/10.1007/3-540-32579-4_2), generalizes Knight's theorem excluding strictly localized finite-particle states for strongly nonlocal dispersion. [Borchers, Buchholz and Schroer](https://arxiv.org/abs/hep-th/0003243), [CMP (2001)](https://doi.org/10.1007/s002200100411), study polarization-free generators, wedge localization and the scattering matrix. Neither a strict localized unitary excitation of ordinary Fock space nor an interacting scattering result is the question here.
* [71B](onebit.md) identifies invariant components, cyclic packet spaces and a nontrivial silent flag. [71A](onemeter.md) and [72C](largerscale-protocol.md) specify the product hypothesis. [70Y, Step 1](sharpfields.md) supplies the translation average and why the invariant part can be bigger than a line. The threshold analogy below concerns commuting Gaussian variables.
* The external search covered spacelike clusters, asymptotic creation, vacuum degeneracy, N-extremal measures, older localization work and later use in free fields. Some sources were accessible only as abstracts. The point to isolate is the mixed apparatus and polynomial correlation at separated sites with **only form commutation**. A proof would close a restricted case of [71C](quietalgebra.md). It would not settle a theory admitting arbitrarily high responses.

## Predictions and controls

Test the mixed correlation after subtracting intersite contractions (Wick ordering). Compare against a squared one-site correlation, including its dependence on the hidden scale. In reference units use independent unit Gaussians $Y_i$ and linked field probes $X_i$ with unit conditional variance before rescaling, conditional normalized correlation .8 with $Y_i$ and common pair covariance .20 between the normalized X variables from shared independent Gaussian noise. Use the sign of $Y_i$ or its positive indicator. Multiply the X variables by a shared $\sqrt V$, with $V=.5,1.5$ equiprobable. Compare one, two and four copies, an independently re-drawn gain at separated sites, zero cross covariance and a disconnected sign. Include eight copies in exact calculations. Check the common-noise subtraction separately with indicator readouts. Compare independent Gaussian integrations to $10^{-9}$ and direct sampling with seed 72004 at 20,000 and 200,000 attempts to five standard errors plus $10^{-9}$.

Proposed analogue check only for the two-site sign statistic $X_1 X_2$ times the two signs, at the shared gain. Reject a disconnected, zero-mean model at sample mean above .20, 100,000 independent pairs, absolute bias .02, second moment at most 2. Require both risk bounds below .001 by a variance bound. Calibrate the source covariance, gain variation, thresholds, recorded signs and the treatment of missing trials independently. No finite number of measured responses can certify an infinite hierarchy.

## Search log

~~~text
product locality Wightman fields bounded local operators weak commutants vacuum factorization clustering remote Wick products affiliation common self adjoint extension
translation invariant vacuum degeneracy decomposition sectors central decomposition local nets vacuum states spatial mean weak limits cluster theorem
N extremal indeterminate moment problem shifted measure remove mass finite index determinacy evaluation Berg Duran polynomials closure codimension theorem
indeterminate moment problems Jacobi extensions compression weighted space kernels extremal measure polynomial inclusion v^k
Borchers Wightman weak commutants bounded matrices sector decompositions translation invariant kernels field theory generalized free fields central commutators
weak local form domains angular commutants positive metric Poincare field nets bounded operator asymptotic fields relative locality theorem
Haag Ruelle scattering asymptotic fields massless photons locality bounded local observables creation annihilation finite energy estimates Buchholz Dybalski
energy bounds annihilation operator photon field smeared estimates |k|^{-1/2} massless Nelson operator Fock lemma
compact spectral energy momentum cutoff locality bounded operators AQFT domain asymptotic photon fields smooth time translations Haag Ruelle
field localization weak commutation asymptotic spacelike remote translated creation operator field vector photon number finite energy bounds
AQFT Haag Ruelle clustering remote spectator fields creation annihilation asymptotic particle domain energy estimate number operator Fock compactness operators
local operators vacuum polarization infinite particle number theorem free field bounded operator localized vacuum vector finite Fock Knight theorem
vacuum polarization local particle creator algebraic quantum field theory bounded operator polarization-free generators theorem Buchholz Borchers Schroer
Reeh Schlieder theorem unbounded local observable finite particle vector free field strictly localized states Knight Licht De Bievre
cluster theorem Wightman functions spacelike factorization degenerate vacuum projection products invariant part pure phases relativistic QFT theorem
bounded local operator free field finite particle number quadratic vacuum correlations bounded polarization cloud finite particle condition vacuum Ogawa
~~~
