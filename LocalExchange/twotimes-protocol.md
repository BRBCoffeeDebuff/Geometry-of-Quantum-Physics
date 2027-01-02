# 78R · Can real delay lines replace ideal phase rotations for a finite pulse?

1 January 2027 UTC · [Source 9d8ae7a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9d8ae7a3ceb7e8894029c03ebda7744442cc9257) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest work

Use [78Q](threecounts.md), including its fixed four-flag cost, seven settings and rewired private station A. Replace rotations by common propagation delay $S$ and an extra nonnegative delay to A. Select independent target **total** delays $S\in[0,W]$ and $T\in[W,2W]$ uniformly. The extra delay is $T-S$. Test if this produces a quantitative lower bound without a common-frequency approximation, even for an isolated classical reader that knows the absolute time precisely. Require that repeated inputs are identical under pure time translation in all modes, allowing small fixed additional delays at each occurrence. Compare with independent positive increments, where arrival times share the first delay.

* [Communicating without shared reference frames, Sec. III, Eqs. 10–11](https://arxiv.org/pdf/1812.08053#page=3), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.99.052315). A compact uniform average represents ignorance in a one-parameter noncompact group. Their quantity is recovered quantum state quality. Here the observable is a score of simultaneous flags at fixed physical locations with different histories of the delay.
* [Gouzien et al., Sec. II, Eqs. 1–6](https://arxiv.org/pdf/1807.00722#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.98.013833), integrate detection densities in a gate with timing jitter and recovery. [Larsson and Gill, abstract](https://arxiv.org/abs/quant-ph/0312035), [EPL](https://doi.org/10.1209/epl/i2004-10124-7), show why setting-dependent coincidence filtering matters. This is one local apparatus with a common fixed launch clock and no event pairing.
* [Highly efficient broadband optical delay, abstract of preprint](https://arxiv.org/abs/2509.02096), [journal DOI](https://doi.org/10.1063/5.0305471), reports retrieval 95.390(5)% for a 687 ns single transit in a device with discrete steps. [Switched fiber delay line](https://arxiv.org/abs/2606.16741), Dec 2026 revision, preprint. Neither establishes private continuously uniform delays with no distinguishing waveform changes at the required end-to-end efficiency. Searches included later reference-frame, optical and contextuality studies, open texts and indexed records. No claim of priority for translation averaging or flag bounds.

## Predeclared comparisons

Units ns. Set $W=1$, extra row delays between 0 and .004 ns, fixed before the target draws. Give each repeated path a different pair. Take the same one-photon spatial state as 78Q with a common Gaussian temporal intensity of standard deviation .05 ns, .03 ns independent Gaussian readout noise on a calibrated clock, efficiency .95 before timing cuts, fixed gate from −.25 to 2.25 ns relative to nominal launch and common baseline. Derive the gate law from the waveform and verify by numerical integration and independent sampling. Include different spectra in the two populated paths and check dark-port violations. Classical fields are unrestricted before randomization. Gate, space and time readouts stay local. Check whether hidden spatial or spectral marks or rounding all target times to a digital grid can defeat the guarantee. Compare shifts with a carrier rotation on a short pulse. Test near endpoints and a rectangular activation rule attaining the translation distance. Try adversarial discontinuous readers, a disclosed-control failure, and a common-only control.

Check the signed-sum bound by a separate finite probability optimization over repeated edges and permitted marginal deviations. Investigate whether private errors must be summed or can be coupled. Test no shifts and much larger shifts, including .01 ns held out, and vary gate width separately. Seed 78018. Use at least two refined numerical grids with analytic probability error below $10^{-8}$ on the finest for the reference detector. For random samples use 50,000 or more launches per setting and flag discrepancies over .015. Timing integration grids are not independent shots.

Use a single prospective decision for the registered wide gate and no spectral mismatch, conditional fault budget .005 for a whole gate on each side, .001 calibration risk and .001 one-sided conditional exponential bound as in 78Q. Choose largest total cost cutoff, powers of two starting at 2,048 launches through 32,768 targeting protected power .99. State whether present hardware data justify such an experiment. Controls are diagnostic only.

## Search log

~~~text
site:arxiv.org time reference twirling noncompact time translation uniform random interval quantum clocks partial twirl reference frames time pulse delay finite Haar
site:arxiv.org random time delay optical photon phase twirling finite pulses temporal modes relative time clocks average translation probability reference frames resource
site:arxiv.org optical broadband phase shifter time delay finite bandwidth frequency dependence linear phase quantum interference wave packets detector gating
site:arxiv.org random time shifts broadband pulse optical receiver classical phase sensitive Kochen Specker test contextuality detector time tags delay measurement dependence
site:arxiv.org detector control independent jitter time detection loophole contextuality Kochen Specker experimental timing coincidence windows fixed time slots
site:arxiv.org marginal coupling uniform random delay total variation linear shifts robustness randomized smoothing interval optimal memory
site:arxiv.org group averaging approximate invariance Følner optical clock reference random time shifts noncompact quantum states limits 2026
site:arxiv.org photon detection time windows noncontextuality correlated clocks optical parity proof independent random delays synchronized settings path detector
site:arxiv.org optical random delay line synchronized time slots programmable true time delay single photons gating dispersion paths fiber quantum photonics
site:arxiv.org noncontextuality operational equivalence physical delay errors contextuality optical intensity switching test repeated receiver state-dependent KS circuits contextuality 2026
site:arxiv.org timing jitter convolution random delay line photon counting single photon quantum temporal mode probability integral translated gate POVM
site:arxiv.org time reference frames noncompact group translations quantum information averaging divergence time bounded reference twirling 2025 2026
site:arxiv.org exact time of flight jitter flag preassigned local hidden variables coincidence contextuality measurement times fixed gates time tags Larsson 2014 2026
site:arxiv.org "Communicating without shared reference frames" noncompact time translations 2024 2026 partial G twirl recovery operations
site:arxiv.org temporal pulse random optical delay averaging shared random time single photon interference noncontextuality independent relative phase rotation
site:arxiv.org active switched true time delays arbitrary continuously tunable bandwidth optical single photon pulses synchronization differential delay 2026
site:arxiv.org coupling uniform distribution shifted interval total variation independent uniform additive shared noise correlation equality maximal coupling robust probability translations
site:arxiv.org Kochen Specker photon detector timing contextual hidden variable model event simulation classical fields projection contextuality delay time cells
site:arxiv.org frequency space quantum contextuality temporal modes delay line measurements correlations path length experimental Kochen specker
site:arxiv.org deterministic single photon time delay hardware jitter theorem finite interval random unitary delay detector modes optical response 2026
~~~
