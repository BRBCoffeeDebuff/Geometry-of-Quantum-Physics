# 81I · How much can an arrival-time clue change the prediction test?

1 January 2027 UTC · [Source d595d0ba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d595d0bac6c497e64898057a2be7001f9704df40) · [Plan](../RESEARCH_PLAN.md)

## Claim before computing

For [the private-input test](oneblind.md) let all four calibration qubits share an extra mode in state $\omega$. The target qubit carries a possibly different state $\tau$ of that mode. Everything accessible to the receiver beyond the qubit must be included in this mode. No other leakage or advance setting information. Can a small timing shift erase the discrepancy? Seek the sharp minimum prediction error at zero calibration error, first for pure flags and then for mixed ones. Seek a conservative bound for imperfect measurements using only mode overlap and the two errors. Test continuity as a small eigenvalue of the calibration mode tends to zero. Compare detecting arrival time with matching whole waveforms.

## Closest work

* [Schlösser et al., Observation 1](https://arxiv.org/pdf/2607.08697#page=3) and the [81H search](oneblind-protocol.md) give the earlier recording framework. [Heinosaari and Tukiainen, Proposition 4](https://arxiv.org/pdf/1412.0419#page=8), [DOI](https://doi.org/10.1007/s11128-015-1025-x) require orthogonal programs to implement different sharp measurements. The response on the target here is constrained only on one state. Sharpness on the probes is exact only in the limiting calculation.
* [Untrusted measurements with few probes, Eqs. 3–5](https://arxiv.org/pdf/2210.13608#page=2), [DOI listed on the record](https://doi.org/10.1103/d7pg-hjgs), and [December 2026 preprint on leakage, model on pp. 1–3](https://arxiv.org/pdf/2612.03494) address trusted preparations and leakage under different source assumptions. We seek only a relation on five physical input records with a late choice. No randomness extraction or security claim.
* [Legero et al., Eq. 24](https://arxiv.org/pdf/quant-ph/0308024#page=4), [DOI](https://doi.org/10.1007/s00340-003-1337-x), use Gaussian single-photon delays and relative frequency shifts. [Phys. Rev. A 102, 033714, Appendix on coincidence probability](https://arxiv.org/pdf/2005.14696#page=14), [2026 trace estimation preprint, introduction](https://arxiv.org/pdf/2601.14204) discuss two-photon overlap measurements. Keep the standard optics separate from the new question about predicting a late sign.
* Searches of titles, references and subsequent work cover indexed sources only. No priority inference.

## Checks and possible failure

Use five private inputs, the same late coin and matched calibration rule. Require recovery of the no-tag endpoint and an explicit perfectly distinguishable control. Use a shifted Gaussian at fixed carrier and also a carrier offset at identical arrival density. Compare waveform integration, a two-photon exchange calculation and conditional sampling, seed 81009. Test random finite measurements in dimension four and mixed flags. Use .004 frequency and $10^{-9}$ matrix tolerances. A direct comparison of small positive calibration eigenvalues versus a missing component should challenge any assumption of continuity. For imperfect tests choose one prospective design with independent overlap calibration, retain all missing data and bound one-sided error at .01. No inference about photon energy from the mode shape.

## Search log

~~~text
site:arxiv.org quantum randomness certification trusted source distinguishable generation test state side channel leakage distinguishability imperfect source measurements qubit 2025 2026
site:arxiv.org "measurement-device-independent" quantum random number generation imperfect source "side channel" trace distance state leakage distinguishability states
site:arxiv.org "side channel" "prepare-and-measure" quantum randomness certification states assumptions bounded overlaps input calibration untrusted measurements 2026
site:arxiv.org fidelity bound tag system side-channel attacks BB84 state preparation imperfections overlap reference technique loss tolerant state distinguishability mismatch source tags
site:arxiv.org state dependent basis preparation quantum coin fidelity quantum cryptography Lo Preskill imperfect source basis dependent states quantum side information
site:arxiv.org nonorthogonal program states projective measurement no programming compatibility eigenstates measurement leakage side channel tags
site:arxiv.org "Quantifying randomness with measurement incompatibility" imperfections trusted input deviation test state leakage robustness
site:arxiv.org trusted inputs pure generation target untrusted measuring apparatus calibrated states additional quantum states reference technique randomness generation overlap source leakage qubit
site:arxiv.org optical pulses based quantum random number generator measurement input test general state Gram matrix side modes timing jitter 2025 2026
site:arxiv.org time shift path distinguishability Gaussian pulses Hong Ou Mandel delay single photon count overlap measurement timing control side channel
site:arxiv.org measurement "no-programming" observables distinct sharp measurements orthogonal program states Heinosaari deterministic
site:arxiv.org sharp measurements "extremal" POVM "joint" rank-one isometry sharp observable compatible compression invariant subspace Arveson theorem multiplicative domain
site:arxiv.org quantum measurement device independent randomness "overlap" "probe states" states measurement probabilities imperfect source intrinsic randomness 2026
site:arxiv.org Hong Ou Mandel pure photon "overlap" coincidence probability single photon trace purity Tr mixed states formula gaussian delay
site:arxiv.org random measurement certified source near ideal error one-sided fidelity side information early measurement photon calibration distinguishability
site:arxiv.org calibration "generating" nonorthogonal signal states trusted inputs classical side information randomness tag guessing probability pure qubit 2026
site:arxiv.org "Programming" "sharp observables" "orthogonal" Heinosaari Tukiainen normal multimeters
site:arxiv.org "Quantum state overlap" Hong Ou Mandel Tr photon density matrices fidelity coincidence mixed states visibility beam splitter Hendrych Ekert
site:arxiv.org generalized HOM visibility overlap purity mixed photons density matrices "Tr" coincidence probability single photon Gaussian
site:arxiv.org "Gram" quantum prepare and measure source overlap guessing probabilities random experiment imperfection state discrimination trusted source 2025 2026
site:arxiv.org uncertainty guessing sharp calibration "side channel" classical early guess one target prepare measure qubit generation distinct timing states
site:arxiv.org quantitative gentle measurement lemma sharp effects eigenstate calibration projection approximate compatible state discrimination no disturbance measurement perturbation two projective measurements
site:arxiv.org "Hong-Ou-Mandel" "Tr" density matrices visibility interference distinguishability purity single photons overlap "mixed" state two photons distinguishable
site:arxiv.org "overlap" "swap test" Hong-Ou-Mandel effect overlap single photons Ekert Tr product Hong Ou Mandel interferometer equation density matrices
site:arxiv.org "Gaussian" Hong Ou Mandel photon delay overlap single photon wave packets time difference Gaussian coincidence visibility formula delay
site:arxiv.org quantum optical intensity overlap temporal wavepackets gaussian single photons delay distinguishability swap test time frequency interference chirp
~~~
