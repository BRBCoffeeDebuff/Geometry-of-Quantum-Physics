# 27K · Can repeated readings expose an arbitrary meter?

28 December 2026 UTC · [Source dbd143f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dbd143fc9693116f771b2ae68752ba50234a39a9) · [Why an analog reading was a concern](resonance.md)

## Screen and smallest claim

Remove the calibrated continuous-energy readout of Note 27J. Suppose the entire state reaching a fresh meter is one complex oscillator coordinate, known pushes translate it, and this meter uses a fixed arbitrary probability rule. The first meter may disturb the oscillator arbitrarily. Can a calibration with translated reference preparations limit the joint frequency of two reports of one after an independent rotation and noisy push? Separate the continuum idealization from a finite calibration with unknown Gaussian reference width. Count every trial.

* [Rivas and Luis, PRA 79, 042105 (2009)](https://doi.org/10.1103/PhysRevA.79.042105), [Eq. 3.5 and following example](https://arxiv.org/pdf/0809.3034#page=4), give the classical one-count ceiling $1/e$ for coherent mixtures, tracing the bound to [Hillery, PRA 35, 725](https://doi.org/10.1103/PhysRevA.35.725). [Kiesel and Vogel](https://doi.org/10.1103/PhysRevA.86.032119), [Eqs. 2–4](https://arxiv.org/pdf/1207.6097), use displaced witnesses. The point preparation and known Poisson response limit is prior work.
* [Sperling et al., PRL 118](https://doi.org/10.1103/PhysRevLett.118.163602), [Eq. 2](https://arxiv.org/pdf/1701.07640#page=2), and [PRL 124](https://doi.org/10.1103/PhysRevLett.124.013605), [Eqs. 1–2](https://arxiv.org/pdf/1904.10893#page=2), use multiplexing with unknown detectors. [Krishnaswamy et al., 2026 preprint Eq. 5](https://arxiv.org/pdf/2603.06237#page=2) develops related inequalities. [Kovtoniuk et al., PRA 111](https://doi.org/10.1103/PhysRevA.111.053701), [Eqs. 2–3](https://arxiv.org/pdf/2408.04740#page=2), study coherent explanations of conditional measurements on a second system. Our sequence uses no matched detector array and no entangled pair. [Gleyzes et al., Nature 446 (2007)](https://doi.org/10.1038/nature05589), [Fig. 2](https://arxiv.org/pdf/quant-ph/0612031#page=2), establish repeated cavity probing as experimental context. Those data are not the proposed calibration.
* Cramér's Gaussian decomposition theorem is classical. See [Bobkov, Chistyakov and Götze, Chapter 15, opening and instability result](https://www-users.cse.umn.edu/~bobko001/papers/2012_Springer_BCG_Instability.pdf#page=1). Do not assume that a few near-Gaussian readings imply an exactly Gaussian hidden preparation. [Cuesta, JMP](https://doi.org/10.1063/1.5122955), [Theorems 4 and 7](https://arxiv.org/pdf/1902.05298), discusses independent sums and differences and the quantum beam splitter analogue. [Dong, Roth and Su, Eq. 6](https://arxiv.org/pdf/1905.02383#page=10), give the Gaussian likelihood comparison used below. These are inputs to the analysis.
* Searched work on tomography with unknown devices, conditional nonclassicality, Gaussian convolutions, photon-number repeatability, tests of shifted distributions, and recent references to the older bounds. No identical finite calibration protocol located with the unknown reference width and unrestricted reset below. Access to some articles was limited to manuscripts or indexing records. No precedence established.

## Fixed comparison and controls

1. Use units where $|z|^2$ is displacement energy divided by the proposed step. First test the continuum limit with exact zero and one responses at every displacement and an arbitrary unknown additive reference preparation. Try pathological point sets. Does an arbitrarily small independent continuous displacement change what the proof establishes? Compare to the known coherent-mixture ceiling and try to break every hidden-state restriction.
2. Finite test assume a centered circular Gaussian reference of unknown mean square $v\ge0$ (zero width allowed), independent fresh instruments, calibrated translations and free phase rotations. Use probability of a zero label at reference shifts 0 and 0.30 to bound $v$. Require lower and upper confidence bounds of at least 0.9996 and at most 0.925 respectively. Test $v\le0.06$. Do not fit the meter to a Poisson function.
3. Calibrate the probability of a one label at radii 0 to 3 in 0.1 steps, uniform angle plus circular Gaussian translation of mean square 0.09. Compare the largest rate, including confidence limits and interpolation error, to a second reading after a fresh uniform rotation and circular Gaussian shift of mean square 0.16. Try to bound the repeat probability by 0.45 for any state with radius at most 2, without smoothness of the meter. Outside this disk first report the minimum hidden tail needed. Only reject the bounded-reset model given an independent bound of 0.01 on the joint probability of the first one and such an excursion.
4. Quantum comparator uses a coherent state of amplitude one, a first ideal nondestructive number measurement, 95% transmission before the random challenge, then the same second number counter at 98% efficiency as for calibration. Include no illumination and arbitrary first outcomes. Indicator $A$ of first one, $B$ of second one. Use mean $A(B-0.45)$ over all launches. Simulate joint counts as indicators with full probability accounting of other labels. Prove limits using ordinary displaced Fock probabilities. Test an adversarial reset near the maximum of the classical response, a memory channel and a classical state kicked far outside the calibrated domain. Include a deliberately irregular response curve. State the operational meaning of every added assumption.
5. Seed 271100. Two calibration samples of 100,000 for zero, 20,000 per radius for one and 20,000 joint trials per alternative. Simultaneous one-sided 99% family across the two zero limits, 31 one limits and one joint lower limit. Use exact binomial tails for the zero checks and Hoeffding for the others. Allow adversarial probability errors of 0.0002 on each zero calibration, 0.002 on other calibration and joint readings. Require explicit calibration and retest conditions together. Estimate sufficient samples for 95% power under nominal effects or retain a failure. Compare independent random events with analytic integrals, deterministic tolerance $10^{-8}$ where applicable. No tuning on simulation outputs. A positive result would test a restricted model for the information reaching the second device, with no inference of a universal action scale.

## Queries

~~~text
m2798  vacuum coherent state response Poisson classical oscillator hidden state phase space translation covariant detector positive kernel repeatable energy measurement contextuality
m2799  coherent pulse detector calibration phase space response unknown background zero point noise Cramer theorem nonnegative convolution Husimi Q Gaussian detector quantum no-go
m2800  hidden variable models harmonic oscillator vacuum distribution phase space displacement action on ontic state number measurement response nonnegative convolution Cramer theorem
m2801  positive phase space representation measurement noncontextual coherent states displacements photon counting repeatability exact Poisson probabilities classical hidden disturbance
m2802  classical phase space model coherent state ontological model displacement covariance bosons instrument repeatable Fock number measurement vacuum positive phase space
m2803  "coherent states" "repeatability" detection noncontextuality positive phase space Cramér harmonic oscillator vacuum kernel calibration classicality
m2804  coherent state classical measurement repeatability held out displaced number states phase space measurement Wigner negativity positive P Cramer theorem
m2805  classical detector tomography unknown state and measurement blind convolution displacement Gaussian coherent overlap calibration positive P representation quantum classical witness
m2806  "vacuum" "Cramér" convolution coherent state Gaussian Wigner positive distributions quantum measurement no-go maximum classical overlap
m2807  "energy measurement" classical coherent states displacement repeatability harmonic oscillator "nonclassicality" phase space probability signature phonon
m2808  "nonclassicality" maximum probability single photon 1/e coherent states detector response benchmark homodyne single-photon witness negative P state preparation
m2809  "repeatable" "Poisson" measurement photon number nonclassicality classical source follow-up outcome probability hidden coherent states heralded Fock measurement
m2810  quantum non demolition photon number repeated measurement probability limit classical mixture coherent states 1/e state detector tomography bound heralded generation
m2811  state and detector nonclassicality witnesses coherent states probabilities 1/e Rivas Luis Husimi Q maximum trace
m2812  classicality of prepared state and measurement ambiguity detector tomography with displacements translation covariant no vacuum state measure and prepare nonclassicality 2026
m2813  "coherent state" "vacuum" "classical model" hidden variable harmonic oscillator energy measurements repeatability quantum detection phase space ontology
m2814  Cramer theorem Gaussian independent summands bounded densities stability multidimensional deconvolution normal quantitative Sapogov Bobkov Gaussian approx convolution positive
m2815  "Cramér's theorem" Gaussian "Husimi" "Wigner" positive convolution quantum states detectors phase space characterization
m2816  Wigner overlap positive distribution classical ontological model gaussian phase space same spectra preparation measurement vacuum Q distribution Cramer uniqueness photon counting
m2817  positive phase-space functions covariant quantum representation phase translations uniqueness gaussians "Cramer" Husimi oscillator Wigner nonnegative classical detector response
m2818  "coherent states" "ontological models" displacements number measurement classical preparation positive model harmonic oscillator contextuality Gaussian pure states translational covariance
m2819  "Q-based interpretation" particle number measurement measurement response probability displacements deconvolution positive phase space oscillator
m2820  Gaussian convolution of nonnegative functions quantum optics pure state Husimi Q functions unique vacuum classical hidden variable model no-go detector state phase space covariance
m2821  "nonclassicality" Rivas Luis upper bounds probabilities single photon detector measuring coherent states criteria 1/e photocounts
m2822  "one photon" "1/e" classical light bound photon counting nonclassicality heralded state squeezed Wigner
m2823  "maximum" probability single photon classical state coherent 1/e nonclassicality spectroscopy emitted light criterion
m2824  QND photons measurement repeatable photon number trapped ion repeated Fock state measurement spectroscopy Haroche quantum nondemolition quantum jump
m2825  "repeatability" quantum nondemolition motional number measurements trapped ion single quantum jumps projection phonon number oscillator high fidelity
m2826  phase space factorization positive functions measurement no-go theorem shift covariance support positive classical detector under displacements finite set measurements
m2827  coherent state detector tomography positive P arbitrary hidden variable detector classical state estimation nonclassical POVM Poisson classical detector threshold randomized displacement
m2828  Wigner bounds normalized overlap probability quantum classical phase space convolution experiment two detector response shifted spectrum data nonclassicality classical phase space hidden states
m2829  "Poisson" "coherent state" "repeatability" quantum nondemolition test displacement randomized vacuum detectability classical phase space
m2830  gaussian convolution domination classical vacuum noise response coherent displacement statistical comparison experiments Blackwell convex combination detector calibration photon number
m2831  gaussian displacement noise quantum nonclassicality witness robustness Fock random displacements nonclassical depth 1 photon overlap repeatability measurement Poisson
m2832  "Gaussian noise" "nonclassicality" displaced Fock states photon number probability introduced jitter classical bound one photon 1/e lower bound
m2833  "quantum non-demolition" "coherent state" classical bound repeat measurement photon number collapse cavity QND fidelity 1/e test classical meter
m2834  optical receiver calibration detector coherent probes arbitrary unknown efficiency classical input bounds displacement classical preparation detector smoothing pivotal photon response kernel
m2835  probability of correct Fock state reconstruction random gaussian displacement channel fidelity photon number p_1 delta coherent state classical detector noise
m2836  "Neyman-Pearson" displacement Gaussian classical hidden variables vacuum probability no-click coherent states photon detection response efficiency unknown noise Gaussian
m2837  "coherent states" ontology harmonic oscillator classical vacuum distribution gaussian hidden variable phase space measurement detector number general response no-go theorem
m2838  "vacuum" random field Gaussian classical detector threshold "coherent" no click probability nonclassical measurement correlations interferometer Marshall Santos
m2839  "Gaussian" additive displacement detector calibration stability positive kernel proof classical coherent response vacuum maximum Poisson probability 1/e
m2840  "1/e" nonclassical states "coherent" photon detector QND fidelity classical single photon preparation criterion witness one photon detection displacement
m2841  "exact" "vacuum" Gaussian response bosonic detection no-go phase-space probability convolution Cramer decomposition Glauber Sudarshan Q representation classical model
m2842  "Gaussian" phase space model noncontextuality quadrature preparation beamsplitter thermal mode characterization Gaussian independence theorem beam splitter Maxwell
m2843  "beam splitter" independent outputs Gaussian non Gaussian Darmois skitovich theorem approximate Gaussian quantum optics 2025
m2844  Cramér 1936 Gaussian sum independent decomposition characterization theorem probability density normal Cramer decomposition theorem Bobkov pdf
m2845  Gaussian detection testing tradeoff hypothesis shift "Gaussian differential privacy" Proposition 2.1 Neyman Pearson Phi inverse exact formula
m2846  "photon" detector calibration coherent samples finite displacement classical upper bound unknown measurement Rivas Luis photon number measurements calibrated error witnesses sharp
m2847  "nonclassicality" detector-independent characterization click detectors coherent benchmark displacement sampling function calibration randomized Gaussian detector response
m2848  "detector-agnostic" tomography "nonclassicality" coherent probes displacement unknown detector response single photon parity witnesses calibration 2024 2026
m2849  "repeatability" QND quantum verification single photon coherent probe conditional photon number Poisson phase space characterization post measurement characterization Gaussian disturbance detector nonclassicality
m2850  Gaussian random displacement channel laguerre single photon fidelity input probability Fock state photon number distribution noisy Gaussian channel output transmission
m2851  "Darmois" "beam splitter" central limit theorem Gaussian stability unknown state fully independent classical outputs vacuum
m2852  "quantum nondemolition" measurement photon number "single-photon" fidelity repeat mock coherent benchmark cavity photon measurement state preparation
m2853  "photon" "nonclassicality" "data pattern" calibration coherent state detector independent positive linear map quantum negative coefficients Fock displacement sample points
~~~
