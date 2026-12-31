# 42U · Can a passive phase response force the Gaussian boundary law?

30 December 2026 UTC · [Source 7d426c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7d426c0a33ef24ae8a63f605ba0001d6552bfeb4) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint and exact question

[42M](reflection-proof.md) imposed a full probability law radial in the minimum. [42P](chords-proof.md) broke the conclusion with time pairs after dropping radiality. Can invariance under one simple physical phase transformation replace radiality, retaining scale symmetry and clustering? Work on the whole real time line with a centered random linear field of covariance $\gamma A$, $\gamma>0$. Let $R_c$ multiply the Fourier test by $(c-i\omega)/(c+i\omega)$ for one fixed positive rate. Compare the full law on every real test before and after. The quantum commutator and any actual family of simultaneous measurements are separate issues.

* The phase is standard. [Ellingson §3.12, voltage reflection at a load](https://phys.libretexts.org/Bookshelves/Electricity_and_Magnetism/Electromagnetics_I_%28Ellingson%29/03%3A_Transmission_Lines/3.12%3A_Voltage_Reflection_Coefficient) gives $(Z_L-Z_0)/(Z_L+Z_0)$, with capacitive termination $Z_L=1/(i\omega C)$. Compare the single-pole cavity in [arXiv:1810.10388, Eq. (1)](https://arxiv.org/pdf/1810.10388#page=3) in rotating units. [FLIP, Def. 2 and following discussion](https://arxiv.org/pdf/2207.07721#page=3) distinguishes all-pass covariance preservation from preservation of other statistics.
* [Passeggeri and Veraart, J. Theor. Probab. 32 (2019), Theorem 2.3 in the preprint](https://arxiv.org/pdf/1704.02503#page=2), [DOI](https://doi.org/10.1007/s10959-018-0864-7), gives Maruyama mixing criteria for infinitely divisible fields in terms of the Gaussian and jump measures. [Baxevani and Podgórski, Theorem 2](https://arxiv.org/pdf/1911.07061#page=16) gives nonergodic autocorrelation in a random harmonic model. [Recent group extension, preprint Theorem 3.8](https://arxiv.org/pdf/2601.17988#page=8) discusses infinite divisibility and ergodicity. Treat exclusion of persistent spectral jumps under mixing as established where those hypotheses hold. The input here does not assume infinite divisibility or independent increments.
* [Mechanisms for the emergence of Gaussian correlations, Condition 1](https://arxiv.org/pdf/2108.07829#page=12) uses spatial clustering with quantitative decay in dynamical Gaussianization. Compare [42M's search](reflection-protocol.md). Searched all-pass filter characterizations, harmonizable processes, spectral independence, classical and quantum Gaussianization, earlier sources and later extensions. Partial open coverage, especially for books. The point to establish here is the implication from a single phase filter plus dilations and clustering of bounded readings. A failed search does not establish originality.

## Frozen comparison

1. Decide whether invariance, under all positive time dilations and one $R_c$, and clustering of exponentials of distant fixed tests force the joint Gaussian law with that covariance. Try generating relative phase delays on disjoint bands, then test for independent spectral increments. Avoid fourth-moment assumptions. Try removing clustering, scale symmetry or the all-pass premise. Compare against simple instantaneous phase mixing of two independent copies and ordinary free optics.
2. Test the [42P](chords.md) law at unit variance coefficient on $h(t)=\sqrt{2\pi}\,t e^{-t}$ for $t>0$ and zero otherwise, the filtered shape, and the Gaussian reference. Use dimensionless time set by $c=1$, also test rates .25, .5, 2, 4 with the last two held out. Compare independent Fourier and endpoint integrals for the cosine transform at jumps 1, 3, 5. Target absolute $10^{-5}$ in scores under refinement. Preserve slow-convergence cases. Check the identity and pure delay.
3. Give one finite bounded contrast at rate 1, jump 3, cosine argument one, with a known full vacuum added for the [realizable displacement version](bandpairs.md). Use independent preparations per setting, directional error .01, maximum .0005 mean score bias per setting. Compare with ordinary random coherent displacement, specify what an apparent violation would mean and the limitations due to bandwidth and finite settings. The ideal line calculation alone cannot certify a physical blank.

## Queries

~~~text
1 Gaussian random processes invariant all-pass filters characterization stationary phase transformations LTI allpass spectral representation independent increments harmonizable
2 harmonizable stable ergodicity mixing independently scattered spectral process infinitely divisible stationary Gaussian Fourier random measure Maruyama
3 quantum vacuum Gaussian beam splitter invariant passive linear optics Gaussianity theorem gaussification dispersive free bosons clustering delocalization
4 characterization Gaussian stationary random field invariant under all unitary phase rotations Fourier multipliers phase randomization stationary filter all pass cumulants
5 "harmonizable" "ergodic" independently scattered random measure Gaussian stationary harmonizable process ergodicity Lévy measures Cambanis Surgailis Rosiński
6 harmonizable infinitely divisible process not ergodic Levy independent scattering non gaussian spectral representation Rajput Rosinski theorem
7 characterization of Gaussian processes all-pass transformations filter invariance spectral independent increments stationary spectral measure Gaussian theorem Cramer independence
8 "stationary" "independent spectral increments" Gaussian ergodic harmonizable spectral process random measures theorem
9 "harmonizable" "not ergodic" finite variance infinitely divisible spectral representation independently scattered stationary random measure stationary processes Gaussian theorem
10 "Ergodicity" infinitely divisible processes Poissonian Emmanuel Roy Maruyama Gaussian Levy measure criterion arxiv theorem
11 single pole all pass optical cavity scattering phase shift measured microwave quantum input output reflection coefficient lossless single sided resonator arxiv
12 "ergodic" "independent increments" harmonizable processes independent spectral increments Gaussian random Fourier integrals theorem Priestley Cramér
13 transmission line capacitive termination reflection coefficient (1-j) all pass capacitor phase formula voltage line reactive circuit lecture notes
14 infinite divisibility harmonizable random Fourier measure theorem spectral representations 'stationary' Gaussian 'increments' strict sense Levy increments independently scattered
15 "all-pass" "Gaussian" "invariance" stochastic processes distribution preserving filters non Gaussian allpass white noise characterization Breidt Rosenblatt
16 site:phys.libretexts.org transmission reflection coefficient load voltage Z_L Z_0 transmission line
17 "Mixing properties of multivariate infinitely divisible random fields" DOI
17 "Signals featuring harmonics with random frequencies" doi
18 site:arxiv.org single sided cavity transfer function reflection coefficient frequency response quantum input output 1 kappa i omega
~~~
