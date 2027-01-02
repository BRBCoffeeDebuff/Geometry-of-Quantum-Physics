# 77K · Can one counter compare sharing and interference when both incident waves fluctuate?

1 January 2027 UTC · [Source 1f87baef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f87baef5fd5192c99a0f5e84577a233c61366df) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Use the [four switch settings](blankchoice.md) to measure $C=r_{10}+r_{01}-r_{00}-r_{11}$ and two opposite phases of a balanced combiner to measure $D=r_+-r_-$. Each rate is an unconditional click probability on the scheduled gate, using one on/off detector. Search for the **sharp** boundary in these two observables for arbitrary joint classical field distributions with ordinary Poisson conversion and matched losses. In particular test $|D|\le 2\sqrt C-C$ on $[0,1]$. Does the phase comparison exclude classical intensity fluctuations without assuming either a common splitter input or weak light? Can a different classical detector fool it?

## Closest results

* [Jacques et al., Eq. (1) and p. 2 interference results](https://arxiv.org/pdf/quant-ph/0610241#page=2), [Science 2007](https://doi.org/10.1126/science.1136303), use a common incident beam, two readers and coincidence statistics. See [Grangier et al., pp. 174–175](singlemeter-protocol.md). [Bohmann et al., Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2), [Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.1.033178), derive covariance inequalities using a shared intensity and monotone response. Two arbitrarily anticorrelated arms can defeat that premise.
* [Chou et al., Eqs. (3)–(4) and Table I](https://arxiv.org/pdf/quant-ph/0510055#page=3), [Nature](https://doi.org/10.1038/nature04353), compare coherence and simultaneous excitations to bound entanglement using a projected density matrix. Here the classical benchmark allows any intensities and the readout saturates at one mark. A claim about entanglement requires a separate argument. The [2025 multipartite path study](https://doi.org/10.1103/PhysRevA.111.022619) concerns local state estimation (abstract only). [Catani et al., Eqs. (1)–(2)](https://arxiv.org/pdf/2211.09850#page=3), [PRA](https://doi.org/10.1103/PhysRevA.108.022207), use predictability, visibility and noncontextuality, different observables and premises.
* [Semenov and Klimov, Eq. (15) and §5](https://arxiv.org/pdf/2009.05843#page=8), [NJP](https://doi.org/10.1088/1367-2630/ac40cc), give a general convex test. A single binary **setting** cannot exclude a classical field. The related [single on/off detector work by Kovtoniuk, Bohmann and Semenov, §III.A, Eqs. (22)–(23)](https://arxiv.org/pdf/2601.13869#page=4), [Phys. Rev. A 113, 063726 (2026)](https://doi.org/10.1103/pknl-24xd), already gives sharp tests using variable attenuation of a single input. At half and full sensitivity $P_{\rm half}^2\le P_{\rm full}$ for classical silence probabilities. Use this shortcut when it answers the question. Our comparison concerns the relation of the fringe to the input-arm overlap, with no adjustable attenuation required.
* The convex witness method, Cauchy–Schwarz and Jensen inequalities are standard. The proposed formula could be a special case of broader bounds. Followed references to the anticorrelation and duality results and checked subsequent indexed applications. Limited to indexed and accessible texts, no priority claim.

## Comparison before calculation

Use equal effective efficiencies, postselection forbidden, dark probability independent of setting. Model classical fields by arbitrary coherent mixtures including vacuum, imbalance, multiple modes and correlation. Compare conventional quantum optics for the same measurement, a balanced single path excitation in coherent superposition, its dephased mixture, and a coherent state. Include two photons and dark rates. Derive the narrow consequences for standard semiclassical detectors, and try breaking the result with a different response or a gain change on recombination. Try an elementary derivation and ask whether all the tests reduce to an existing two-setting inequality.

Fix the sign with independent phase calibration. One decision only, testing $D-1.5C\le .4$ with setting probabilities proportional to absolute coefficients. Use 18,000 gates, .001 one-sided sampling risk, .001 joint calibration risk, .004 maximum absolute error in the mean binary score. For power aim for .95 at effective detected single-photon probability .8, dark probability at most .01, perfect phase matching before errors, and at most .01 arbitrary contamination. Include vacuum and missed launches in the effective probability or bias exactly once. Keep dark and coincidence controls in the same window. All other settings are diagnostic.

Seed 77011. Compare raw optical rates from the complex fields on explicit adverse inputs and random samples with the proposed boundary. Seek saturation on the boundary, refine a convex hull separately and check its deviation below .001 on the finest grid. Independently sum photon numbers on selected coherent inputs, varying cutoff to reach $10^{-8}$. Compare fixed-count binomial tails with synthetic batches. Retain failed claims.

## Search log

~~~text
optics classical pulse visibility single photon anticorrelation inequality interference nonclassicality coherence click statistics variable attenuation measurement one detector no click phase scan
classical optical fields first order coherence and photon coincidences visibility product click detector classical inequality antibunching two mode single photon
nonclassicality witness quantum optics single detector threshold attenuation no click Jensen variable efficiency click counting unbalanced multiplexing Bohmann
phase sensitive nonclassicality criteria no-click interference visibility multiphoton single excitation one detector beam splitter single photon entanglement witness concurrence
positivity Glauber Sudarshan P function fringe visibility threshold detectors classical stochastic light first order coherence correlation inequalities Cauchy Schwarz two sources
Chou entanglement concurrence single photon d visibility p11 vacuum double excitation entanglement without truncation arxiv 2005 ensemble
single photon path entanglement witness threshold detectors coherence visibility without truncation high excitation concurrence p11 Bader Chou Peruzzo
site:arxiv.org "single-photon" measurement coherence nonclassicality visibility autocorrelation coincidence entanglement quantifying visibility QKD single-photon waveparticle
site:arxiv.org "single-photon" interference visibility classical light upper bound coincidences split light intensity detector Grangier wave duality boundary
site:arxiv.org "nonclassicality" interference no-click phase visibility single detector Hanbury Brown single arm positive P measurement inequality
site:arxiv.org quantum optics no click correlations detector independent nonclassicality classical light attenuations Chebyshev Bohmann
"path entanglement" "visibility" "threshold detectors" single photon unbounded Hilbert space concurrence visibility fringe coincidence without additional measurement entanglement witnesses
classical states "click" "visibility" upper bound interference coherent states non-classicality Grangier anticorrelation inequalities in double slit with variable phase
"Measurement-induced entanglement" "concurrence" "visibility" single photon coherence higher multiphoton correcting threshold measurement visibility 2025
interference visibility click difference bounded detection probability optical two modes classical coherent field nonclassicality single detector phase modulation wave-particle duality anticorrelation 2026
hyperbolic sine geometric convexity logarithmic convexity geometric means exponential minus one multiplicative convexity function geometric mean inequalities
"quantum state estimation of multipartite single-photon" arxiv path entanglement 2025 measurements threshold
"dual form" quantum optics classical simulation problem Semenov coherent threshold detection nonclassicality certificate alternate settings single detector inequality 2025
"aspects of the phenomenology" Spekkens interference epistemic restriction interference classical quantum which path no go
"interference" "double clicks" classical light first order coherence lower bound single photon interferometer classical visibility wave noise click detector anti coincidence
"nonclassicality" "phase" "no-click" coherent states unbalanced homodyne displacement inequalities multiple settings single on-off detector phase space correlation no clicks 2025
~~~
