# 51W · Can three optical modes test the angle-only reduction without fitting a curve?

30 December 2026 UTC · [Source a3ecb3c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a3ecb3cbb9d3e65b3fb22c71c43c131c311ce83b) · [Plan](../RESEARCH_PLAN.md)

## Frozen comparison

Use the $m=2,k=3$ distinction of [51V](anglebins-proof.md). Compare a direct three-mode Fourier measurement to **all** shift-covariant single-angle measurements compressed to three symbols at mean phase order $B\le1/2$. Seek an analytic separation using the lowest three orders. Conventional squared-amplitude and number-state predictions are the baseline. No unknown gain is fitted. Include a normalized classical wave sampler, an exact continuous phase supplied externally, and a detector with access to more than one phase variable as scope controls.

## Closest results

* [Lu et al., Frequency tritter subsection](https://arxiv.org/pdf/1712.03992#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.030502), demonstrate the three-frequency Fourier mixer. The component is prior technology. [Nair et al., Thm 2](https://doi.org/10.1103/PhysRevA.86.022306) addresses a known alphabet. [Multi-outcome phase measurement](https://doi.org/10.1364/OE.27.010343) concerns estimation precision.
* [Measurement simulability](https://doi.org/10.1063/1.4994303) is the relevant operational comparison. [51V](anglebins-protocol.md) supplies the actual post-processing class. The single-angle intermediate constraint is narrower than all classical models. Use ordinary loss, photodetection and independent dark probabilities. The screen covers indexed literature and accessible papers, not priority.

## Decision before the calculation

Try amplitudes proportional to $(3,\sqrt6,1)$ at orders $(0,1,2)$, random phase with a late pair of opposite directions. Target a proven continuous error floor above 0.154 for the compressed class. Use $2^{20}$ equally spaced midpoint offsets per half-turn, allow 0.003 additional advantage under the null with a separate joint calibration error probability at most 0.025, and require the remaining floor at least 0.15. One primary design of 10000 independent all-launch trials. Reject for the largest integer error count whose lower binomial tail at 0.15 is at most 0.025. No secondary test.

For sensitivity, independently prepared photon numbers 0, 1, 2 with probabilities 0.004, 0.994, 0.002 in the same occupied wave mode. Per launch scramble the entire phase to an independent uniform phase with probability 0.005. Equal end-to-end detection efficiency 0.95 and independent dark probability $10^{-5}$ per gate per detector, no carry-over, one gate for all channels. No-click and coincident gates each generate a fresh uniform symbol before disclosure, never discarded. Test 0.85 and 0.98 efficiencies as controls. Compare a second threshold-mask calculation, exact three-wave probability, angular refinement and sample-size sensitivity. Require $10^{-8}$ absolute agreement of converged integrated errors, separate statistical power from numerical tolerance. No equipment or data assumed.

## Queries

~~~text
1 three-level clock phase discrimination trine signal phase receiver 3 modes canonical phase coarse graining ternary measurement Pegg Barnett phase discrimination error energy 3 level atomic clock
2 site:arxiv.org Pegg Barnett phase measurement coarse graining canonical phase observation simulation POVM quantum metrology finite phase phase discrimination 3 states
3 site:arxiv.org qutrit Fourier phase states optical measurement three path single photon phase measurement phase estimation qutrit interferometer DFT discrete phase observable experiments
4 site:arxiv.org measurement simulability POVM post processing discrimination guessing game comparison coarse graining phase Hamiltonian prepare measure device energy witness discretization
5 site:arxiv.org energy phase discrimination phase-shift keyed alphabet quantum optics three outcomes photon number coherent states imperfect visibility dark clicks postmeasurement timing receiver
6 site:arxiv.org classical postprocessing witness quantum phase measurements versus canonical phase estimator indicator average angular energy error phase only
7 site:arxiv.org discrete Fourier transform photonic qutrit frequency tritter frequency bins experimental single-photon electrooptic tritter Lu optica
8 site:arxiv.org Fourier phase measurement qutrit optical receiver Pegg Barnett tritter minimum error phase estimation clock quantum readout 3 modes single photon
9 site:arxiv.org threshold photon detection tritter dark counts single photon beamsplitter probabilities no click coincidence detectors efficiency experiment linear optics loss multinomial threshold time bins
10 site:arxiv.org qutrit quantum Fourier transform three path single photon experiment interferometer time delay quantum phase estimation 2026
~~~
