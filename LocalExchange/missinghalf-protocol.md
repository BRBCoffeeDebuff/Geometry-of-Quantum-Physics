# 76I · Can the other port tell us which frequencies reached the energy meter?

1 January 2027 UTC · [Source bd278748](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bd2787482022f3aab339374c8ea00b74ca67db67) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior checks

Try to remove the route log in [76H](latefork.md) with a vacuum input at a passive mixer. Prepare a known *sum* of angular frequencies. Measure total energy at the left port and total clock frequency at the right. Check every proportionality at once. Ask whether a small residual tests each input component even for quantum superpositions and whether any inference survives in a continuous wave. The input split rule is a hypothesis to challenge.

* [71V](balancedquiet.md) already uses binomial routing of each occupied mode, a count and one energy meter. [64M](oneslope.md) and [64N](twobatches.md) use the route log. [26M](../Fields/energy-proof.md) uses a passive split, conversion and Doppler calibration. [75Z](spectralmatch.md) tests a spectral law on one-particle probes with coherent filtering. [76F](bandspread.md) uses regression on two source mixtures. None of those defenses of a particular apparatus supplies a new quantization postulate.
* [Parametric downconversion, Eq. (1)](https://arxiv.org/pdf/1504.07760#page=1), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.92.023812), uses the pump as a frequency sum. [Ghost infrared spectroscopy](https://arxiv.org/abs/2608.30460), preprint, uses correlated spectra to read a sample in one arm from the other. We ask about a conserved energy reading independent of clock calibration. A sum of frequencies in radians per second must be checked without using the very energy law on trial.
* [Partition noise in split spin ensembles, §3.3 Eqs. (78)–(80) and App. D](https://arxiv.org/pdf/2104.05663#page=14), [Quantum](https://doi.org/10.22331/q-2023-02-09-914), calculate split second moments. [Ozawa, Thms. 3.1 and 3.4](https://arxiv.org/pdf/quant-ph/0501081#page=7), [Ann. Phys.](https://doi.org/10.1016/j.aop.2005.08.007), concerns perfect correlations on states. See also the differential detection and sign literature in [76H](latefork-protocol.md). Conditional binomial sampling, moment identities and spectral matching are prior methods. The narrower issue here is identification of an additive energy law from different aggregate observables on opposite arms.
* Public articles and indexed excerpts, including optical, many-body and measurement searches. No priority claim.

## Before computing

Use a finite one-particle space, finite occupation, one input and vacuum, and identical transmissivity t for all modes. Test total clock frequency 4 prepared as a superposition of frequencies 1 plus 3, two 2s, or a single 4. The proposed null is any constant positive action on the occupied components. Compare ordinary quantum light to a continuously divided classical pulse, and to a random division of individual contributions. Measure the left energy in independent units and the right angular sum. Keep all empty ports. Check t=0, 1/4, 1/2, 3/4, 1. Controls include cancellation within pairs, a noncommuting trial observable, a missing frequency, a second occupied input, clock spread and continuous division. Compare exact output amplitudes with an independent operator calculation to $10^{-10}$. Treat all exploratory choices separately. At t=1/2 use 40 attempts per primary test of paired inputs 1,3 whose energies are both 2. Allow .05 absolute error on the left and initially exact clock information. Reject if no positive slope fits all attempts, using a simultaneous .001 calibration allowance. Seed 76009, 10,000 simulated tests. Require a bound for imperfect sums and distinguish null rejection from inference after a pass.

## Search log

~~~text
beam splitter vacuum two output ports multimode spectral resolved photon number joint statistics generating function binomial thinning frequency dependent loss full counting statistics
balanced beam splitter vacuum weighted number difference variance second quantization observable one-particle density matrix arbitrary multimode shot noise
random partition energy measurement beam splitter joint energy photon number calorimeter statistics generating function cumulants
arxiv arbitrary input beam splitter vacuum factorial moment generating function independent losses full counting photons multinomial theorem coherent inputs
beam splitter homodyne photon difference generalized observable arbitrary multimode quadrature Naimark second quantization occupations
site:arxiv.org number difference shot noise balanced beam splitter Lieu Zmuidzinas flux correlations
calorimetry beam splitter broadband Fock energy-number correlations pulse partition energy frequency common scale
site:arxiv.org beam splitter transforms number state binomial conservation total photon number Campos Saleh Teich SU 2 vacuum
site:arxiv.org shot noise weighted observables frequency balanced beam splitter energy difference measurement one particle density matrix normal order correlations
two-body from beam splitter splitting photon noncommuting spin observables product subensembles variance witness collective observables anticommutator fixed magnetization
split spin squeezed states two subsystems random splitting moments local observables number difference entanglement witness atom loss variance formula
cross shot noise different weights weighted counts split samples measurement bispectrum intensity mapping cross power shot noise luminosity weighting same object
quantum measurement anticommutator correlations observable noncommuting beam splitter splitting ensembles cross moments fixed particle number HBT second moments
site:arxiv.org normal ordered correlation functions arbitrary observables second quantization Wick product dGamma(A)dGamma(B)
quantum optics beam splitter measure normally ordered moments of two different observables using beam splitter single input fixed total n photon moments
SPDC heralded photon conditional frequency inferred from idler pump frequency calorimeter energy measurement entangled pair absolute calibration h Planck constant
quantum optics spectrometer idler predicts signal energy frequency anticorrelation pump heralded measurement quantum energy conservation single photon transition edge sensor
site:arxiv.org ghost spectroscopy SPDC pump frequency energy anticorrelated photon pairs inferred spectroscopy frequency idler
site:arxiv.org beam splitter attenuation vacuum second moment normal ordering formulas bosonic pure loss channel observables photon statistic Fano factor
site:arxiv.org measurement noise model Ozawa perfect correlation proxy quantum rms error observable squared norm energy
site:arxiv.org light beam splitter correlations split spin ensembles number phase uncertainty relations bipartite entanglement partition noise
~~~
