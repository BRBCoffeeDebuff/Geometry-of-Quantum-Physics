# 66H · How many internal modes does one late histogram require?

31 December 2026 UTC · [Source 6915923f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6915923f7fb74b82f547980ba7b91e610b258016) · [Plan](../RESEARCH_PLAN.md)

## Screen

Keep linear passive stationary optical envelopes with an empty receiver, finite internal dimension and calibrated input and output boundaries. Test [66G's](holdpulse.md) one-resonance bound with additional resonances. Seek a lower bound on the number of storage amplitudes from unconditioned late light alone. Probe different input waveforms supported in one time interval. Pay attention to correlations between nested tails of one histogram.

* [Miller, Eq. (7)](https://arxiv.org/pdf/0710.3575#page=5), [PRL](https://doi.org/10.1103/PhysRevLett.99.203903), relates possible delay in bits to structural resources via orthogonal signals. [Coupled resonator buffer, Fig. 3](https://arxiv.org/pdf/1311.3000#page=3), [Nature Communications](https://doi.org/10.1038/ncomms3725), measures a delay histogram. [Tabak and Mabuchi, §5.2](https://arxiv.org/pdf/1510.08942#page=8), [EPJ Quantum Technology](https://doi.org/10.1140/epjqt/s40507-016-0041-9), interpret cascaded passive factors including propagation delays. Multiple cavities can delay light. That is known.
* [On the link between storage functions of allpass systems and Gramians, Thm. 3.1](https://www.ee.iitb.ac.in/~belur/pdfs/c17cdc2.pdf#page=3), IEEE CDC 2017, and [Yamamoto and James, Eq. (20)](https://arxiv.org/pdf/1403.1698#page=13) supply the energy and orthogonal-mode ingredients. [Dambre et al.](https://doi.org/10.1038/srep00514), Theorem 4 and surrounding discussion of memory capacity, study a related dimension count for tasks on random inputs. Our calculation uses the usual finite-rank map from past to future outputs and the sum of squared responses to orthogonal inputs. Treat this as prior mathematics.
* Look for a usable **sum over delayed fractions of one pulse**, and an equality for complete sets of input shapes, in place of a delay fitted to the center of a return. Searches included later device and computational memory studies. No priority claim.

## Predeclared comparison

Use a unit rectangular pulse, followed by vacuum. Measure every output with a common reference plane, count mass after time 1 and after time 2, reading until 18. The second group is part of the first. Use two identical single-port resonant factors in series, amplitude rate 1.6, zero extra travel time. Compare one factor and several. Test loss by attenuating the readout, and break the reference-plane condition by adding a free external delay.

Use 10,000 independent one-excitation launches, seed 66008. Score the number of the two cutoffs already passed by a valid output, zero for missed or late arrivals beyond the read window. With combined bias at most .02 reject dimension at most one for mean above 1.07. The remaining order, pulse and delay scans are controls. Test the predictions with both ODE and exact convolution or matrix propagation to $10^{-8}$. Refine a set of orthogonal input modes and a maximum wait separately.

## Search log

~~~text
site:arxiv.org optical resonator capacity finite time pulse delay retention delay bandwidth number of resonators dwell time optical delay line bound stored energy dimension
site:arxiv.org lossless passive linear systems finite horizon Gramian output delay impulse response first moment McMillan degree energy Hankel singular values conservation temporal modes
site:arxiv.org time delay pulse memory capacity mode number single photon passive linear multimode cavity delay line Bessel Pade approximation
site:arxiv.org sum rule time delay passive resonator modes Wigner Smith density of states integrated group delay cavity coupled resonator optical waveguide
site:arxiv.org maximum energy storage given storage time passive two-mode linear memory photon non-normal passive system time bandwidth product reciprocal coupling
"delay-bandwidth" "number of resonators" optical energy temporal modes limits storage passive allpass coupled resonators
"number of resonators" "delay-bandwidth" Khurgin Tucker cascaded resonators group delay bandwidth Miller fundamental limit optical delay lines
first moment impulse response "McMillan degree" "lossless" norm Hankel operator all-pass finite memory functions sum
"impulse response" energy centroid "all-pass" "order" time weighted energy total group delay integral all pass filter continuous time Hankel operator
site:arxiv.org all-pass cascaded cavities delay approximation time delay group delay linear quantum systems transfer functions distributed zero-pole factor Potapov
"optical delay lines" "energy" capacity number of modes Miller fundamental limit delay line orthogonality temporal modes
Hankel finite rank energy impulse shift orthogonal inputs "memory capacity" Jaeger Dambre linear time invariant passive networks
"Hankel operator" "singular values" lossless systems Hankel norm all-pass dimension passive linear systems all equal one operator rank energy theorem
"Dambre" "Information Processing Capacity of Dynamical Systems" Theorem 4 memory capacity orthogonal inputs independent linear dimension
"Cascaded" "resonator" "optical delay lines" slow light resonator allpass phase group delay coupled ring delay bandwidth 2025 2026 limit
"On the link between storage functions of allpass systems and Gramians" doi CDC 2017
"Theorem 4" "capacity" "Information Processing Capacity of Dynamical Systems" Dambre bound N orthogonal functions 2012
site:arxiv.org all-pass delay lines ring resonators group delay finite bandwidth single photon optical buffer silicon chip delay time resonator coupled waveguide 2025
~~~
