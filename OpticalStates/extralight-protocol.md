# 56R · Can reading the entire Gaussian sheet rescue an ordinary quiet detector?

31 December 2026 UTC · [Source 10d82eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/10d82eb4f828b782a1fc5661902f3c50971ee8fa) · [Plan](../RESEARCH_PLAN.md)

## Candidate implication

Take the [56Q field](sheetstrength-proof.md) literally as classical information available to a detector. Model a coherent illumination by adding its deterministic harmonic extension to the mean, with covariance unchanged. Couple $m$ orthogonal modes, measure one quiet or active bit in one gate and keep all trials. Compare the quantum off law $c\exp(-\eta A/a)$ in [42M's units](reflection-proof.md), with independently calibrated $c$ the probability of quiet on blank and $0<\eta\le1$. Ask whether **any** classical response of the whole sheet can reproduce that law, even locally near zero. If it fails, allow deterministic linear additions to the interior with zero edge value and minimize their excess squared-gradient cost. Include an anisotropic control. Separate a finite set of observations from matching a curve.

## Overlap and limits

* [D'Auria et al., p. 3, $W_{\rm on}(0,0)$ and the APD threshold](https://arxiv.org/pdf/1105.4090#page=3) ([PRL](https://doi.org/10.1103/PhysRevLett.107.050504)) and [Rahimi-Keshari et al., Eqs. (3.17)–(3.20)](https://arxiv.org/pdf/1511.06526#page=8) ([PRX](https://doi.org/10.1103/PhysRevX.6.021039)) already give the one-mode Wigner threshold and the ordered response functions. Treat that obstruction as established. [Direct certification with optical probes](https://arxiv.org/pdf/2101.03509) ([PRL](https://doi.org/10.1103/PhysRevLett.126.043601)) is an experimental precedent. [30V](../Absorption/surface-proof.md) distinguishes a classically readable cloud from a quantum field with specified commutation law. A reader of the whole classical variable is granted both coordinates.
* [Powell and Wu, Proposition 2.5](https://arxiv.org/pdf/1509.02462#page=7) ([published](https://doi.org/10.1214/16-aihp789)) state the field decomposition. Gaussian shifts, Cameron–Martin norms, uniqueness of Gaussian convolution and optimal binary tests by likelihood ratios are prior tools. The smaller comparison asks how much additional **nonminimal** sheet action is necessary to make a nonnegative response possible across input modes. Search included phase-space simulation, multimode dark counts, eavesdropping by an interior readout, Gaussian decisions and free-field information. Public sources and selected related work only. No assertion of priority.

## Before computing

Check the scale against the Gaussian vacuum and coherent-state photon counting. Verify by conditioning on the edge, an independent finite lattice with the same calibration and numerical convolution of the candidate readout. Test two modes, hidden signs, unequal couplings, quiet probability one and large dark rates. Use deterministic tolerance $10^{-8}$, independent trials and one prespecified finite rejection with calibration. Additional information about preparation, a changed noise law or a truly quantum reader can invalidate this test. Separate an abstract gradient budget from any claim about physical energy expended.

## Queries

~~~text
1 photodetection Wigner function on off detector dark count threshold Wigner negativity efficiency Gaussian coherent input positive Wigner measurement classical simulation detectors tomography
2 site:arxiv.org POVM Wigner negativity single photon avalanche detector dark counts on off threshold efficiency Wigner positivity multimode detection s ordered
3 site:arxiv.org classical simulation boson sampling detector POVM photon counting thermal noise Wigner positive on off threshold indistinguishability dark ct Rahimi-Keshari Lund Caves multimode
4 site:arxiv.org Wigner negativity of quantum measurements certification coherent states finite probes on-off avalanche photodetector witness multiple modes efficiency 2026
5 site:arxiv.org classical Wigner detector response displacement Gaussian vacuum impossibility dark count stochastic electrodynamics Santos positive phase space quantum detector realistic model photocounts
6 site:arxiv.org quantum detector nonclassicality certification Wigner function photon counters coherent probes lower bound statistics Gaussian threshold positive classical detector tomography 2025
7 site:arxiv.org 'Direct experimental certification' single photon detectors Wigner positivity Fiurasek quantum measurement witnessing coherent thermal probes
8 site:arxiv.org Wigner positivity photodetection condition single photon detector on off dark count witness 'threshold' detector dark counts classical simulation boson sampling statistics Wigner POVM loss multiple modes unmatched modes
9 site:arxiv.org Wigner negativity witness detector multiple displaced coherent states finite samples positive response Gaussian distribution detection classicality photonic measurement nonclassicality phase space 2026
10 site:arxiv.org on off detector Wigner dark count 'multimode' Wigner function dark click probability M modes nonclassicality multiplexed threshold click measurement certification optical POVMs
11 site:arxiv.org discrimination coherent states minimum dark count sensitivity receiver threshold vacuum Wigner positive operation homodyne Neyman Pearson sharp bound Gaussian classical mixtures photon statistics
12 site:arxiv.org minimum Cameron Martin norm extension conditioning Gaussian field boundary trace orthogonal harmonic extension shift Kullback Leibler distribution distinguishability relative entropy Dirichlet Gaussian free field conditional law quantum optics
13 site:arxiv.org classical simulation inefficient detectors Wigner POVM finite displaced optical detector outcomes photon counter dark count multimode 'Wigner' phase space bounded positive Husimi
14 site:arxiv.org Wigner negativity photodetector 'dark' sufficient condition 2026 simulations multimode threshold detector phase space optical Gaussian PNR detectors efficiency Rahimi-Keshari click
15 site:arxiv.org multimode dark counts 'Wigner' hybrid detector probability response click POVM threshold coherent states displacement laguerre inverted Gaussian function squeezed detectors positivity nonclassicality witness 2025
16 site:arxiv.org Gaussian location experiment Markov kernel blackwell deficiency detector threshold photon counting poisson impossible likelihood ratio data processing Cameron Martin entropy classical wave hypothesis Naimark
17 site:arxiv.org 'Wigner function' single photon avalanche photodiode 'dark' transition noise negativity witness detector Fiurasek arXiv 2101
18 site:arxiv.org linear representation positive detector functions vacuum smearing Wigner phase space quantum optics Gaussian density threshold hidden variables dark clicks classical signals detector efficiency 2026
19 site:arxiv.org Gaussian convolution photodetection Wigner function POVM positivity efficiency threshold dark counts Wigner positivity condition mode matrices detector 2026 phase space nonclassical depth multimode
20 site:arxiv.org Cameron Martin norm Gaussian free field relative entropy shift harmonic extension conditional boundary data energy minimum GFF Gibbs domain wall
21 site:arxiv.org Gaussian shift minimum energy detection unknown binary phase Neyman Pearson antipodal noncoherent detection two sided normal signal power threshold
22 site:arxiv.org quantum threshold measurements response Gaussian coherent state positive symbol dark probability precise threshold determinant multiple modes detector efficiencies classical phase space simulation
~~~
