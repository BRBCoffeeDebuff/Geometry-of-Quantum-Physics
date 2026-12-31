# 53G · Does adding a path compare the complete waves?

30 December 2026 UTC · [Source 774df2d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/774df2d04bf2e9dfcdff7b2df4aa1ae7c0e8600a) · [Plan](../RESEARCH_PLAN.md)

## Claim and test of assumptions

For [53F](idlepaths-proof.md) with fixed signed powers $r,s$ and $h=r+s$ on all enlarged arrays, compare two ways to control a path transformation. In one method enlarge the ordinary array, encode its one column, then use the same path reader. In the other method coherently split the entire encoded wave and use a calibrated control readout. Can the physical models be identified while preserving the geometry of the localized arm preparations? Try the smallest two populated arms, give each one unused coordinate, and compare the four waves obtained by swapping neither, either or both into the unused coordinates. Test mere commutation and simultaneous phase inversions as weaker conditions. Check that the proposed comparison in 53F is labeled correctly.

The conventional path model and classical coherent intensities use the enlarged one-column splitter. The conventional whole-wave control formula for two specified pure states uses their complete vector overlap and a particular phase convention. No rule about access to that second operation follows from a list of path probabilities.

## Literature and remaining distinction

* [Araújo et al., discussion on p. 3](https://arxiv.org/pdf/1309.7976#page=3), [published](https://doi.org/10.1088/1367-2630/16/9/093026), distinguish a unitary black box from an interferometer with a known untouched subspace. [Controlled channels, Thm. 1](https://arxiv.org/pdf/2106.12463#page=8), [published](https://doi.org/10.26421/QIC21.15-16-5), relate control to choosing a Kraus operator. [Phase conventions, Thm. 1](https://arxiv.org/pdf/2612.34978#page=3), December preprint, concerns phase-invariant unknown inputs. Here all wave matrices and phases are specified. We compare two concrete embeddings even with full control knowledge.
* [Branch locality discussion, p. 4](https://arxiv.org/pdf/1412.7112#page=4), [published](https://doi.org/10.1098/rspa.2017.0596), concerns states with zero support in the acted-on branch. The test here concerns wave **increments** on states with both branches occupied. Compare [Postulate 3](https://arxiv.org/pdf/1403.4147#page=2), [published](https://doi.org/10.1088/1367-2630/16/12/123029), about interference with blocked slits in probability. This comparison does not use slit subtraction at the level of probabilities. See also [53F](idlepaths-protocol.md) for alternatives with tensor powers. Search and citation checks were selective.

## Preselected checks

Compare explicit arrays, Gram angles and direct numerical splitter propagation. Include degree three with charge one, hold out degree five and a complex input, tolerance $10^{-9}$, seed 5307. Check a phase-flip control. Use the same 1,000-launch comparison as 53F only to interpret its existing two alternatives. For a separate design involving all four histories compare ordinary and degree three. Require power .95 on 200 independent launches with absolute bias .005 per probability and conditional size .025. Allocate .025 for independent calibration. Treat the designs as alternatives. If using both, require a joint correction.

## Queries

~~~text
1 coherent control quantum channel vs control of unknown unitary direct sum extra path interferometer distinguish global phase higher tensor power multi photon interferometry superposition of evolutions
2 site:arxiv.org coherent control quantum channels direct sum vacuum extensions sector preserving Vanrietvelde Chiribella Abbott Araujo paths bypass unitary unknown control
3 site:arxiv.org interferometer single particles versus N simultaneous copies Mach Zehnder photon count NOON state collective tensor power coherent path overlap swap test one particle visibility
4 site:arxiv.org quantum theory alternatives Born rule tensor powers symmetric local tomography higher order interference Galley Masanes modes blocking slit operational no signalling composition
5 site:arxiv.org no higher order interference multi path quantum theory derivation superposition axiom two slit coherence Barnum Muller Ududec Sorkin filter composition postulates
6 site:arxiv.org superposition principle derive single particle interference one sector path additivity direct sum quantum channel vacuum unitary local phase matters
7 site:arxiv.org single particle process coherently controlled interferometer vacuum sector extension communication independent action superposition trajectories Chiribella Abbott 2025
8 site:arxiv.org no go theorem coherent control bypass unknown unitaries direct sums programmable control operations 2026
9 site:arxiv.org no simultaneous action disjoint local unitaries zero double difference single particle representations locality disjoint group generators multi particle Sorkin amplitude additivity
10 site:arxiv.org single particle multiple paths locality transformations commuting disjoint operations representation single particle no double occupancy tangent information locality phase linear optics reconstruction
11 site:arxiv.org characterization one particle sector nonlocal single particle commuting local phase transformations generalized probabilistic theories single system locality interferometer representation single excitation
12 site:arxiv.org SU(n) representation classify restriction disjoint root subgroups A1 times A1 trivial small representations weights root operators products annihilator minimal representation
13 site:arxiv.org "branch locality" single particle interference branch swap coherence operators operational superposition locality Dahlsten Garner
14 site:arxiv.org interference quantum channels coherent control path superposition extensions direct sum sector preserving implementations vacuum trajectory Kristjansson experiment ordinary interferometer paths
15 site:arxiv.org reconstructing quantum theory interferometer phase information no simultaneous actions branch locality single system single particle second order interference oracle complexity
~~~
