# 61J · Can a receiver that stores wave amplitudes protect the same ordering?

31 December 2026 UTC · [Source 2ecaa32c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2ecaa32cdc5bb0a97ce5ba1c12a99227ae99db8b) · [Plan](../RESEARCH_PLAN.md)

## Proposed distinction

[61H](memory.md) adds powers. An ordinary passive filter can add complex amplitudes first, then square. Compare two devices with identical response to each isolated impulse. On a fixed observation time slice take the filtered history to be delayed and attenuated. Test whether a finite number of coherent response modes can enforce no enhancement for **every** complex input. Separate the rank of this instantaneous quadratic form from the number of persistent physical coordinates in a device.

## Literature

* [Douglas, Proc. AMS 17, 413–415 (1966), theorem on p. 413](https://home.agh.edu.pl/~rudol/Operat/DouglasFactorizationLemma.pdf#page=1), [DOI](https://doi.org/10.1090/S0002-9939-1966-0203464-1), equates operator majorization with range inclusion and factorization. In finite rank only the elementary kernel inclusion is needed. Independence of finitely many right shifts follows from causality. The theorem is prior work.
* [Raymer and Banaszek, Opt. Express 28, 32819 (2020), Eqs. 3–12](https://arxiv.org/pdf/2008.09280#page=4), [DOI](https://doi.org/10.1364/OE.405618), decompose time-frequency filters by singular modes. [Van Enk, PRA 96, 033834 (2017), Eqs. 37–46](https://arxiv.org/pdf/1705.09033#page=5), [DOI](https://doi.org/10.1103/PhysRevA.96.033834), integrates translated single-photon effects and defines their purity and effective dimension. These results make multi-mode responses standard. Our question imposes a particular order for all pulses before choosing a monotone decision.
* [Fitzke et al., New J. Phys. 24, 023025 (2022), Eqs. 2–6](https://arxiv.org/pdf/2110.10484#page=4), [DOI](https://doi.org/10.1088/1367-2630/ac5004), reconstruct time-dependent counter responses. A list of isolated pulse intensities cannot by itself fix coherent cross terms between different inputs. See [61D](ordering.md) for the existing finite-setting comparison and [61G](delayed.md) for a delay applied to light before a power measurement.
* Searches by invariant subspaces, positive operators, optical filters, timing and temporal modes, including recent articles, give no basis for a priority claim. The task is to combine these known tools into an exact diagnosis and a small calibration probe.

## Predeclared checks

Use a scalar field in a transmitted polarization, $w=0.98$, and 8, 16, 32 and 64 age bins. Compare a geometric impulse response and a coherent mode with its square-root amplitudes, then interpolate and permit margin. Test every impulse and all possible input vectors via diagonalization. Independently sum complex fields for a phase scan of two adjacent bins. Include zero delay, an input family restricted to one frequency, extra phase averaging and common stored amplitude as controls. Absolute tolerance $10^{-9}$ on normalized effects. Use calibrated weak coherent probes, dark probability 0.0001 and conventional binary detection for a possible counter comparison. Retain any hard distinction which survives a finite phase check.

## Search log

~~~text
shift invariant finite dimensional subspace right unilateral shift L2(R+) linear independence finite translates theorem Edgar Rosenblatt translation operators
Douglas lemma range inclusion rank one positive operator ordering contraction factorization positive bounded operators Loewner order shift
time resolved photo detection POVM modes rank retrodictive time mode quantum detector finite resolution detector coherence temporal rank van Enk Propp response function click probability
positive operator observability Gramian shift inequality discrete Lyapunov equation state space semi infinite shift bounded contraction Gramian positive trace class deficiency
coherent temporal mode sensitive photon detector response incoherent absorption kernel relative phase filter optical frequency selection time jitter 2025 2026
temporal response memory filtering power versus amplitude quantum optics detector time resolved coherence timing no enhancement optical Bell inequalities mode selective
site:arxiv.org Van Enk photodetector figures of merit POVMs temporal mixed modes rank purity filter response functions quantum measurement detection timing
site:arxiv.org time dependent POVM temporal tomography avalanche diode coherence detection jitter time response projections absorption fourier
site:arxiv.org unilateral right shift isometry invariant finite dimensional subspace cannot nonzero shifts Beurling theorem finite translates
site:arxiv.org photodetection "purity" jitter temporal modes detector projects pure states time resolving van Enk Propp bandwidth minimum duration quantum
Douglas theorem 1966 factorization range inclusion majorization pdf Proc AMS 1966 doi operators subsequent proof range inclusion 2026
~~~
