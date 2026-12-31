# 30I · What does near-cancellation cost in clock levels?

28 December 2026 UTC · [Source 9b320dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b320dc222484be8600594ca36d0423653ced80e) · [Exact unknown-phase problem](chirp-proof.md)

## Smallest question and screen

Let the known interval of unknown quadratic phase coefficients grow. The receiver must keep an advantage in correct minus wrong per launch. Can a finite comb of clock energies approximate the mirrored construction uniformly on that interval? Seek both an explicit upper cost and a necessary lower cost in number of initially occupied energies. Keep exact total conservation. Distinguish rounding in the choice of which two paths to combine from rounding a meter reading. Remember that the previous impossibility was for **zero** wrong reports.

* [Resch et al., Proc. SPIE 7465, 2009](https://doi.org/10.1117/12.825089), [Eqs. (7)–(8)](https://arxiv.org/abs/0909.0796), derive the dependence of interference width on dispersion and finite anticorrelation. [Okano et al., PRA 2013](https://doi.org/10.1103/PhysRevA.88.043845), [p. 3, pump linewidth following Eq. (4)](https://arxiv.org/abs/1310.5807), identify a residual broadening with finite pump bandwidth. Treat sensitivity to mismatch and the quadratic small-error behavior of a fringe as prior work.
* [Im, Kim and Kim, Optics Express](https://doi.org/10.1364/OE.415610), [Figs. 2–3](https://arxiv.org/abs/2008.06611), observe dispersion cancellation for two independent photons undergoing matched broadening. [Zhang et al., frequency comb manuscript](https://arxiv.org/abs/2111.12784) study a distinct multimode photonic resource. Our signal and clock start independently. Only the signal experiences the unknown phase. The observable is a labeled absorbing report carrying a specified receiver gain, not a dip width or a spectral mode count in a source.
* [Earlier dispersion and mixed-state references](chirp-protocol.md), [30H, finite experiment bound](chirp-proof.md), [Hayashi et al. Eq. (16)](https://arxiv.org/abs/0804.4349). In particular the phase-averaged trace-norm argument is already available. Test whether the same calculation gives a useful bound for arbitrary spacings and whether an explicit construction matches the growth order.

Search included frequency-bin matching, photon pairs, arbitrary spacings, residual mismatch, discrimination with an error margin, clocks and dimension witnesses. Later results were available only where indexed, some through abstracts. No claim of priority. Focus on the cost of a sign decision when a phase coefficient is hidden and the clock has only finitely many input energies.

## Before calculation

* Use the 30H pulse, span .75 and stationary absorbing model with the same degenerate memory allowance. No side information or changing the readout once the phase is drawn. Require fixed advantage strictly below the .11025885 mirror design. Test worst-case coefficients and the same triangular distribution from 30H. Compare to a dephased reference and a deliberately mismatched pairing. Conventional quantum prediction is the same. A coherent classical calculation supplies interference but no exclusive counts. An analyzer told the phase has a different resource.
* Try nearest reflected comb sites, with blanks for unavailable partners. Include all incomplete and mistaken reports. Test level counts 2, 8, 32, 128, 512, 1024 with 5, 37, 4096 held out. Coefficients 0, 16, 128, 256, with −37 and 249 held out. Check a closed formula against direct energy-block rotations, convergence to the continuum, energy closure, swapped labels, dephasing and changing the order of the large-dispersion and dense-clock limits. Separate quadrature and site refinements. Target $10^{-9}$ for matrix and probability checks and $10^{-6}$ for resolved integrals.
* One prospective test. Use independent triangular dispersion as in 30H with support from −256 to 256. Null is **at most three initially occupied energies at arbitrary positions**, with no other clock. Compare the proposed 1,024-level device. Score +1 correct, −1 wrong, zero otherwise with the same joint energy and vacuum checks. Reject at a signed sum of at least 6,200 in 65,536 launches. Require worst-case size .01 and power .95 with adverse mean bias .003 on each side. Withdraw the design if it misses. No grid setting is a separate confirmatory comparison.

## Search ledger

~~~text
m5400  finite frequency comb dispersion cancellation frequency pairs Hong Ou Mandel linewidth resolution residual group velocity dispersion quadratic phase cancellation visibility approximation scaling mode number
m5401  frequency bin entangled comb dispersion cancellation discrete samples timing resolution finite number modes unknown quadratic chirp matched symmetric frequencies errors visibility anticorrelated bandwidth
m5402  approximate unambiguous time discrimination phase noise unknown dispersion clock resource scaling finite quantum reference dimension error versus decoherence generator Fock energy modes
m5403  frequency anticorrelated photon dispersion canceled resolution finite pump linewidth residual dispersion classical interference energy conservation discrete bins quantum optical coherence tomography residual broadening finite bandwidth HOM
m5404  quantum reference clock dimension lower bound time estimation fidelity task unknown phase noise finite quantum reference frame degradation distinguishability dimension number levels coherence width uncertainty
m5405  continuous frequencies paired reflection rounding lattice finite resolution matched pairs coherent dispersion cancellation joint spectrogram frequency modes Hong Ou Mandel discrete resolution residual time comparison clocks
m5406  unambiguous discrimination with error margin two states phase uncertainty estimates weak error outcome tradeoff spectral phase averaging battery approximation measurement dimension lower bounds bounded uncertainty
m5407  approximate discrimination reference frames bounded quantum clocks energy conserving readout width optimum multiple levels precision finite resources clock Wigner Araki Yanase 2026 frequency reference battery accuracy
m5408  infinite dimensional resource energy conserving quantum discrimination robustness finite dimensional approximation covariant energy measurement uniform error continuous spectrum probability measures conditional fidelity
m5409  noiseless subsystems unknown Hamiltonian nuisance parameter phase insensitive quantum measurements matched frequency bins diagonal symmetry approximate quantum metrology finite spectral mode count distinguishability
m5410  quantum optics dispersion robust finite reference shaped wave signal phase density matrices spectral mode dimension witness rank coherence clock controlled chirp measurements amplitude phase grating
m5411  dispersion cancellation frequency discretization paired offsets quadratic phase arithmetic lattice frequency bins sinc squared residual mismatch energy conservation Helstrom clock finite states antidiagonals
m5412  quantum phase discrimination averaging quadratic phase pair levels energy gap stationary noise minimax number of frequencies bandwidth clock alignment dimension discrimination constraints time reference
m5413  broadening dispersion cancellation finite energy covariance upper bound number levels quantum clock L1 norm decoherence relative phase discriminability sinc bound phase randomization triangular distribution
m5414  phase discrimination time orthogonal chirped pulse few quantum clock energy levels phasor approximations finite reference dimension unknown phase unambiguous Wigner time accuracy number of modes
m5415  quantum metrology nuisance parameter finite clock energy dimension phase diffusion discrimination coherence bound width phase orbit dephasing sine kernel L1 robustness
m5416  dispersion cancellation residual odd quadratic frequency detuning Fourier conjugate symmetric bins bandwidth coincidence ripples matching condition chromatic dispersion frequency correlation heralded photons temporal Hong Ou Mandel energy conserving comb 2026
~~~
