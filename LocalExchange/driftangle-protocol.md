# 74M · How much can a change of setting imitate two occupied branches?

1 January 2027 UTC · [Source 7f8a0ec6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7f8a0ec66050a03a81cd51e9282e04d6fc06ed03) · [Plan](../RESEARCH_PLAN.md)

## Prior work and narrow claim

[74L](zeroreturn.md) needs a common passive analyzer and a definite relative phase operation. Replace those equalities by uniform angular tolerances for each hidden preparation. Ask for the best possible guarantee from the two means, when a separately calibrated effect gives such a tolerance, and whether **all** the separate, averaged state and effect measurements plus a return fringe can fail to establish sharing. The randomized intervention must not select different hidden records.

* [Ericsson, Eqs. (2)–(3), p. 1](https://arxiv.org/pdf/quant-ph/0508133#page=1), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/44/L01), and the [binary characterization already cited](zeroreturn-protocol.md) give the statistical angle and contraction under measurement. [Heinosaari, Miyadera & Tukiainen, Prop. 1, Eq. (14)](https://arxiv.org/pdf/1610.07319#page=8), [Quantum Inf. Process.](https://doi.org/10.1007/s11128-017-1541-y), bound the measured overlap by a product of input and programming fidelities. That is an established alternative if an independently prepared program is the only setting information. We allow distinct effects with a measured maximum response change, with no program model.
* [Lundeen et al., Eq. (1) and following paragraph](https://arxiv.org/pdf/0807.2444#page=1), [Nature Physics](https://doi.org/10.1038/nphys1133), give the dual state and detector tomography. [Jackson & van Enk, §III.E](https://arxiv.org/pdf/1508.05633#page=5), [PRA](https://doi.org/10.1103/PhysRevA.92.042312), explicitly treat common noise and causal correlation of preparations and measurements. [McCormick et al., §I.A and experiment](https://arxiv.org/pdf/1701.06498#page=4), [PRA](https://doi.org/10.1103/PhysRevA.95.042329), and [Feldman et al., pp. 2–3](https://arxiv.org/pdf/1802.02526#page=2), preprint version inspected, test loops for such correlations. These are direct precedents for the danger. We ask about a specific false fringe, including all independent binary probe means, and the tightness of a split-frequency correction.
* Literature screen covered the angle, preparation and measurement correlations, causal delayed choice, later demonstrations and related discrimination bounds. Selected texts and index entries, no exhaustive citation graph or priority claim.

## Comparison set before computation

At the turn, retain the 74L launch and the unit-vector extension for loss. Allow a ray angle error in the nominal opposite-tag state and a change of the binary measurement angle bounded uniformly over all probe rays. Test whether the sum of these changes reduces the overlap floor sharply. Attempt to attain the result with physical projective readouts, both signs of the contrast and mixtures, including zero tolerance, one arm, silence and vacuous bounds. Use held-out random complex vectors, general effects, and numerical angular optimization without the bound driving the search. Falsify any universal inequality for a valid violation above $10^{-8}$. Check saturation to $10^{-6}$.

Reconstruct fixed effects with three axes plus the real and imaginary superpositions of each pair. Break the fixed-effect premise using a latent two-valued preparation and correlated passive reset. Compare all nine probe means separately, return at 257 relative phases and both mean state matrices. Require equality to $10^{-10}$ for the exact counterexample. Probe means cover the ordinary one-excitation binary record and classical mean intensities, not higher moments of per-shot analog measurements.

Use [74L's archived numerical design](zeroreturn-data.csv) as a reference, $h=.20$, 70/30 at duration 8. Sole prospective test of a fraction above .75, zero and opposite settings, total angle budget .03 radians fixed independently, absolute mean bias .001. Use $2^{20}$ independent launches per setting and the same two one-sided .00025 Hoeffding tails. Compare 20,000 synthetic experiments, a boundary null, a smaller sample, overbudget and uncalibrated controls. Seed 74013. All other scans illustrative. Establish which calibrations would be needed to trust this premise. No discrimination between quantum and classical passive optics assumed.

## Search log

~~~text
distance between POVMs angle binary classical fidelity worst case state single measurement discrimination channel Bures angle unitary triangle inequality
quantum measurement fidelity minimal classical Bhattacharyya coefficient POVMs measurement distance arxiv bistochastic
"prepare-and-measure" "measurement dependence" fidelity overlap correlated errors SPAM calibration false witnesses quantum phases
tomography correlated errors shared randomness devices measurements calibration hidden subensembles errors arxiv detector memory drift
two states overlap binary measurement calibration angle misalignment robust dimension witness prepare measure information leakage upper bound
interferometric distinguishability unbalanced losses intensity angle distinguish coherence common measurement leakage phases unambiguous paths bound
"imprecise measurements" steering misalignment fidelity known projectors measurement flaw operational errors self test
"Fidelity" "observables" "Bhattacharyya" Tukiainen Heinosaari programming measurements arxiv
fidelity quantum measurements POVMs lower bound classical fidelity of probability distributions minimization over input states channel measurement programming
"measurement imprecision" "prepare-and-measure" robust quantum witnesses calibrated overlap arxiv
"correlated errors" SPAM tomography latent variables state measurement Jackson van Enk subsequent arxiv measurement calibration
"operational distance" quantum measurements binary POVM effect supremum difference norm measurement tomography
"projective measurements" distance angle between POVMs classical fidelity quantum distance arxiv
two outcome discrimination pure states arbitrary settings fidelity overlap calibrated measurement error triangle inequality "measurement" side channel
"Measurement" Wootters statistical distance statistical distinguishability angles quantum states arxiv
"prepare-and-measure" "Van Himbeeck" correlated measurement devices untrusted fidelity bound energy correlations subsequent experimental
"correlated" SPAM tomography "cannot" detect all correlations van Enk Jackson self-consistent source measurement errors hidden data
classical simulation interferometer phase single arm measurement dependence setting leakage calibrate hidden interference quantum superposition "coherence" transmission detection temporal correlations
"prepare and measure" "shared randomness" coherence measurement certification classical simulation interference one photon path correlated devices
"measurement fidelity" "programming" multimeter observables Bhattacharyya coefficients channel arxiv
"misalignment" measurements imperfect settings preparation entanglement witness tomographic systematic errors accuracy PRL systematic errors
"phase" "delayed choice" interferometer simulation classical hidden variables measurement dependence causal Chaves controlled randomness experimental
"Bures angle" triangle inequality Fuchs van de Graaf fidelity angle purification arxiv definition contractive
"measurements" "statistical distance" POVM uncertainty error angle Wootters probability fidelity arxiv uncertainty Landau Pollak
angle leakage "side channels" coherent state fidelity product bound distinguishable state leakage influence arxiv source flaws
"SPAM" "correlations" tomography false negative shared classical calibration devices correlation null self consistent tests detection arxiv 2025
"prepare and measure" state overlap side channels tests classical models reproducible interference correlated state measurement detector measurements
angle measurement device difference "Bhattacharyya" between probability distributions POVM distance operational norm comparison quantum measurements arxiv fidelity arccos
"Detecting false correlations" "Bell" doi McCormick published
tomography of detectors reconstruction POVM coherent probe states polarization qutrit 9 preparations tomography measurement arxiv detector tomography operational operator norm projectors angles two settings
"Limitations on post-processing" "programming" quantum observables follow up fidelity detectors measurements distinguishability measurement angle
correlated errors state measurement distinguish classical mixture Mach-Zehnder interference fake fringes calibration single particle one arm shared randomness detector phase response
"Tomography of quantum detectors" Lundeen et al equations linear inversion probe states arxiv
"partial" "polarization" POVM quantum detector tomography reconstruct four measurements phase detectors polarization qutrit arxiv linear
~~~
