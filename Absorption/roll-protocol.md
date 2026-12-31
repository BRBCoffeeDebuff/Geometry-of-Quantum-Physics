# 30G · Changing the spectral edge without changing the arrival times

28 December 2026 UTC · [Source 1d88539](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1d88539b70db6bb58c4bff21f8fb0facfda09ec5) · [Flat-band theorem](split-proof.md)

## Claim to try to break

Does a clock spanning three quarters of the energy scale set by the first orthogonal delay still need a non-atomic component to be exactly optimal when the incident spectral density rolls off continuously? Keep the two times, mean signal energy, sharp meter, all inactive outcomes and energy accounting fixed. Vary the spectral **density**, preparing a coherent wave with its square root. Treat phase randomization as a control. Distinguish a change of the optimized score from the support of an optimizing law.

## Prior work

* [Cioffi, textbook chapter 3, §3.3, Eq. (3.71)](https://cioffi-group.stanford.edu/doc/book/chap3.pdf#page=24) gives the folded-spectrum Nyquist condition. [Pulse shaping for delay-Doppler signals, 2023 manuscript, §IV](https://arxiv.org/abs/2306.08704) discusses root raised cosine windows. The use of overlapping spectral edges to preserve orthogonal time slots is established communications theory.
* [Marvian and Spekkens, PRA 2014, characteristic functions on p. 3](https://doi.org/10.1103/PhysRevA.90.014102), [manuscript](https://arxiv.org/abs/1105.1816), note multiplication under tensor products. [Yamaguchi and Tajima, PRL 2023](https://doi.org/10.1103/PhysRevLett.131.200203), [Theorem 4](https://arxiv.org/abs/2204.08439), give a convertibility criterion under covariant operations for their ladder setting. Convolution, contraction of the integral norm and pure-state comparison are prior techniques. Here the charge is continuous, the same two actual delays must be read and accepted pulses must leave a specified deposit.
* [Hayashi, Hashimoto and Horibe, PRA 2008](https://doi.org/10.1103/PhysRevA.78.012333), [Eq. (16)](https://arxiv.org/abs/0804.4349) gives the optimal binary pure-state success at a weak error margin. Compare [30D's matched energy sectors](bands-proof.md) and the [error-penalized score of 30E](span-proof.md). A common delay is relative to one independently prepared clock. An external coherent analyzer can distinguish the orthogonal states perfectly. A linear classical network can compute the same amplitudes but needs separate physics for individual conclusive events.
* [Denoyelle, Duval and Peyré, manuscript, Theorem 2](https://arxiv.org/abs/1506.08264), uses nondegenerate certificates to control support recovery in deconvolution. [Fahs and Abou-Faycal, IEEE TIT, support theorem discussion](https://scholarworks.aub.edu.lb/server/api/core/bitstreams/6e8d1eae-fa8e-4249-8c53-7207808c5c8f/content#page=6), treats capacity under input cost constraints. Neither criterion is the integral of the modulus of the sliding phasor sum. Compact spectral roll-off need not be analytic across its boundaries.

Search included later pulse and single-photon papers, asymmetry, arrival observables, continuity, analytic optimal measures and sparse positive deconvolution. Checked the cited manuscripts and relevant excerpts where available. Search indices returned abstracts or snippets for some works. No priority inference. The test left is how much the flat-edge assumption contributes to exact reference optimality.

## Before computation

1. Use density centered at 6 in energy units B, index the two delays by 0 and $2\pi\hbar/B$, and set the exclusive gain to $5B$. Provide residual energies throughout the required range with any nonnegative offset if needed. Clock span W is measured in B. Use standard raised cosine density, roll-off r from 0 to 1, with occupied width $(1+r)B$. Also test a convolution with a uniform narrow band. Keep the clock independent of the label. Compare pure and dephased references, incoherent frequency inputs and a case where orthogonality is broken. Do not count an expanded band as free.
2. Derive continuity and any ordering in optimal unambiguous success first. Test the old atom-splitting argument and look for a certificate of optimality of a finite design at W = .75 for r = 1. A grid alone is insufficient. Compare W = .25, .50, .75 and r = 0, .25, .50, 1. Hold out W = .57, .90 and r = .12, .80. Compare direct reciprocal rotations and an independent integral. Refine quadrature and energy support separately. Target $10^{-9}$ for matrix identities, $10^{-6}$ for resolved integrals or conic comparisons where performed. Retain any inconclusive support case. No parameters fitted to observations.
3. One prospective score unaffected by a small number of wrong answers. At r = 1 compare a clock confined initially to W at most .25 against a coherent equal pair .50 apart. Score a correct exclusive deposit with outgoing vacuum +1, a wrong valid report −4 and everything else zero. Require a sum of at least 7,360 over 16,000 independently prepared trials. Check a one-sided size bound .01 and design power .95 with adverse bias .005 in the mean score. If these fail, withdraw the comparison. This is a proposed calibration of the reference, not a direct test of whether a measure is atomic. No other settings are confirmatory.

## Search ledger

~~~text
m5351  optimal clock reference bounded bandwidth error-free discrimination two orthogonal Nyquist pulses time delay energy conserving unitary unambiguous distribution reference clock continuous spectrum
m5352  raised cosine Nyquist pulse shaping orthogonal translates root raised cosine photon time-bin pulse quantum measurement energy modes finite bandwidth smooth spectrum orthogonality quantum communication
m5353  unambiguous discrimination time shift orthogonal photon states with finite quantum reference continuous bounded energy spectrum pulse shaping covariant measurement relative time quantum clock
m5354  analytic kernel optimal distributions compact support discrete optimization Smith amplitude constrained Gaussian smoothing kernel variational measure minimizing L1 convolution support theorem analytic
m5355  optimal measures finite support bounded amplitude Gaussian channel nonsymmetric real analytic convolution analytic continuation optimality condition symmetry breaking Fourier constraints finite support
m5356  pulse shaping preserving orthogonality under translation Nyquist criterion partition unity compact support smooth spectra square root cosine filter Fourier transforms orthogonal pulses
m5357  smoothing small bandwidth approximate identity stability norm total variation probability measure convolution minimizers sparse superresolution Gamma convergence BV mollifier kernel functional complex modulation
m5358  discrete optimum reference measure analytic nonvanishing kernels unambiguous discrimination state stability trace distance approximate discrimination with error margin covariant measurements
m5359  theoretic limits finite clock initial spectrum quantum reference frame wave packet relative time spectral density shaped input phase averaging optimal error free quantum timing measurements
m5360  'unambiguous' discrimination finite phase reference minimum-error phase averaged spectral modes 'coherent' Wigner Araki Yanase optimum superselection arrival delay 2026
m5361  gaussian photon energy spectrum Lorentzian one sided positive energy time modes orthogonal temporal shifts wave packets arrival times quantum optics time multiplex delay reference frequency bins
m5362  continuous analog optimal design sparse measure analyticity convolution kernel compact interval sign dual certificates L1 finite support prior
m5363  'error margin' quantum state discrimination two pure states success with inconclusive outcomes Helstrom incorrect score measurement robustness small error bounds optimal weak
m5364  spectral gaps shifts integral of absolute value of Fourier modulated convolution optimal probability distribution pulse continuous reference frame L1 partial shift optimal support
m5365  time of arrival quantum information absorption clocks distinguish two time-translations finite clock photon wavepackets fully coherent energy-conserving spectrum with rolloff Nyquist pulses dual optimization threshold superselection
m5366  'raised cosine' Nyquist 'pulse' spectrum quantum time-bin encoding temporal orthogonal single photon orthogonal time shifts root raised cosine field single photons ultrafast
m5367  'raised cosine' quantum discrimination 'Nyquist' covariant clock optimal energy bandwidth problem orthogonal waveform measurement finite energy phase reference detectors photon temporal shift
m5368  generally convex design Kiefer equivalence theorem minimum over probability measures dual sensitivity lower bound convolution spectra certificate optimal support continuous design points gradient theorem sparse conditional gradient
m5369  optimal discrete probability distributions convolution objective dual certification positivity interval branch rigorous proof finite support Smith theorem Gaussian channel analytic kernel support Fourier KKT Smith 1971 additive noise
m5370  clock preparation optimal distribution problem relative timing unambiguous discrimination time translation Nyquist signal shape finite dimensional reference phase discrimination power width quantum conservation 2026
m5371  'Quantitative' 'Nyquist' orthogonal pulse shaping ISI root raised cosine probability distribution convolution rectangle Fourier energy Nyquist sampling orthogonal pulses Gaussian
m5372  smooth stability finite support nondifferentiable kernel deconvolution measures variation norm duality uniqueness certificate nondegenerate source condition support stability spikes Duval peyre
m5373  'error margin' minimum error state discrimination error-free weak unambiguous pure two states review Hayashi Hashimoto Horibe 2009 correct probability optimal tradeoff
m5374  convolution modes of asymmetry time covariance operations spectral distributions pure state transformations U1 fidelity Marvian Spekkens Gour convolution energy support
m5375  wavepacket resource theory time translations order probability convolution clock time evolution pure state channels distinguishability quantum reference frames coherence ordering convolution partially ordered
~~~
