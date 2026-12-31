# 57C · Can a single attenuator constrain an arbitrary bright pulse?

31 December 2026 UTC · [Source 025e333](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/025e333e19dc49ff12815207ef509438bfcc1a2d) · [Plan](../RESEARCH_PLAN.md)

## Scope

Replace [57B's independent copies](averagepulse.md) by one stronger preparation, followed by intensity transmission $t$ with a fresh independent Gaussian blank. Use one hidden random phase after preparation, including the two-sign choice. Compare a single on/off rate with matched blank clicks. Let the pulse record before the splitter have any law with an upper bound on its total mean square. Ask for a simple finite upper bound on **any positive response** of the retained classical coordinates. Does a uniform random phase help? How does extra mode access change the answer?

## Closest results and access

* [Andersen et al., Eqs. 6–7](averagepulse-protocol.md) motivate the attenuation step. The phase-space detector literature in [56R](extralight-protocol.md) already contains the exact Gaussian-state issue, including [D'Auria et al., p. 3](https://arxiv.org/pdf/1105.4090#page=3) ([PRL](https://doi.org/10.1103/PhysRevLett.107.050504)). [Rivas and Luis](https://arxiv.org/pdf/0809.3034#page=1) ([PRA](https://doi.org/10.1103/PhysRevA.79.042105)) bound statistics from classical phase-space descriptions. Do not claim the idea of testing positive readout is new.
* [Öztürk, Dulek and Gezici, Propositions 1–3](https://www.ee.bilkent.edu.tr/~gezici/papers/2019_TVT.pdf#page=2) ([journal record](https://research.hacettepe.edu.tr/en/publications/convexity-properties-of-detection-probability-for-noncoherent-det-3/)) give the detection curve for a sinusoid with random phase in Gaussian noise, its change of curvature and the optimal two-power strategy. [Gil, Segura and Temme, §2.1 Eq. 7](https://arxiv.org/pdf/1311.0681#page=3) give the incomplete gamma series. The conditional noncoherent curve and power optimization are established. [57A](copyblank-protocol.md) covers known-direction power. The specific comparison here needs the level change from a physical full blank to the **attenuator contribution** and total input noise, with arbitrary unknown input distribution. Seek a transparent certificate without relying on a fitted extremizer.
* Public full texts and indexed matches only. Search included detector tomography, hidden positive models, optimal signaling, loss, Gaussian smoothing and phase-insensitive probing. No priority inference.

## Frozen tests

Use [56R's weak pulse](extralight.md) at output action 0.25, efficiency 0.8 and blank probability 0.01. Start at $t=1/8$ with an independent uniform phase and a single complex pair. Test binary sign control, hidden extra coordinates, leaks of phase information and non-Gaussian source variation. Compare a coarse formula to an exact conditional likelihood or known power envelope, normal samples in two axes and the conventional optical prediction. Resolve probabilities to $10^{-7}$ on the deterministic grid. Give one decision rule with calibration and sample size.

## Queries

~~~text
1 coherent state classical simulation positive phase space hidden variables optical photodetection using beam splitter attenuation single photon detector Wigner negativity coherent probes
2 site:arxiv.org Gaussian optical loss channel positivity of detector response Wigner function no-click Gaussian convolution squeezed coherent photodetection probe witness
3 site:arxiv.org measurement negativity single photon detector witness vacuum weak coherent states efficiency Wigner function calibration no click
4 site:arxiv.org optical homodyne phase randomized weak coherent vacuum pulses arbitrary classical threshold detection hidden variable model beam splitter attenuation tests classical optics
5 site:arxiv.org distribution free optical attenuation non Gaussian light heterodyne vacuum dependence classical field photon count operational noncontextual Gaussian model phase-space
6 site:arxiv.org strong data processing Gaussian channel entropy contraction smoothing high dimensional entropy Fisher Ornstein Uhlenbeck Gaussian drift Lehec optimal feedback
7 Dulek Gezici optimal signaling power random sign binary antipodal signal Neyman Pearson two-sided Gaussian shift average energy constraint time sharing
8 optimal stochastic signaling power allocation Neyman Pearson noncoherent detection random phase Gaussian signals Marcum Q convexity detectors
9 site:arxiv.org detection probability convexity generalized Marcum Q threshold noncentral chi square random power allocation concave envelope Wi-Fi unknown phase
10 site:arxiv.org coherent state amplification attenuation single mode Wigner negativity POVM hidden classical photon detection lower bound phase randomised laser detector certification
11 site:arxiv.org tests of nonclassicality of detectors bounds response to coherent states Wigner non negativity thermal probe Rivas Luis maximum
12 site:arxiv.org Gaussian location mixture signal energy detection bound Neyman Pearson variance signal random antipodal detection rate convex power allocation binary symmetry
13 site:arxiv.org Marcum Q Poisson representation noncentral gamma mixture convexity partial derivative detector detection probability
14 Dulek Convexity properties Detection Probability Noncoherent detection Sinusoidal carrier theorem 1 doi additive q function pdf
15 phase randomized coherent states photon avalanche detector classical positive response dark bounded optical Wigner probability witness click coherent input phase calibration unknown source attenuator
~~~
