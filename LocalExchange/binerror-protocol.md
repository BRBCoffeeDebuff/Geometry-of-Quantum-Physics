# 71Y · Can one stationary mixture bound a meter’s worst error on entangled inputs?

1 January 2027 UTC · [Source 3487449f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3487449fe329e76824fd36b75da4301449574651) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

Convert the transformed square in [71X](quietoperator.md) into a bound on the largest error for rounded energy labels in finite dimension. Include arbitrary quantum side information. Compare with simply retaining the preparation label on reference inputs. Check how calibration design and spectral spacing affect the guarantee.

* [Schwonnek, Reeb and Werner, (6), (9)–(11)](https://arxiv.org/pdf/1604.00382#page=7), [Mathematics 4 (2016)](https://doi.org/10.3390/math4020038), give the eigenstate calibration cost and its uniform average as a single entangled reference error. With zero-one cost their (10) for a complete basis is exactly the mean assignment error used below. Their (11) orders these errors below the worst transport cost. We seek an explicit upper bound in the reverse direction with ancillary discrimination, also allowing degenerate targets and a nonuniform weighted square.
* [Blumoff et al., §III A–C](https://doi.org/10.1103/PhysRevX.6.031041), [open paper](https://jianggroup.yale.edu/sites/default/files/physrevx.6.031041.pdf_implementing_and_characterizing_jacob.pdf#page=4), PRX (2016), distinguish assignment, detector and instrument fidelity. [Exploring Quantum Average-Case Distances, (33) and Lemma 15](https://arxiv.org/pdf/2112.14284#page=16), [IEEE TIT (2023)](https://doi.org/10.1109/TIT.2023.3250100), compare a different average over probes with operational distance. [Kretschmann, Schlingemann and Werner, (1)–(2) and Theorem 1](https://arxiv.org/pdf/quant-ph/0605009), preprint version consulted, relate channel distinguishability and dilations. These supply several standard routes to continuity.
* Screened later citations, coherent readout errors, measurement benchmarking, worst versus average distance and finite measurement uncertainty. The narrow comparison is a direct bound from loss in the wrong subspaces to discrimination with side information, followed by a design and sample-cost comparison for the optical score. We make no claim that the matrix bound is new.

## Fixed comparisons

Nearest label in exponential coordinates, fixed tie rule. Count an error as half the trace norm distance of the resulting classical and reference output states, maximized over inputs. Include wrong answers recorded as no energy under the same rule. No discarded trial. Goal for the primary binary comparison is to certify an error below .20 against alternatives at or above .20 with false certification probability below .001.

Use $A=(1,1/4)$, uniform stationary mixture, the three settings in 71X and absolute calibration bias at most .0001. Test the one-sided criterion sample mean below .00035 at 64,000,000 launches. As a comparator keep independently trusted reference labels for the same mixture and require no errors in 400 direct trials with the same absolute bound on misassignment bias. Treat the two proposals as alternatives and check their combined false certification budget. Compare a perfect meter, sharp rotations, effects with matching diagonals and blind subspaces. Independently calibrate mixture, after-loss preparation, routing, spectral scale, dark counts, energy bins, stability and recovery. No power promised for the other cases.

Prove the bound or break it before interpreting simulations. Directly compare binary discrimination with eigenvalues. Exercise the multilevel operator inequality with random projectors on a reference, random entangled inputs, noncommuting effects, a degenerate level, unequal gaps and a poorly sampled direction. Compare uniform and gap-dependent probe weights. Check matrix identities and inequalities to $10^{-10}$. Draw trials by multinomial or binomial counts with seed 71025 at one hundredth and full size. Check estimates against exact probabilities to five predicted standard errors plus $10^{-10}$. Keep failure of any linear estimate in place of a square root.

## Search log

~~~text
certification quantum measurements average fidelity to ideal projective measurement worst case diamond distance readout errors basis state tests
projective measurement calibration error eigenstates bound diamond norm ideal energy measurement discrimination trace distance off diagonal POVM sqrt
worst-case fidelity quantum measurements certification POVM average readout fidelity coherent error average to worst bound dimension
certifying quantum measurements via eigenstates diamond norm measurement device detector tomography Naimark calibration error
bounding worst case distance measurement channels average basis fidelity POVM diamond norm 2025 2026 quantum measurements
photon counting detector verification fidelity worst case black box certification optical detectors projective measurements tomography reference
quantum measurement calibration error Wasserstein eigenstate tests discrimination sharp observable bounds Busch Werner approximate PVM
"measurement fidelity" average quantum measurements readout error bounds Magesan Cappellaro arxiv
"verification of quantum measurements" projective measurements average quantum fidelity entangled input arxiv
"quantum measurement" "average" infidelity diamond distance projective measurements POVM detectors projective measurements testing Montanaro trichotomy
"measurement channels" "diamond" average-case distance POVM certification arxiv average case POVMs
"readout" "worst-case" fidelity "POVM" quantum readout error detection eigenstates discrimination entangled tester distance
average case distances POVM operational distinguishability quantum measurements Maciejewski worst case
measurement uncertainty for finite quantum observables calibration error Werner arxiv
Stinespring dilation operator norm diamond norm distance channels continuity theorem Kretschmann Schlingemann Werner Eq arxiv
"POVMs" "diamond" "measurement fidelity" readout projective measurements bounds detector benchmarking coherent readout error state discrimination
"POVM" "measurement fidelity" "worst-case" projective state discriminating assignment error bounds eigenstate POVM 2026
"readout" "diamond distance" POVMs fidelity assignment entanglement computational basis detectors diamond distance versus assignment fidelity
"measurement" "assignment fidelity" "diamond norm" readout POVM measurement noise computational basis effects quantum measurement coherences
"POVM" "diamond distance" detector error readout 'projective' average-case measurement distance square root average fidelity
"Measurement Uncertainty for Finite Quantum Observables" calibration metric distance bounds deviations eigenstate tests entanglement
"continuity" "Schlingemann" "Stinespring" published tradeoff 2008 DOI
Schwonnek Reeb Werner entangled reference error "calibration" inequality total variation projection quantum measurement approximate 2026
"entangled reference error" "diamond" "POVM" Schwonnek calibration inequality finite
"assignment fidelity" coherent measurement error "worst case" distance device readout projective measurement 2026 arxiv
testing projective quantum measurements average failure on eigenstates calibration diamond distance bound sharp PVM entangled ancillary tests imperfect detector error
PVM "diamond norm" "POVM" measurement certification sample complexity quantum hypothesis measurement verification 2025 2026
~~~
