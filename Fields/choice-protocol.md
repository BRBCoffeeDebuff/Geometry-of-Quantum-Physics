# 26N · What kind of record can a reversal exclude?

28 December 2026 UTC · Starting point [5fba432](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5fba432e791e7c0d25a79da0a7a1bbee0a089bab) · [Energy calibration](energy.md) · [Previous amplifier](../TemporalPaths/record.md)

**Question for screening.** Send a single resonant excitation into competing receivers. An intermediate readout, if selected, has several possible labels including missed storage. In an alternative experiment attempt to recover the relative phase of two input paths. What is the largest unconditional phase contrast permitted if the intermediate record was already classical, allowing arbitrary quantum information to survive within every record label? Look for a bound usable with partial calibration and for an example beyond a single two-path calibration.

## Precedents and limits

* [Chou et al., Nature (2005)](https://doi.org/10.1038/nature04353) on remote excitation storage and [Choi et al., Nature (2008)](https://doi.org/10.1038/nature06670), [Eq. 1, Fig. 1d](https://arxiv.org/pdf/0712.3571), give the storage and interference precedent. The latter estimates coherence and concurrence from occupations and interference visibility. We compare two counterfactual readout choices, with all failures counted. [Baumann, Entropy (2023), §II A–B](https://arxiv.org/pdf/2308.08260) explains the classical channel and effective collapse in a friend experiment. [Miatto et al., PRA (2015), p. 2](https://arxiv.org/pdf/1502.07030) use the trace norm of a cross term to optimize erasure with partial access to the environment. The distinction between accessible and lost records is prior.
* [Liu et al., PRA 79, 052108 (2009), Theorem 1, Eq. 14](https://arxiv.org/pdf/0712.3653) characterize compatibility in a two-output Mach–Zehnder test. [Kiukas, McNulty and Pellonpää, PRA 105, 012205 (2022), Prop. 1, Eq. 1](https://arxiv.org/pdf/2011.07239) bound the coherence of one measurement by the Hellinger affinity of another. That gives the single pair of path probes benchmark. [McNulty, Townsend and Kiukas, preprint 2607.21169, Thm. 2](https://arxiv.org/pdf/2607.21169) treat incoherent measurements and a specified decoherence matrix via positive matrix decompositions.
* [Pellonpää, J. Phys. A (2014), Theorem 1](https://arxiv.org/pdf/1308.3154) gives postprocessing for any observable compatible with a rank-one observable. [Pellonpää, Designolle and Uola, J. Phys. A (2023), abstract and qubit dilation before Prop. 1](https://arxiv.org/pdf/2208.13588) characterize compatibility by block-diagonal effects in a minimal dilation. This already implies the optimization to be used here. Treat the trace norm argument, the two-output result, the perfectly resolved rank-one limit and its physical interpretation as prior. The useful question is the smallest calibration that still gives a sharp operational test with unequal numbers of receiver outcomes and unobserved internal states.

Screened earlier results and follow-on references by title, authors, compatibility, erasure, trace distance and known special cases. Some records available only by abstract or indexed excerpt. The exact partial-calibration prescription below was not identified in this search. No priority claim.

## Planned comparison

1. Assume the same input qubit on all runs with no side channel carrying its preparation, randomized later choice, and phase-stable preparation. Test whether one label from a calibrated intermediate measurement can always exist as an ordinary classical outcome of a quantum instrument before the choice. Allow arbitrary subsequent processing conditioned on that label. Compare to reversible resonant storage, intentional dephasing and an inaccessible environment copying the label. Retain the outcome for failed storage and permit it to preserve full phase information. Explain the weaker hidden-variable statements this cannot test.
2. Measure recovery by the difference in **unconditional** probability of a fixed yes result on opposite $X$ inputs. Calibrate intermediate labels with opposite $Z$ and $Y$ preparations. Optimize the yes difference over compatible later binary measurements. Compare the single $Z$ calibration to both calibrations. Try reducing the latter to total captured probability on the maximally mixed preparation and a sum of rates on inputs antipodal to the intended receiver directions. Test a binary analyzer first and three symmetric directions in the $YZ$ plane second. Check bypass, zero transfer, imperfect resolution, shared auxiliary phase and mislabeled receivers.
3. Use mode exchange with no drive in the single-excitation sector. Split the input into a bypass and a stored component with probability $s$. The active effects have equal weight and Bloch length $r$. Primary $s=0.9,r=0.96$, reversible calibrated retrieval, final efficiency 0.80 and independent false positive probability 0.01. Holdouts $s=0,0.5,1$, $r=0,0.6,1$, five directions, unequal angles and a final unread copy. No adjustable visibility fit. Compare a matrix exponential against its isometry and an eigenvalue optimum against explicit compatible subeffects. Verify conservation, probability and bounds to $10^{-11}$. Check the single-axis benchmark by separate angular refinement.
4. Use the three-direction coarse test as the sole confirmatory design. Use six independent proportions from the active fraction on a fair $Z$ mixture, three assigned antipodal receiver rates and the two recovery rates. Use a simultaneous 99% Hoeffding band, independent bias limit 0.002 per rate, seed 261400 and 100,000 launches per setting. Reject only when the lower bound on the fixed recovery contrast exceeds the conservative classical-record ceiling. Report a sufficient sample size and the weakest claim this rules out. The binary case, exact calibrations, broken models and other settings remain numerical checks. No experiment has been performed.

## Queries

28 December 2026 UTC · web except scholarly searches m1716–17, m1731–34, m1747–49 and m1760–63. Retain empty matches.

~~~text
m1701  site:arxiv.org measurement problem single photon two atoms absorption superposition entangled reversal quantum eraser distinguish collapse detector irreversibility records
m1702  site:arxiv.org test objective collapse single excitation superposition two memories optical mechanical entanglement measure single photon storage recombination readout visibility imperfect capture
m1703  single photon entanglement two memories quantum storage retrieval vacuum coherence detector efficiencies visibility D1 D2 heralded Los Alamos Chou concurrence
m1704  site:arxiv.org left right photon storage one photon entanglement concurrence interference visibilities probabilities zero one two Chou ensemble excitation
m1705  site:arxiv.org recovery of coherence two atomic ensembles single photon retrieval superconducting nodes microwave photon entanglement split swapped capture phase re-emission entanglement
m1706  site:arxiv.org detector readout reversal evidence collapse quantum erasure Wigner friend perfect measurement undone distinguishing coherent/incoherent measurement Deutsch
m1707  site:arxiv.org testing collapse energy conserving single photon two detectors unitary reversal dephasing beable which-path observation quantum instruments
m1708  site:arxiv.org objective measurement collapse Wigner friend coherent reversal visibility erasure bounds detector records no postselection failure probabilities
m1709  site:arxiv.org quantum eraser incomplete which-way measurement fidelity decoherence Englert inequalities conditional visibility imperfect quantum memory records
m1710  single photon interferometer barrier environment distinguishability recovered coherence optimal erasure Englert fidelity states environment subnormalized coherences
m1711  site:arxiv.org complementary channel erasure coherence off diagonal trace norm fidelity environment wave particle which way path detector Uhlmann probability
m1712  site:arxiv.org recoverability coherence subsystem controlled quantum erasure environment trace norm fidelity conditional detector inaccessible memory
m1713  site:arxiv.org which way path knowledge imperfect interferometer loss complementarity limits Englert Greenberger Yasin visibility efficiency misalignment bounds
m1714  site:arxiv.org stored photon interferometric retrieval memory two cavities deterministic entanglement capture transfer energy single photon partial swap single excitation coherence cavity reservoirs
m1715  site:arxiv.org photon number conservation energy absorption recoil double click photon detectors two atoms single photons records absorbers irreversible entanglement measurement excitation exchange
m1716  Wigner friend measurement reversal interference visibility collapse device physics single excitation state which-path eraser experimental
m1717  recovered coherence which way information fidelity inaccessible environment trace norm quantum erasure complementarity single excitation atom memories
m1718  site:arxiv.org interferometric duality Bhattacharyya coefficient fringe visibility which path detector classical fidelity Greenberger
m1719  site:arxiv.org "Bhattacharyya" which path visibility path distinguishability interference two path leakage information interferometer complementarity maximum
m1720  site:arxiv.org "joint measurability" POVM fringe contrast which way interference path observable complementarity visibility Busch interferometer unsharp arbitrary
m1721  site:arxiv.org fringe visibility "classical fidelity" interferometer path distinguishability conditional measured fidelity distributions multiport wave particle
m1722  jointly measurable rank one POVM effect postprocessing sequential measurement joint measurability unsharp qubit path interference coherence information linear program
m1723  site:arxiv.org quantum instrument sequential measurement compatibility information disturbance matrix element maximal coherence compatible POVM diagonal off diagonal visibility
m1724  site:arxiv.org visibility quantum measurement detector sequential POVM which way "fidelity" two path coherence disturbance probability distribution
m1725  site:arxiv.org detecting decoherence measurement collapse classical record interference revival measurement erasure quantum Darwinism complementarity stable record distinguishability partial dephasing
m1726  site:arxiv.org quantum foundation interference witness macroscopic realism no signaling in time clumsiness loophole arbitrary intermediate measurement memory calibrated disturbance classical record
m1727  site:arxiv.org measurement device entanglement breaking channel classical benchmark qubit complementarity witness process coherent transfer loss quantum memory average fidelity phase tests
m1728  site:arxiv.org energy-preserving operations information disturbance which path entanglement two path quantum storage network heralded interference losses hidden degrees of freedom state quantum erasure
m1729  site:arxiv.org fidelity visibility "which-way" multibeam distinguishability Englert path guessing upper bound incomplete quantum control environment conditional path
m1730  site:arxiv.org finite block quantum mechanics coherence witness partial decoherence channel compatible measurements rank one informationally complete postprocessing robustness incompatibility erasure visibility
m1731  joint measurability POVM which path visibility two observables maximum interferometric contrast classical fidelity unbiased
m1732  measurement disturbance inequality off-diagonal matrix elements in POVM joint measurement coherence rank probability minimum classical fidelity post processing
m1733  entanglement breaking channel detection qubit complementarity quantum memory storage visibility basis fidelities classical record
m1734  testing definite outcome interference Wigner friend destruction which path dephasing records compatibility optimal quantum eraser visibility tolerance
m1735  site:arxiv.org qubit "least disturbing" measurements instruments "trace distance" distinguishability fixed POVM sqrt post processing optimal disturbance channel
m1736  site:arxiv.org compatibility POVM channel "least disturbing" observable Naimark dilation sequential instrument Lüders maximally informative any compatible measurement Heinosaari Miyadera
m1737  site:arxiv.org "coherence" "joint measurability" "Hellinger" measurements compatibility incoherent observable coherence pattern Pellonpaa
m1738  site:arxiv.org rank-1 observables joint measurement post-processing Pellonpaa Naimark rank one observables
m1739  site:arxiv.org sequential measurement state discrimination trace norm square root instrument POVM distinguishability arbitrary measurement post-measurement discrimination
m1740  site:arxiv.org qubit joint measurability arbitrary POVMs Naimark dilation numerical range convex support function tight incompatibility robustness coherence trace norm
m1741  site:arxiv.org "which path" visibility generalized measurements joint measurability off-diagonal elements rank one POVMs qubit discrimination measurement
m1742  site:arxiv.org "quantumness" "least disturbing" observable trace norm orthogonal states distinguishability after intermediate measurement discrimination binary qubit
m1743  site:arxiv.org maximum trace distance after measurement prescribed POVM operator norm postmeasurements least disturbing observable Lüders operation Helstrom
m1744  site:arxiv.org compatibility coherence Hellinger distance single qubit POVM phase information interference arbitrary rank POVM Pellonpaa details 2026
m1745  site:arxiv.org trine POVM "joint measurability" orthogonal qubit observable compatible measurement noise robustness noisy trine qubit incompatibility plane
m1746  site:arxiv.org maximum visibility which path incomplete knowledge detector statistics joint measurability trace distance quantum record phase erasure wrong basis witness
m1747  joint measurability two POVM trine and binary qubit observable orthogonal compatibility strength Hellinger visibility
m1748  optimal disturbance fixed POVM measurement channel trace distance two qubit states sequential discrimination maximum compatibility Lüders instrument
m1749  simultaneous measurement visibility qubit payoff operator norm compatibility witness arbitrary outcome measurement trace norm fixed marginals
m1750  "trine" "compatibility" σz "joint measurability" qubit noisy three outcome POVM mutually unbiased observables Naimark dilation interference
m1751  "trine" "Hellinger" jointly measurable qubit compatibility rank one which path orthogonal projection circle arbitrary number phase covariant
m1752  site:arxiv.org "joint measurability" "trine" noisy equatorial POVM "binary" perpendicular unbiased spin qubit two mutually unbiased measurements
m1753  site:arxiv.org "quantum instruments" "coherence" "interference" recovery three outcome quantum detector first POVM computational basis complementarity optimal visibility planar Bloch
m1754  site:arxiv.org "visibility" "trine" interferometer "joint measurement" path distinguishability compatibility multipath three outcomes rank one detector
m1755  site:arxiv.org joint measurability compatibility support function two POVMs fixed first arbitrary number outputs second dichotomic qubit trace norm SDP Lüders instrument bound state discrimination
m1756  site:arxiv.org coherence incompatibility fidelity visibility Hellinger arbitrary POVM quantum erasure inferring off-diagonal measurement calibration unobserved error classical record
m1757  site:arxiv.org "joint measurability" noisy phase observable qubit number observable approximate compatibility phase spin path distinguishability qubit continuous measurements
m1758  site:arxiv.org two POVMs "trine" "joint measurability" noisy projective qubit unbiased phase number incompatibility robustness circle
m1759  site:arxiv.org visibility quantum interference detector which way complementarity number and phase mutually unbiased measurement qubit joint measurement continuous POVM arbitrary outcomes recovery
m1760  loss tolerant joint measurability witness incompatible measurements ternary trine qubit antistates measurement incompatibility exclusions discrimination optimal visibility
m1761  quantum memory classical record verification joint measurement support qubit trine interference exclusion witness imperfect readout
m1762  trine joint measurability binary observable mutual unbiased qubit phase number compatibility optimal inconclusive disturbance
m1763  quantum measurement compatibility complementarity multioutcome POVM binary qubit optimal bias sequential trace norm state discrimination
~~~
