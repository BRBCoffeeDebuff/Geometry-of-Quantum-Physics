# 55A · Can passive splitting certify one photon with uncharacterized local counters?

30 December 2026 UTC · [Source 758d533](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/758d533339ee51a1dfa3f5a80561e54ff545f232) · [Plan](../RESEARCH_PLAN.md)

### Observable comparison

The [54Z result](vacuumvote-proof.md) assumes one excitation at entry. Test that premise at the input of a trusted passive device within quantum optics. One spatial and temporal mode may be occupied with arbitrary number statistics. The rest enter in vacuum. Secretly route it equally to three sites drawn uniformly without replacement from $m\ge4$. Independently randomize the three phases with no readable phase or routing labels. Each selected site sees the same local mode and gate whenever selected. Local meters may differ, be nonlinear, have unknown efficiencies and share arbitrary initial memory, even entanglement, independent of the source and setting. No later communication or crosstalk. Count the selected sites' binary reports $N$ per launch and keep the entire record. Also test vacuum, a fixed triple and pairs. Ask whether a positive lower bound on the input one-photon probability follows from a small mean squared error about one, possibly with a correction proportional to the mean count error. Require a strictly positive gap uniformly over unbounded higher number sectors or give the failure.

### Literature and comparisons before analysis

* [Grangier, Roger and Aspect, Eq. (7), Fig. 2](https://doi.org/10.1209/0295-5075/1/4/004), [review in this repository](../Absorption/lamps-protocol.md), and [Sekatski et al., Eqs. (1)–(2) and §§3.1.1–4](https://arxiv.org/pdf/2112.11370#page=2), [published](https://doi.org/10.22331/q-2022-12-13-875), are the primary precedents. Anticorrelation and certification by a splitter are established. Eq. (1) assumes independent thinning for each detector, up to corrections discussed there. [30M](../Absorption/triple-proof.md) already allows general two-input path states with calibrated counting. [Passive collection](collectone-proof.md) covers true excitation counting with mode-dependent transmission. The present contrast trusts a single input, active routing and phase randomization while removing the counter response model.
* [Bohmann et al., Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2), [published](https://doi.org/10.1103/PhysRevResearch.1.033178), test optical classicality by no-click covariance. See also [Sperling et al.](https://doi.org/10.1103/PhysRevLett.118.163602) and [newer multiplexing witnesses](https://arxiv.org/abs/2603.06237), latter checked via arXiv abstract. A nonclassicality criterion and a one-photon bound under shared entangled detector memory ask different questions. [30N](../Absorption/locality-proof.md) already uses secretly selected pairs for classical local field responses. [54Y](weakarm-proof.md) allows arbitrary joint memories on the one-excitation premise.
* [Griffiths, Theorem 1](https://arxiv.org/pdf/1603.00196#page=4), [published](https://doi.org/10.3390/sym8050033), gives the symmetric polynomial representation of Krawtchouk functions. [Berend and Kontorovich, Eq. (1)](https://www.cs.bgu.ac.il/~karyeh/sharp-mad.pdf), Statistics & Probability Letters 83 (2013), give the binomial mean absolute deviation identity and its history. Low-degree Boolean rigidity is established, including [Filmus on the multislice](https://doi.org/10.1017/S0963548319000361) and [Nayar on biased bits](https://arxiv.org/abs/1311.3179). Examine whether the vector constraints of a binary quantum response and the random group of three permit a direct bound. Selective forward and backward searches. No priority claim.

### Predeclared tests

Use direct passive splitting, true vacuum, one photon, two, odd higher inputs and high occupancy. Compare independent on/off counters, arbitrary deterministic number rules, a correlated quantum memory and a classical wave of fixed action. Hold out a larger number of sites and complex memory, and deliberately leak the route or use a single triple. Independently verify the polynomial cross terms and the deviation estimate. Reject an analytic inequality exceeded by $10^{-9}$ on finite examples. Analytic control of all numbers is essential. Report all-trial precision including loss, recovery, background, jitter and finite calibration. No inference about the absolute action quantum from a proof assuming optical Fock space.

## Queries

~~~text
1 certify single photon untrusted detectors shared randomness local network passive splitters unknown detector response vacuum calibration adversarial correlations multiphoton heralded detector independent
2 site:arxiv.org single photon certification untrusted detector vacuum calibration HBT lower bound photon number distribution click threshold benchmark Sekatski 2026
3 site:arxiv.org single photon path entanglement self testing multiport random beam splitter detectors no postselection W state multiphoton
4 site:arxiv.org single photon detector independent multiphoton certification arbitrary response threshold correlations passive splitter vacuum decoy shared randomness device independence
5 site:arxiv.org multiphoton routing probability one detector click loss dark counting arbitrary efficiency quantum nonlocality noncommunicating photodetectors hidden variables Grangier
6 site:arxiv.org quantum nonlocal game multinomial occupancy exactly one strategy no communication random splitting balls bins w state correlations parity locally choosing single leader
7 site:arxiv.org detection-device-independent verification of nonclassical light detector agnostic nonclassicality multiplexing arbitrary correlated detectors Sperling uneven array
8 site:arxiv.org path entangled single photon verification with unknown detector response semi-device independent quantum optics weak assumptions beam splitter Hong Ou Mandel 2025 2026
9 site:arxiv.org single-photon source certification without photon detector characterization autocorrelation unknown efficiency Klyshko multiphoton arbitrary click measurement independence dark
10 site:arxiv.org local hidden variable models anticorrelation single photon beam splitting perfect response threshold identity splitting ratios three detectors contextuality
11 site:arxiv.org noninteractive simulation correlated binomial random variables maximal correlation Lancaster multinomial occupation Krawtchouk partial sums noise stability agreement
12 site:arxiv.org multinomial random partition dictator test exactly one choice noninteractive simulation approximate boolean functions Friedgut Kalai Naor single leader devices correlated
13 site:arxiv.org multinomial Krawtchouk polynomials Lancaster bivariate binomial joint multinomial coordinates eigenfunctions pair correlations Griffiths
14 site:arxiv.org binomial mean absolute deviation mode best bound mad sharp maximum standardized binomial p 1/3 de Moivre formula Berend
15 site:arxiv.org symmetric boolean function maximal level one Fourier weight diagonal symmetric binomial majority fixed bias hypercontractive FKN
16 site:arxiv.org quantum group testing multisplitter detection device independent single photon certification multiplexing detectors arbitrary nonclassicality witness 2026
17 site:arxiv.org quantum strategy multiplayer anti-coordination free game occupancy multinomial Hamming symmetric exact one dictator test perfect strategies
18 binomial mean absolute deviation de Moivre identity closed form n p floor equation Berend Kontorovich sharp bound binomial distribution DOI
19 site:arxiv.org Lancaster distribution bivariate binomial polynomial expansion Krawtchouk orthogonal powers correlated Bernoulli Griffiths Diaconis
20 site:arxiv.org Fourier level-1 inequalities biased parameter n-independent symmetric functions Khinchin binomial sum signs 1/3 standardized mean absolute deviation
21 site:arxiv.org detection device independent verification nonclassical photon number resolving single photon detector model arbitrary active setting adversarial nonclassical 2025 2026
22 Griffiths Multivariate Krawtchouk polynomials composition birth death processes published DOI Theorem 1 2016
23 binomial sharp estimate absolute deviation 2013 Berend Kontorovich doi mean absolute deviation
24 site:arxiv.org single photon discrimination robust certification multiphoton emissions detector uncharacterized optical witness benchmark full click statistics multiphoton 2026 2025 citations Sekatski 2112.11370
25 site:arxiv.org W state active beam splitter uncalibrated detectors arbitrarily entangled ancilla quantum multiplexing nonclassicality photon number thresholds quantum advantage routing 2026
~~~
