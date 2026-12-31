# 64W · Can a clock report both the time and a sharp payment?

31 December 2026 UTC · [Source 07f3b33a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/07f3b33a929cab06bc74b1e6e1c13d7987e40669) · [Plan](../RESEARCH_PLAN.md)

## Smallest target and prior work

[64B](colorcost.md) allows a single-mark energy distributed as $E=\omega J$ in the absence of background. [64V](clockloop.md) tests time and a **filter label**. Put an actual energy value alongside a real-valued timestamp in a normalized positive quadratic measurement on the positive-frequency line. Give only the time marginal covariance under delays. Can $J$ have a nonzero sharp component? Bound the beat between disjoint finite bands using the energy law, including singular distributions, and find an attaining joint readout if possible.

* [Cassinelli, De Vito and Toigo, Theorem 2 and affine example on pp. 8–9](https://arxiv.org/pdf/quant-ph/0302187#page=9), [JMP](https://doi.org/10.1063/1.1598277), classify fully covariant joint measurements on the affine group. Their displayed positive-frequency formula uses a trace-one seed. [Toigo's thesis, Theorem 1.2.2](https://arxiv.org/pdf/math-ph/0505080#page=15), develops the representation machinery. No need to reclassify those devices.
* [Carmeli, Heinonen and Toigo, Proposition 7 and Corollary 8](https://arxiv.org/pdf/quant-ph/0504168#page=8), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/23/012), replace a joint measurement by a covariant one for position and momentum with additive smearings on the full line. Here frequencies are positive and error multiplicative. [Hegerfeldt, Muga and Muñoz, §III Eq. (21)](https://arxiv.org/pdf/1005.4991#page=3), [PRA](https://doi.org/10.1103/PhysRevA.82.012113), describe covariant clocks.
* [Kiukas et al., Proposition 1](https://arxiv.org/pdf/2011.07239#page=2), [PRA](https://doi.org/10.1103/PhysRevA.105.012205), give the coherence versus classical overlap inequality for discrete bases. [Van Enk, Eqs. (37)–(40)](https://arxiv.org/pdf/1705.09033#page=5), [PRA](https://doi.org/10.1103/PhysRevA.96.033834), treats a filtered time gate. The task here is a continuous-frequency implication for one action law under marginal time covariance. Searches included later work, uncertainty and timing. Only indexed material and available texts were examined. No priority claim.

## Design before calculation

Use equal normalized rectangular action bands $[1,1.1]$ and $[2,2.1]$ with equal phase, frequency difference one in angular units. Calibrate a lognormal payment with median one and log width .2. Compare a positive square-root filter bank to separate energy and ideal time draws. Fourier-propagate complex amplitudes on a finite grid and compare the first clock moment with the analytic overlap averaged across the band to $10^{-6}$. Refine spectral and energy meshes separately. Hold out other widths, a two-atom law and a missing payment.

For one primary test use the cosine of the recorded time in these units, multiplied by two. Use 100,000 independent one-excitation launches, seed 64023. Reject the specified joint upper bound for an excess above .08 with absolute combined bias at most .025. Retain every launch, scoring invalid reports zero and counting their effect in the budget. State what is needed for an actual energy reading.

## Extension of the screen before the general proof

The numerical checks above concern the specified scale family. For the argument also examine arbitrary diagonal classical kernels with a standard Borel output. Is a single common dominating measure necessary for a delay-covariant time marginal? [Pellonpää, Theorem 1 and Remark 2](https://arxiv.org/pdf/1308.3154), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/5/052002), require post-processing of a rank-one observable. Neither marginal here needs rank one. Further searches follow. No general classification of all joint measurements is sought.

## Search log

~~~text
site:arxiv.org affine group covariant POVM joint measurement time energy scale positive frequencies wavelet Cassinelli De Vito Toigo trace-class wavelet
site:arxiv.org energy time observable joint covariant dilation time translations energy POVM wavelet affine Weyl Heisenberg photon detection
site:arxiv.org joint time frequency measurement single photon wavelet positive scale time POVM visibility detector energy filters spectral resolution
site:arxiv.org joint measurable observables continuous spectrum time energy covariant time operator semibounded smearing absolutely continuous
site:arxiv.org Hellinger joint measurable time energy covariant continuous observables compatibility smearing frequency entropic time Hilbert space
site:arxiv.org affine group wavelets photon time detection spectral response energy measurement square integrable POVM coherent states 2026
site:arxiv.org position momentum observables jointly measurable absolutely continuous marginal Carmeli Heinonen Toigo smearing theorem 2005
site:arxiv.org time energy measurement "affine group" covariant time observable frequency Klauder positive energy Poincare wavelet POVMs
site:arxiv.org time energy joint measurement clock "covariant" conjugate observables unsharp continuous semibounded spectrum time frequency POVM measurable
site:arxiv.org "affine group" covariant "Cassinelli" POVMs 2025 2026 Cohen wavelets localization operators
site:arxiv.org "absolutely continuous" compatible observables "time" smearing position momentum POVMs covariant commutative spectrum compatibility 2025 2026
site:arxiv.org "time and energy" covariant joint measurements "time observable" 2026 quantum clocks incompatibility
site:arxiv.org covariant time observables absolutely continuous generator spectrum Holevo Giannitrapani joint time probability imprimitivity clock
site:arxiv.org absolute continuity observable covariant time translates generalized imprimitivity theorem positive operator measure time operator Holevo representation
site:arxiv.org quantum state discrimination time shift uniformly spaced unknown delay energy conditional covariant measurement dimension success probability clock readout
site:arxiv.org quantum clock time telling dimension frequency number measurement success distinguishability delayed states Chiribella Yang accuracy time localization
site:arxiv.org measurement finite precision time translation energy conservation timing information quantum clock resource asymmetry single shot guessing probability
site:arxiv.org conditional energy distribution absolute continuity time of arrival measurement complementarity quantum clock uncertainty energy joint covariant 2026
site:arxiv.org covariant time observable kernel shift characteristic operator energy coherence thermal clock Fourier modes Holevo time complementarity incompatible observables 2025
site:arxiv.org "joint measurability" "Hellinger" covariant observables continuous kernel compatibility energy time delay phase 2026
site:arxiv.org "incompatibility" "time" "energy" compatible time observables absolute continuity operator bimeasure joint covariant group positive half line time kernel
site:arxiv.org "asymmetry" "modes" clocks preserved coherence time translation covariant frequency multiplier quantum reference frames
site:arxiv.org "time operator" Holevo structure "covariant" kernel time-of-arrival POVM energy half line positivity Fourier 2025
site:arxiv.org "absolutely continuous" "jointly measurable" "dominated" commutative observables absolutely continuous POVM smearings position Markov kernels
site:arxiv.org "joint measurability" observable "covariant" kernels compatibility Markov continuous outcomes quantum observables time translations Pellonpaa continuous spectrum
site:arxiv.org jointly measurable abelian POVM commutative measurement joint observable covariant "post-processing" markov kernels absolute continuity nonatomic
site:arxiv.org "joint observable" "absolutely continuous" location marginals smearing positive operator measures momentum covariance Carmeli
"compatibility" "covariant time observables" absolute continuity energy smearing diagonal joint observable frequency Hellinger
~~~
