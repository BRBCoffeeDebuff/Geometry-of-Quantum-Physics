# 57Z · Can a finite calibration cover every direction?

31 December 2026 UTC · [Source 1116acc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1116acc6c6d1d2b392999a1643718ed1f21a2288) · [Plan](../RESEARCH_PLAN.md)

## Target before computing

[57Y](unsteady-proof.md) requires a uniform bound on fluctuations in the occupied space. Test two full modes and at least two independent blanks first. Does conservation, joint consistency of nonnegative readings under completion, darkness and access to every complex orthonormal basis force the aligned variance to have the shape familiar from polarization optics? Does this also determine fluctuations at arbitrary mixed outputs of this same preparation? A finite calibration would replace a noise assumption. It cannot verify universal consistency. Seek a finite set for prediction, test the tempting single four-output setting, and compare against measuring the means directly. Keep the sharper dependence of the 57Y error on noise as a distinct question.

## Literature boundary

* [Björk et al., Phys. Rev. A 85, 053835 (2012)](https://doi.org/10.1103/PhysRevA.85.053835), [Eqs. 12–13 and adjacent directions](https://arxiv.org/pdf/1111.5512#page=3) already give a quadratic directional variance and reconstruction from three axes plus three diagonals for Stokes observables. [Söderholm et al., New J. Phys. 14, 115014 (2012), §4.2.2](https://arxiv.org/pdf/1210.1680#page=8) exploit a fixed-photon-number relation to reduce second moments to five independent quantities. See also [Hofmann and Takeuchi, Phys. Rev. A 69, 042108 (2004), §II](https://arxiv.org/pdf/quant-ph/0310003#page=2). The shape and axis recipe are familiar. A fixed continuous total by itself supplies no quantum Casimir relation.
* [Ling et al., Phys. Rev. A 74, 022309 (2006), Fig. 1](https://arxiv.org/pdf/quant-ph/0603126#page=2) use a tetrahedron to measure first-order polarization. [Titchener, Solntsev and Sukhorukov, Opt. Lett. (2016), Eqs. 2–3](https://arxiv.org/pdf/1601.02344#page=2) reconstruct a two-photon state through one larger circuit. [Scalable on-chip quantum state tomography, Fig. 1](https://doi.org/10.1038/s41534-018-0063-5) and [Wang et al., Science 361 (2018), supplement Fig. S1E and text](https://arxiv.org/pdf/1804.03494#page=7) already compare distinct-output correlations with the number of parameters. The latter gives the $N+3$ mode condition, five for two photons. [Banchi et al., Phys. Rev. Lett. 121 (2018), Theorems 1–2](https://arxiv.org/pdf/1806.02436#page=2) treat linear optics with photon counting. One-shot apparatus designs and five ports per se are prior territory.
* [Caves et al., Found. Phys. 34 (2004), Theorem 1](https://arxiv.org/pdf/quant-ph/0306179#page=3) use frame functions on all effects. [Barnum et al., Phys. Rev. Lett. 104 (2010), Appendix Eqs. 14–21](https://arxiv.org/pdf/0910.3952#page=4) derive bilinearity by Gleason on each side of a bipartite measurement. [Wallach, Theorems 1–2](https://arxiv.org/pdf/quant-ph/0002058) treats ordinary and unentangled frames. Here the measured pairs are restricted to orthogonal rays **of one apparatus**. Equal projections onto the occupied space need not a priori imply identical pair readings. Recovering unconstrained arguments from this restricted domain is the point to check.
* December 31 UTC. Searched article text, web-indexed manuscripts and abstracts, references back to earlier tomography and subsequent work. Site-restricted full-text searches 11–13 returned nothing and were repeated without those filters. Some publisher pages only exposed metadata. This is a targeted comparison, with no priority claim.

## Frozen comparison

Classical wave powers have zero noise for a fixed coherency matrix and a quadratic aligned variance for an ensemble. Ordinary Stokes operators give the quantum covariance recipe above. Include whole particle and continuous responses, random input mixtures, a deliberately incomplete calibration, changed completers and novel complex bases held out from fitting. Rank is checked algebraically as well as numerically. Compare the original axis recipe, one regular tetrahedron, a second distorted tetrahedron, and a five-port setting with poles and a trine. Numerical seed 55726, tolerance $10^{-9}$ for event sums and recovered moments. Use one falsifiable held-out comparison with a systematic budget. Check that moments are not mistaken for a full probability law. Reject a claimed reconstruction if a second admissible model matches all its data and disagrees elsewhere.

## Queries

~~~text
1 site:arxiv.org Gleason frame functions second moment orthogonal pairs variance frame non-contextual quantum number joint distribution optical noise tomography
2 site:arxiv.org photon variance polarization number difference Stokes covariance reconstruction higher order polarization tomography six directions uncertainty
3 site:arxiv.org qubit 2 design mutually unbiased bases moments average measurement variance reconstruction all directions bound polarization tomography spin covariance
4 site:arxiv.org quantum tomography polarization moments second order six Stokes observables  polarization noise ellipsoid spin covariance matrix
5 site:arxiv.org minimum number of measurements second moments angular momentum quantum tomography variance anticoherent states equal directions mean spin
6 joint probability distributions frame function product of POVMs Gill Wallach Gleason qubit bipartite unentangled measurement covariance matrix polarization pair statistics Naimark dilation
7 site:arxiv.org Gleason theorem quantum state joint pairs second moments of measurement probability orthogonal product spaces positive bilinear form tensor product measurement covariance
8 site:arxiv.org Bloch sphere spin variance quantum measurement noncontextuality angular dependence quadratic from Gleason frame functions polarization tomography joint outcomes
9 central moment description polarization quantum states light Björk DOI citations Stokes covariance matrix six measurements polarization quantum state Q tomography 2025 2026
10 site:arxiv.org 'number correlations' projective design frame POVM covariance Gleason bipartite correlations no signaling positive bilinear short Barnum
11 site:arxiv.org orthogonal pairs of unit vectors Gleason frame function covariance quantum noise orthogonal ray product condition rank two dilation pair joint
12 site:arxiv.org joint probabilities positive bilinear operators separated quantum systems Barnum no signaling Gleason theorem bipartite POPT
13 site:arxiv.org generalized qubit tomography Stokes covariance matrix hidden polarization 2025 2026 variance polarization degree Bjork order
14 positive on product tensors Barnum No signaling locally quantum joint correlations bipartite Gleason measurement theorem
15 Stokes moments optical polarization covariance matrix polarization tomography photon number second order variance Poincare sphere directions 2025
16 Gleason theorem orthogonal pairs Hermitian form joint statistics quantum measure covariance probabilities
17 site:arxiv.org two tetrahedral measurements four outputs arbitrary photon number variance polarization covariance matrix complete measurement intensity tomography division of amplitude polarimetry
18 site:arxiv.org two settings tetrahedral polarization tomography joint measurement Stokes vector covariance matrix photocount statistics multiport symmetrically informationally complete
19 site:arxiv.org tetrahedron polarimeter simultaneous Stokes covariance higher order photon polarization tomography noise four detectors multiphoton correlations moments
20 site:arxiv.org joint probabilities covariance tomography frame functions orthogonal rays measurement spin shot noise noncontextual 2026
21 site:arxiv.org single measurement tomography correlations five outputs triangular bipyramid qubit POVM second moment multiport five detectors tomographically complete
22 site:arxiv.org multiphoton tomography one setup five detectors two photons Stokes moments coincidence counts 5 outputs biphoton symmetric state division amplitude interferometer photon tomography
23 site:arxiv.org coincidence tomography biphoton unitary five output modes ten coincidences minimum frame two photon polarization
24 site:arxiv.org optical tomography two photons 5 output ports N=2 M=5 projective measurements spatial correlations single setup metasurface qubit
25 Titchener N+3 number of outputs 5 two photons minimum full quantum tomography two input modes correlations distinguishable symmetric matrix 2016 five detectors
26 site:arxiv.org two photon tomography 'five' coincidence counts photon polarisation permutationally invariant 'Titchener' 'N+3' tomography 5 outputs
~~~
