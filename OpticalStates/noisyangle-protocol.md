# 58D · Can a noisy reader enforce darkness yet preserve the six pair rates?

31 December 2026 UTC · [Source bc6f895](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bc6f89553226f1123624af1b1f8b05d14bc00062) · [Plan](../RESEARCH_PLAN.md)

## Target and restriction

The [time surface test](delaycusp-proof.md) required a bound on activation of an initially dark event. Compare readers given only a noisy scalar displacement or a noisy angle. Indexing which pair to rotate is permitted. A side channel giving the true angle is forbidden in this comparison. First classify exact silence, near silence and onset for ordinary noise laws, then test simultaneous reproduction of all six ideal pair rates on the phase-matched single-pair rotation circle of [58B](fouronly-proof.md). The latter is a restricted observable family. It is weaker than a model of all four-mode apparatus settings.

## Closest results and literature

* [Cohen, Rosenfeld and Kolter (ICML 2019), Appendix A, Lemma 3](https://arxiv.org/pdf/1902.02918#page=12) apply the Neyman–Pearson bound to Gaussian smoothing. [Earlier receiver comparison](anchor-protocol.md) includes fixed false-alarm tests. [Pollard's support discussion](fouronly-protocol.md#follow-up-before-testing-a-smoothness-premise) separates singular and dominated changes. Use existing results for the single event. A sufficiently rigid zero-probability statement can rule out desirable responses too.
* [Knysh and Durkin, preprint 1307.0470, Eqs. 1–2](https://arxiv.org/pdf/1307.0470#page=2) give Gaussian damping of phase harmonics. [Mangini, Maccone and Macchiavello, EPJ Quantum Technology 9 (2022), Table I](https://arxiv.org/pdf/2112.03043#page=6) emphasize that the inverse noise maps used for estimating observables need not be physical channels. Here an inverse must sample one legal record each time.
* [Johnstone and Raimondo, Ann. Statist. 32 (2004), Eqs. 3–4](https://arxiv.org/pdf/math/0503663#page=2) give the sinc multipliers and null harmonics of rational boxcar convolution. The device of adding one sixth of a third harmonic to reduce a sine peak is standard in power electronics, for example [Haider et al., author manuscript p. 13, Fig. 11 discussion](https://www.ams-publications.ee.ethz.ch/uploads/tx_ethpublications/user_upload/22_S_TCM_ACCEPTED-VERSION_Haider.pdf#page=13). The specific test is how the invisible harmonics interact with **positive pair probabilities** for this tetrahedral readout, including two noise laws with equal measured fundamental contrast.
* Searched full text and indexed records, prior receiver work, related references and later noise mitigation examples. Access to some publisher articles limited to manuscripts or indexed passages. December 31 UTC. These ingredients are established. No claim to priority.

## Frozen comparisons

Compare exact probability laws with a zero-width response, wrapped Gaussian angular uncertainty, uniform jitter from minus to plus 30 degrees with occasional completely random angle, a Gaussian with matched first attenuation, and a clipped inverse. Include a support-edge control and a family with density vanishing at that edge. Compute the ideal rates independently from two-row determinants. Check the complete six-pattern distribution at unseen angles, with integer outcomes sampled by probability laws only. Compare analytic convolution with independent positive quadrature and grid refinement, seed 55804, tolerance $10^{-8}$ for exact controls. Reject an alleged inverse on a negative probability, failed normalization or a single mismatched setting. Give an unconditional bounded-score test and the ordinary noisy quantum comparator. Do not confuse deliberately decoding a noisy angle with the actual physical angle being random.

## Queries

~~~text
1 site:arxiv.org Hellinger differentiability support shifting density endpoint nonregular statistical model power law boundary n location derivative quadratic mean
2 site:arxiv.org parameter dependent support moving boundary shift density finite Fisher information location family square root absolute continuous Pollard Le Cam threshold dark probability
3 site:arxiv.org photon dark counts false positives Gaussian signal noise full support zero error detection coherent state Kennedy receiver homodyne discrimination
4 site:arxiv.org shift density support estimation nonregular location family power endpoint Smith Ibragimov Hasminskii estimation Poisson singularities cusp
5 site:arxiv.org Gaussian shifting bounded probability Neyman Pearson tight randomized smoothing Cohen Rosenfeld Kolter theorem Gaussian noise robustness Phi inverse translation bound
6 site:arxiv.org Gaussian differential privacy hypothesis testing shifted normal tradeoff function phi inverse Dong Roth Su ROC Gaussian testing
7 site:arxiv.org optical coherent state homodyne no error inconclusive discrimination Gaussian classical quadrature full support discrimination unambiguous
8 site:arxiv.org classical noisy communication exact quantum simulation channel zero error Gaussian noise prepare and measure noncontextual real signal support orthogonality optical
9 site:arxiv.org noisy phase control exact correction sinusoidal probability classical random phase wrapped Gaussian angular noise deconvolution positivity qubit Malus law Fourier visibility
10 site:arxiv.org quantum gate error mitigation dephasing channel inverse Pauli measurement statistics classical postprocessing stochastic matrix positivity
11 site:arxiv.org circular measurement convolution exact simulation wrapped normal qubit equatorial POVM visibility classical postprocessing Gaussian angular jitter
12 site:arxiv.org Gaussian phase diffusion visibility sinusoid wrapped normal qubit interferometry coherent states phase estimation probability dephasing noise Fourier coefficients
13 site:arxiv.org uniform deconvolution boxcar Fourier coefficients zeros rational periodic convolution null space Diophantine boxcar inverse
14 site:arxiv.org deconvolving uniform distribution bounded periodic boxcar Fourier harmonic signal amplitude positivity shift filter
15 site:arxiv.org third harmonic injection modulation sine wave maximum sqrt 3 over 2 triplen common mode maximum minimum offset PWM
16 site:arxiv.org Bell correlations angular error classical model positivity sinusoidal response visibility deconvolution Fourier coefficients hidden variable detection loophole
17 third harmonic injection one sixth modulation index optimum Houldsworth Grant 1984 DOI sine third harmonic amplitude sqrt 3 inverter harmonic injection peak
~~~
