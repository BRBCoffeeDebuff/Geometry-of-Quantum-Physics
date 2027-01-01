# 74N · Can an exact pair of finite-time deposits reveal the remote basis?

1 January 2027 UTC · [Source 56ff83cf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/56ff83cf3ca0825e19f1bbf482d1e5da321c8fbe) · [Plan](../RESEARCH_PLAN.md)

## Originality checkpoint

Test a **proposed extension** of [Note 12](../PhaseRouting/README.md) to a fixed local receiver on one half of a maximally entangled pair. For every complete remote tag give the conditional local pure ray its ordinary two gains, with the full direct rotor record. A change of the remote basis gives the same reduced state but a different pair of antipodal inputs. Ask whether the two unconditional laws of the exact normalized analog deposits are mutually singular for a fixed reference basis and almost every other gain, at every positive finite sweep time. Also require a useful coarse test with both gains strictly interior. A contradiction would exclude this extension. The local model by itself contains no remote choices.

* [Simon, Bužek and Gisin, Eqs. (3)–(4)](https://arxiv.org/pdf/quant-ph/0102125#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.87.170405), require independence of the decomposition for mixtures and subsequent dynamics under their quantum measurement assumptions. [Cavendish, Thm. 1, p. 4](https://arxiv.org/pdf/2610.22823#page=4), preprint inspected, makes explicit the extra qubit composition and marginal postulates in a converse for measurement laws. [26T](../Fields/steering-proof.md), [26V](../Fields/axes-proof.md), [63T](erasetag.md) and the [earlier remote timing failure](../PhaseRouting/FollowUp/experiments.md#unconditional-remote-audit) already use this principle. Steering and the general nonlinear measurement obstruction are established ideas. No derivation from no-signalling alone is intended.
* [Mityagin, Prop. 0](https://arxiv.org/pdf/1512.07276#page=1), [Math. Notes](https://doi.org/10.1134/S0001434620030189), gives the measure-zero theorem used in [15](../PhaseRouting/FollowUp/audit.md#discreteness-stopping-and-rescaling). The inverse function theorem plus this result can turn a nonzero analytic Jacobian into a statement about almost all gain pairs. [Beauchard, Coron & Rouchon](https://doi.org/10.1007/s00220-010-1008-9) address continuous ensembles of detuned Bloch systems and controllability, a neighboring problem. Here the pulse stays fixed. We need a rank result for the **populations**, even at special durations, rather than control of the state as a function of detuning.
* Screened nonlinear receivers, remote preparation and subsequent work, analytic pulse response, identification of detunings, measure theory and three-mode controls. Selected accessible texts and index records only. No priority claim. [13](../PhaseRouting/FollowUp/deposits.md) certifies some fixed-gain fractions and provides an integer propagator. It does not compare these unconditional basis choices.

## Freeze the comparison

1. Use the original equal-link sweep, uniform hidden share independent of the tag, duration fixed in frequency units, known incident action, two simultaneous rotor readings. Use all tags and all launches. Test the Jacobian, any exact rank loss from special durations and vanishing coupling, p swapped with 1−p, equality of two scores, the infinite-duration limit and finite resolution. Account separately for preparation equivalence, tag weights and blanks. Compare ordinary local quantum effects on the same pair and a classical programmed oscillator requiring a real gain input.
2. Sole prospective contrast, duration 32, remote bases indexed by .70 and .02. Event both recorded fractions at least .20. Seek an integer interval certificate with either fraction in error by at most .01, aiming for a gap exceeding .15. Use the old scalar enclosure with a variable gain. If this fails preserve the result. Verify with independent direct complex evolution on 256, 512 and 1024 midpoint grids. Check port permutation, passive normalization and timestep refinement (population tolerance $10^{-7}$). Compare to the midpoint archived at .70. Held-out examples at .50 and .17, durations 8 and 128. Illustrate resolution with distances to a reference curve. Numerical rank and finite meshes cannot prove singularity.
3. Allow at most .02 arbitrary corrupted launches per setting including remote misses, local misses and timing failures combined. For 2,048 independent launches per setting, test the conditional extension against the calibrated lower difference using a one-sided .001 Hoeffding tail. Include missed and delayed trials in the record. Check 20,000 synthetic trials with a boundary model and equal means, seed 74014. No timing prediction assumed. Additional scores descriptive. Any apparent remote dependence must first be treated as a failure of the proposed extension, instrumentation or setting independence.

## Search log

~~~text
no signaling derivation Born rule steering pure states mixture no signaling outcome calibration POVM Hughston Jozsa Wootters original paper
"Born rule" "no-signalling" qubit steering remote preparation entangled pairs calibration projection remote bases derivation arxiv
Born rule from causality qubit unitary mixtures no signaling assumptions arbitrary measurements outcome probability no faster than light Han Zhu Fiorentino
"no-signaling" forces quantum measurement POVM no communication qubit affine effect derivation nonlinear measurements arxiv
quantum measurement "no-signaling" generalized Born rule steering arbitrary probability measure linearity nonlinear operations Simon Buzek Gisin preparation mixtures
signaling via ensemble decomposition nonlinear quantum measurement fractions energy density gravity Page Geilker collapse remote steering statistical mixtures
"single photon" steering anticorrelation energy distribution split local detector record remote preparation basis detection time no signaling nonlinear quantum mechanics
steering density matrices path superpositions decoherence classical gravitational field cat states which arm superluminal signalling measurement probabilities
"no signalling" "steering" Born rule nonlinear detectors path intensity probability remote preparation collapse mixture affine quantum systems detectors arxiv
"probability assignment" "relativistic causality" no signaling stronger than no-signaling qubits Born derivation criticism arxiv
"single particle" "nonlinear" no signalling probabilities detectors mixtures interferometer steering ensembles signalling modified born rule
"no signalling" "measurement" Born rule qubits envariance averaged remote settings non context Saunders Han HJW
"no-signalling" "steering" detector probability nonlinear event local records timestamp no signalling flux nonlinear detectors singlet path dependence arxiv
"remote" "nonlinear" measurements signaling via ensemble decomposition quantum qubit local measurement Jones Hughston Jozsa Wootters mixtures Gisin
hidden measurement Born selector model classical detector oscillator absorption routing action "geometry" Kadri finite time no signalling
"nonlinear" photodetection no-signalling semiclassical detectors distinguish ensembles polarization steering entangled photon non-linear polarization analyzer no faster signaling
"no-signaling" "measurement postulates" quantum theory deriving Born rule POVM mixed states trace equivalence operational assumptions Masanes critiques
"On the relationship between the POVM framework" "no-signaling hypothesis" arxiv measurement
"signaling" "mutually singular" qubit hidden variable non linear stochastic measurement steering perfectly distinguishable pure ensembles nonlinear local signalling detector
"ensemble controllability" detuned two-level systems analytic dependence reachable states Chambrion Beauchard Bloch large detuning no exact inversion compact pulse
"ensemble control" "analytic" detuning finite duration endpoint maps two-level spins entire pulse parameter controls scattering compact support coupled equations NMR
"parameter identifiability" three level lambda transition probabilities two unknown detunings independent response Jacobian Hamiltonian finite pulse Hamiltonian tomography
"rank" "detunings" simultaneous estimation multiple detunings population measurements three level V atom quantum fisher information pulse
"no signaling" Gisin "measurements" ensemble independence nonlinear measurement qubits probabilities Hughston Jozsa Wootters ensembles arxiv
parameterized curve rank analytic image null set real analytic Jacobian measure zero area formula mutual singularity conditional distributions coarea theorem arxiv
"discriminating" pure state decompositions same density matrix superluminal communication perfect distinguishability single copy nonlinear Gisin cloning photon polarization
adiabatic passage three-level two detunings pulse shape high frequency response endpoint derivatives Fourier asymptotics scattering finite duration probability analytic final population
Mityagin "The Zero Set of a Real Analytic Function" mathematical notes publication DOI
"universal" "no signaling" "POVM" quantum measurement no-signalling qubits Kent Galley steering derivative bounds Markov preparation pure decomposition
remote state preparation HJW theorem statistical mixtures support same reduced density matrix Hughston Jozsa Wootters doi
"ensemble" nonlinear measurement distinguishes same mixed state a single shot signaling preparation contextuality preparation mixtures no signaling charge detectors path
dimension rank objective identification quantum control multilevel pulse shaped detuning frequency transition "probabilities" local identifiability atomic populations Jacobian
"no-signalling" measurement Born "basis" detector thresholds classical fields double clicks linear local polarization splitting probability detectors nonlinear physical finite time
~~~
