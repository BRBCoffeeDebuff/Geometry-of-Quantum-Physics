# 63L · Can two averages per phase and delay reconstruct a pure pulse with no launch clock?

31 December 2026 UTC · [Source 274d7caf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/274d7caf2b8f371b8c91b140043c33a78fc59ac3) · [Plan](../RESEARCH_PLAN.md)

## Prior and proposed difference

Assume a compactly supported complex envelope, repeated independently in matched pairs. Scan one passive delay and two static phases as in [63K](origin.md). Ask whether the port sign and that sign times the arrival **difference**, each averaged over every pair, identify the single pure pulse up to translation and overall phase. Test failure on mixtures. This asks about complete distributions across repeated preparations, quite distinct from a perfect one-shot decision.

* [Electro-optic shearing interferometry, Eq. 3 and Fig. 1](https://arxiv.org/pdf/1802.07208#page=2), [PRA](https://doi.org/10.1103/PhysRevA.98.023840), interferes a frequency-shifted field with a delayed one in the spectral domain. [Two-photon spectral interferometry, Eqs. 2–5](https://arxiv.org/pdf/1909.04294#page=2), [Optics Express](https://doi.org/10.1364/OE.396960), uses a known independent reference. Here avoid both spectral shear and a known reference. [Group delay, §II F, Eq. 12 and following definition](https://arxiv.org/pdf/1802.05615#page=4), [JLT](https://doi.org/10.1109/JLT.2018.2860974), uses first temporal moments in a multimode fiber setting. First moments, derivatives of spectral phase, ordinary Fourier-transform spectroscopy and the ambiguity function are established methods.
* [Jaming and Kolountzakis, Theorem 2.2(1)](https://nyjm.albany.edu/j/2003/9-12.pdf#page=5), NYJM 9, show a compact real function is identified by its triple correlation up to translation. This is directly relevant to arrivals on **three** copies. A pair measures a second correlation of two different responses of a complex wave. [63K](origin-protocol.md) covers the group restriction and the two-return apparatus. [41V](../OpticalStates/blind-protocol.md) covers time and frequency intensity ambiguities.
* Searches include phase retrieval, temporal state measurements and earlier and later references. Selective public access, no priority claim for the combination. The specific comparison is between these two averaged records, loss of one record, a common shift and mixing the preparations.

## Prospective tests

First derive uniqueness or ambiguity for continuous compact support, explicitly addressing spectral zeros. Compare compact time slots of one normalized shape with strengths $(1,\pm i,1)$, their translated versions and a real-polarity control. Hold out a four-slot profile proportional to $(1,2i,-1,1-i)$ and a double spectral zero $(1,-2,1)$. Compare the pure amplitude formulas with direct two-return counts. Reconstruct slot amplitudes from these measured summaries alone and require phase-aligned error below $10^{-8}$ at zero noise. Vary discretization of the within-slot shape. Try near-empty edges, a small deterministic bias and reversed unequal incoherent mixtures. Preserve any failed inversions. All signed counts are per prepared pair.

For slots of width less than 0.25 of the spacing, the primary test uses one slot delay at phase $\pi/2$ on both three-slot states. Compare both signed averages in spacing units. Keep the denominator fixed on failed pairs, scoring zero. Bound the time-difference weight by 4, include clipping bias, take 50,000 independent pairs per state and a calibrated bias budget of 0.01 per average. Reject a discrepancy above 0.10 in any of four tests. No simultaneous precision guarantee for the exploratory inversions.

## Search log

~~~text
"two copies" tomography single photons time-frequency density matrix without reference self referenced joint intensity correlations spectral phase tomography
site:arxiv.org compact support signal fourth order ambiguity autocorrelation complex phases time frequency entire higher order spectra Yellott Iverson bispectrum unique signals
site:arxiv.org ambiguity function time delay intensity autocorrelation phase retrieval interferometry self-referenced pulse characterization linear shearing direct temporal photocurrent intensity time resolved
site:arxiv.org self-referenced measurement pure state spectral density matrix of single photons no reference phase reconstruction two copies Hong Ou Mandel arbitrary mixed state
site:arxiv.org quantum state tomography superselection collective copies invariants orbit reconstruction abelian group U(1) invariant measurements moments phase
site:arxiv.org bispectrum unique signal compact support on real line three-point correlation Yellott triple correlation Fourier phases
site:arxiv.org interspectral phase ultrashort pulses interferometric cross correlation intensity autocorrelation electric field retrieval waveform reconstruction time difference two channels
site:arxiv.org reconstruction single photon phase density matrix phase space Wigner time delay spectral shearing interferometry no reference interferometer
site:arxiv.org orbit recovery abelian compact group acting tensor powers rank one Hermitian matrix phase reconstruction Fourier bispectrum cryo-EM
Jaming Kolountzakis reconstruction measures from their triple correlations compact support real line k-deck theorem Fourier compact
self referenced complex field cross correlation pulse reconstruction interferometers delayed copy intensity correlation linear optics temporal phase measurement "self" waveform time
"single-photon" time density matrix interferometer delay electro-optic shearing ultrafast temporal tomography spectral density time-resolved delayed copy photon simultaneous reference
"Tomography" time domain density matrix photon unbalanced interferometer direct interfering two times scan delay single photon measurement
site:arxiv.org photons time frequency "shearing" self referenced pure mixed state ultrafast tomography temporal wavefunction single photon electro optic Walmsley 2026
site:arxiv.org nonlinear optics pulses "triple correlation" interferometric pulse measurement phase time retrieval
site:arxiv.org reconstruction functions triple correlation real line Jaming compact Fourier zeros 2026 triple deck continuous bispectrum
site:arxiv.org "single photon" HOM tomography temporal density matrix measurement delayed pulse phase unknown reference interferogram Bell 2026
pulse retrieval measuring mean arrival time as function of frequency linear spectral phase group delay optical pulses first moment Wigner chronocyclic group delay Fourier transform interferometry
"pulse characterization" "time" "first moment" spectral phase scan delay interferometric temporal centroid self referenced time resolved interferogram spectral group delay
site:arxiv.org "group delay" "first moment" Wigner function delay spectral intensity time frequency reconstruction phase centroid wave packet
site:arxiv.org measurement spectral phase temporal centroid delay optical pulses single photon time of arrival group delay strong reference linear phase reconstruction spectroscopy
"temporal centroid" "pulse" group delay phase reconstruction femtosecond pulse autocorrelation spectral phase optical electric field average arrival time
~~~
