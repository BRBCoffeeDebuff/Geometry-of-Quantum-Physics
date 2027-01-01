# 73F · Can two measured frequencies replace a bound on the number of unresolved output states?

1 January 2027 UTC · [Source fdcd201b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fdcd201b96d0d79894612a8f4b025362efa418e0) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim and screen

Keep [73E's independent receiver and unitary](blankspace.md). Replace the successful projection with any local detector effect E on the full discarded output. Seek a sharp lower bound on joint acceptance and Bell return under a fresh fixed replacement state, using only the acceptance probability p and the occupation a of that same pure state measured on independent copies before the detector. No rank or spectrum of E is supplied. Check whether knowing just the detector efficiency on one test state suffices. Make any use of a separate output calibration explicit.

* [73E's no-hiding, dimension and dephasing precedents](blankspace-protocol.md) already give the overlap witnesses, including [Terhal–Horodecki, Lemma 1](https://arxiv.org/pdf/quant-ph/9911117#page=2). [Operational benchmarking, Theorems 1–2](https://arxiv.org/pdf/1907.02521#page=2), [npj QI](https://doi.org/10.1038/s41534-021-00444-9), quantifies the resource independently of the present implementation. Our inference relies on a closed-unitary model with complete accounting of output degrees of freedom.
* [Bosyk et al., Theorems 1–2](https://arxiv.org/pdf/1406.3537#page=3), [PRA](https://doi.org/10.1103/PhysRevA.90.052114), develop geometric uncertainty bounds for measurement probabilities. Compare [min-entropy and masking](https://doi.org/10.1103/PhysRevA.103.042421), and the [matrix purity experiment](trainpurity.md). Treat the projection inequalities as elementary. The question is their sharp operational consequence given only these two particular rates.
* [Temporal-mode tomography, measurement operator reconstruction and Fig. 4](https://arxiv.org/pdf/1702.03336#page=4), [PRA](https://doi.org/10.1103/PhysRevA.96.063817), illustrates how a detector can accept more than a single mode. This neither certifies the full outgoing space nor supplies lossless replacement. Compare [recent mode-selective memory work](https://www.nature.com/articles/s44460-026-00073-9). Access includes abstract and snippet coverage only for some results. No assertion of novelty.

## Predeclared comparison

Use a two-dimensional signal, a reference maximally entangled with it on held-out trials, arbitrary local instrument on the outgoing probe followed by discarding it, and the adjoint with a fresh copy of one calibrated pure mode. Include a balanced mixed receiver, noncommuting G and E, at least one finite model attaining the candidate bound at prescribed p and a, and a hidden output erroneously excluded from a mode test. Try a countably infinite tail of accepted modes. Compare using detector efficiency on the reference state in place of actual occupation. Compare two local instruments with the same effect. Test if an irreversible record follows.

For a quantitative design fix $a=.90,p=.93$, calibration bias .002 in each rate, .003 in the final joint return. Use one-sided exact binomial limits with .001 total allocation equally divided across the three arms. Compare to an accepted channel that breaks entanglement. Independently test a detached record of the input label. Reject complete reversal if even the joint return upper limit falls below the implied lower bound. Distinguish conclusions from a memory benchmark measured directly. Seed 73006, 5,000 then 100,000 launches per arm, five standard errors plus .0001. Use $10^{-9}$ matrix tolerance. Compare direct propagation on a purification with a channel calculation, grid over a and p and random controls. Record errors and measurement overhead, including unrecovered modes.

## Search log

~~~text
site:arxiv.org conditional quantum memory benchmark noisy effect POVM success probability accepted output purity entanglement breaking channel hidden modes Schmidt rank
site:arxiv.org "no-hiding" approximate bound mixed environment marginal purity conditional complementary output recoverability operator norm fidelity unitary channel measurement
site:arxiv.org "Schmidt-number" "purity" witness entanglement channel benchmark conditional purities reduction map k positive Bell witness squared
site:arxiv.org optical memory efficiency bound postselection entanglement breaking heralding fidelity finite detector efficiency multimode noise spectral purity blank POVM
site:arxiv.org single photon modal purity heralding filter overlap measurements swap entanglement spectral modes bucket detector Hong Ou Mandel entanglement witness stored memory
site:arxiv.org quantum instrument induced map successful branch postselection Landauer dephasing purification forgotten subsystem fidelity phase recovery noisy detector effect
site:arxiv.org "entanglement breaking" rank channel success probability output purity quantum teleportation erasure Schmidt number maximum singlet fraction Werner
site:arxiv.org complementary channel "purity" environment dimension rank approximate decoupling no hiding Kraus projection reversible measurement entanglement fidelity postselection
site:arxiv.org unambiguous filtering quantum measuring disturbance POVM effect entanglement recovery Petz dual state square root retrodiction projection success
site:arxiv.org detector mode selective quantum optics positive operator mode overlap calibration attenuation no click multimode single photon detection orthogonal modes purity
site:arxiv.org entanglement of quantum memory heralded efficiency known mode overlap triangle inequality angular fidelity trace dimension certification ancilla projection
site:arxiv.org operator norm product Landau Pollak inequality effect two povms angle arccos square root projection mixed state generalized Bosyk
site:arxiv.org "Landau-Pollak" quantum effects arbitrary POVMs two operators lower bound operator norm sum projections positive effects Buzano angle
site:arxiv.org reverse fidelity overlap triangle "purified distance" pure reference squared fidelity quantum channels coherence Hellinger triangle Bures angle
site:arxiv.org "Schmidt number" "postselection" "purity" Schmidt number witness low rank reference state heralded device independent certification quantum memory 2026
site:arxiv.org optical detector POVM reconstruction efficiency calibration "modal purity" quantum pulse gate detector tomography mode selectivity
site:arxiv.org "catalytic quantum randomness" "min-entropy" masking dephasing dimension arbitrary state tradeoff Boes Lie Jeong catalytic entropy non-degenerate
site:arxiv.org "min-entropy" randomness utilization dephasing classical output quantum memory dimension fidelity lower bound Schmidt rank no hiding
site:arxiv.org "no-hiding" conditional heralded measurement operator density POVM impure output thermal joint inverse certification broadcast duality complementarity 2026
site:arxiv.org "Kraus" "complementary channel" operator norm entropy output eigenvalue entanglement breaking environment pure subchannel
site:arxiv.org "quantum memory" "benchmark" heralded efficiency transmission memory fidelity witness loss calibrated spin storage device independent 2025 2026
"mode-selective" detector tomography detector POVM single photon detection temporal modes purity quantum pulse gate spectral measurement Brecht Ansari eigenmode
"quantum memory" "mode selectivity" benchmark fidelity Schmidt number entanglement storage unknown fidelity retrieval control unitary spectral mismatch
site:arxiv.org optimal symmetric transition "efficiency" "mode-selective" photon subtraction spectral unselective quantum pulse gate detector POVM purity
site:arxiv.org "entanglement" "subchannel" complementary channel approximate pure environment conditional detection operator norm recovery bound vacuum environment pure
site:arxiv.org "postselection" heralded amplification probabilistic detector no-click benchmark dimension channel witness entanglement unitary noisy filter
site:arxiv.org "retrodiction" "POVM" past state Lüders success pure state channel conditional acceptance quantum operations update reference detector effect
site:arxiv.org "mode purity" detector quantum memory incoming heralded thermal record mixed environment occupancy bound average gate fidelity entanglement pure reference mode output
~~~
