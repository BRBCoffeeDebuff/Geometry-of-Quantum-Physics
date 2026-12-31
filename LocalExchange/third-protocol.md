# 63M · Do three copies suffice for a mixed boundary pulse without a launch clock?

31 December 2026 UTC · [Source c32698ac](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c32698ac02d1a0127945a6f8ffa6f1fa2c5938de) · [Plan](../RESEARCH_PLAN.md)

## Prior and decision

[63L](centroid.md) gives the sharp obstruction for two independent copies with any common-translation-invariant receiver. Compare the full density operator of a scalar time-limited one-excitation input on repeated independent triples. Keep one passive delay line at two phase settings, two straight counters, and relative arrival times. Determine the least copy count in this class for universal identifiability, separating the number per trial from the number of trials. Try to compress the triple observations to one weighted difference histogram and otherwise use pairs.

* [Jaming and Kolountzakis, Theorem 2.2](https://nyjm.albany.edu/j/2003/9-12.pdf#page=5) already gives compact real intensity recovery from a triple correlation. [Bendory et al., Proposition II.1](https://arxiv.org/pdf/1705.00641#page=4), [IEEE TSP](https://doi.org/10.1109/TSP.2017.2775591), studies the periodic finite problem with spectral support restrictions. Direct detection only reads the intensity.
* More directly, [Evdokimov and White, Lemma 1 and Remark 1, Eq. 3](https://www.kirillevdokimov.com/kotlarski-note-final.pdf#page=6), [Econometric Theory](https://doi.org/10.1017/S0266466611000831), address Kotlarski's repeated measurements identity and zeros. [Gassiat, Le Corff and Lehéricy, Eq. 4 and Corollary 3](https://arxiv.org/pdf/2006.14226#page=6), [Annals of Statistics](https://doi.org/10.1214/21-AOS2106), identify a light-tailed common variable from two noisy copies. Two time differences with one arrival shared are exactly repeated measurements. Take this as prior, including the characteristic function derivative trick.
* [Two-photon interferometry, Eqs. 2–5](https://arxiv.org/pdf/1909.04294#page=2), [published](https://doi.org/10.1364/OE.396960), uses a known spectral reference. [FRINGE, Fig. 2 and Eq. 16](https://arxiv.org/pdf/2512.08127#page=4), preprint, addresses photon-number amplitudes in a slit model. Here couple the recovered unknown intensity to the signed interferometer data for **all off-diagonal** elements using translations only. No priority claim for this combination. The screen covers selected references and later indexed work.

## Predeclared tests

Use the two slots of [63L](centroid-mixed.csv) with early weights 1/4 and 3/4. Score the ordered event that both later detections are one slot after the first labeled detection and compare the pair version using only the first two labels. Slots have width below one quarter spacing, nearest-integer timing. Use 10,000 independent triples per preparation. At most 0.01 systematic bias per rate including invalid trials scored zero. Reject if any of these four rates differs by more than 0.035. Try common versus independent launch jitter.

Test recovery on pure, incoherent, coherent mixed and held-out random five-slot states. Implement arm propagation for both ports and difference histograms from the joint distribution. Independently compare raw operator entries, the reduced correlation formulas and the reconstructed state. Require agreement $10^{-8}$ before adding errors. Refine sample count separately, preserve negative eigenvalues in raw estimates. Control for a shared hidden early or late draw. Treat numerical random matrices as stress tests only.

## Search log

~~~text
site:arxiv.org three copies tomography quantum reference frames orbit reconstruction superselection density matrix coherence time translation no clock relative measurement moment
site:arxiv.org reconstruction of density matrices under superselection rules multiple copies phase synchronization mixed states compact abelian group invariants bispectrum
site:arxiv.org triple correlation unique compact support measures characteristic functions real line Jaming Yellott 2026
site:arxiv.org Kotlarski theorem measurement errors repeated measurements identification unknown shift characteristic function first derivative at zero Fourier repeated observations
Kotlarski lemma zeros characteristic functions compact support Schennach measurement error first moment common signal
site:arxiv.org self-referenced measurement mixed quantum pulse tomography temporal density matrix pulses relative timing resolved interferometer delay phase coincidence
site:arxiv.org quantum tomography photon density matrix interferometry reference free mixed temporal modes time resolved delay self referenced 2026
site:arxiv.org blind deconvolution multireference alignment repeated measurements identification invariants time shifts bispectrum third order correlations characteristic function differentiation
site:arxiv.org "Kotlarski" phase retrieval three repeated measurements characteristic functions nonvanishing zeros bounded support
Kotlarski identity explicit formula "characteristic function" moment repeated measurements Li Vuong theorem pdf Kato Sasaki Ura empirical Bayes
site:arxiv.org "Kotlarski" inference measurement error linear restrictions identity partial derivative characteristic function identification Kato
"Some Extensions of a Lemma of Kotlarski" DOI Evdokimov
Gassiat Le Corff Lehéricy "Deconvolution of multivariate" 2006.14226 DOI
"FRINGE: a protocol" state estimation doi 2512.08127 2026
~~~
