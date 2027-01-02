# 62C · Do failed launches force extra energy changes?

31 December 2026 UTC · [Source 860d884a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/860d884a871cf3ab3927ca3d9c9770b2ba2bc2f2) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

Keep two distinct initial total bare energies with ready weights $q,1-q$, one accepted sector of total dimension $k$ with energies in the same pair, and $N=2k$ incident modes. The only failure sectors are the original two blocks of size $N$. Include both in the final energy reading. Require minimum success $p$ on every incident wave. Find the least joint energy-change rate on failures and the least total rate. Compare unrestricted unitary dynamics with equal unweighted transition strengths in the two failure directions, as for a reciprocal unitary in this basis. Ask separately about the static star of [62B](detuned.md). No bare-energy conservation constraint in this study.

## Screen

* [Schnabel, Bunkowski, Burmeister and Danzmann, Opt. Lett. 31 (2006), Eq. 12](https://arxiv.org/pdf/0707.0206#page=2), [DOI](https://doi.org/10.1364/OL.31.000658), give exactly the scalar reciprocal lower amplitude $\eta_4\eta_6/(1+\eta_2)$ by rationalizing their expression. A shared third port forces cross talk in a symmetric unitary. Credit this result, including the scalar minimum. [Later three-port example, §II](https://arxiv.org/pdf/2408.15304#page=2). [Time symmetry in quantum walks, J. Phys. A (2021), Propositions 5–6](https://arxiv.org/pdf/1703.02542#page=6), [DOI](https://doi.org/10.1088/1751-8121/abf9d0), covers real Hamiltonians and the phase freedom on trees.
* [Herzog and Bergou, PRA 70 (2004), Eq. 27 with d=1](https://arxiv.org/pdf/quant-ph/0403124#page=4), [DOI](https://doi.org/10.1103/PhysRevA.70.022302), give the Helstrom minimum probability of error for two pure states. [Bagan et al., related comparison, arXiv 1206.4145, Eq. 3](https://arxiv.org/pdf/1206.4145) considers discrimination with inconclusive outcomes. Here the failure states themselves have an unavoidable overlap because success erased part of the input label.
* The point to test beyond a scalar three-port is **arbitrary mixing between all output channels** given a minimum over coherent input shapes, then counting both accepted and failed bare-energy changes. The earlier [energy search](detuned-protocol.md), trace methods, measurement bounds, optical and microwave searches and citation checks are limited. No priority claim.

## Test plan

Use $k=2,q=2/3,p=1/8$ and a more asymmetric $q=4/5,p=0.15$ near its feasibility limit. Check equal priors, tiny $p$, saturation at $p=q(1-q)$ and an impossible floor. Compare direct unitary models with scalar Helstrom diagonalization and optimization over failure rotations. Check random symmetric and unrestricted unitaries and Haar rotations mixing all modes. Include a changed channel count and the actual detuned Hamiltonian from 62B. Keep off-resonant transitions on failures separate from those on successes. Tolerance $10^{-9}$ for ideal rates. Estimate the precision needed for the named unequal-prior comparison using a midpoint threshold, sampling risk 0.005 per direction and 0.001 absolute calibration allowance. A nonreciprocal control may keep all observed success probabilities the same. Neither result identifies a source of quantization.

## Search log

~~~text
site:arxiv.org quantum state discrimination failure probability overlap fixed success unambiguous sequential measurement error Helstrom states after failure discrimination
site:arxiv.org minimum error discrimination Helstrom bound rank projective pure states unequal prior optical receivers measurement
site:arxiv.org unitary completion prescribed transfer compression polar decomposition contraction failure isometry symmetric unitary completion reciprocal scattering matrix ambiguity transmission block cosine sine
site:arxiv.org thermal operations minimum work fluctuations energy conserving unitaries post selection failure states distinguishing costs overlap Helstrom 2026
site:arxiv.org filtering unambiguous discrimination failure states minimum error optimal subsequent measurements inconclusive outcome failure probabilities overlap
site:arxiv.org 3 port symmetric scattering matrix lossy optical coherent absorption constrained reflection transmission reciprocal 3x3 unitary triangle
site:arxiv.org reciprocal lossless three port scattering matrix symmetric prescribed coupling 3 port beam splitter unitary matrix bounds crosstalk optical
site:arxiv.org polar decomposition Procrustes isometry orthogonal splitting binary Helstrom optimal measurement square root pretty good measurement probabilities not equal pure states
site:arxiv.org "reciprocal" "three-port" unitary lossless grating coupling diffraction Bunkowski efficiency limits phases minimum transmission
site:arxiv.org operator realization optimal failure probabilities binary states "state separation" probabilistic transformation fixed overlap errors cloning
site:arxiv.org reciprocal quantum walk graph time reversal probabilities Hamiltonian complex phases tree gauge symmetric quantum control time independent fixed Hamiltonian
"phase relations" "three-port" grating Bunkowski diffraction upper lower bounds eta equations coupling mirror
"Distinguishing mixed quantum states" Herzog Bergou 2004 minimum error doi
"Topological classification of time-asymmetry in unitary quantum processes" doi
site:arxiv.org Landau Pollak tradeoff binary measurement probabilities two pure states angle bound exact fidelity Fuchs Caves hypothesis testing ROC pure states tight quantum binary
site:arxiv.org "three-port" reciprocal "bounds" unitary efficiency reflection transmission gratings limit diffraction coefficients
site:arxiv.org minimum transition probability symmetric unitary matrix entries prescribed row reciprocal incoherent multichannel scattering loss transmission matrix bounds
"Demonstration of three-port grating phase relations" phase relations three-port grating coupler arxiv Schnabel "maximum"
"three-port" coupling mirror phase constraints lossless beam splitters Schnabel asymmetric beam splitter unitary "ports" inequalities Optics letters
"General solution" "three-port" reciprocal lossless scattering matrices limits three-port power divider minimum coupling inequality
site:arxiv.org 3-port grating phase relations asymmetric lossless three-port beam splitter Schnabel coupling coefficients minimum maximum
~~~
