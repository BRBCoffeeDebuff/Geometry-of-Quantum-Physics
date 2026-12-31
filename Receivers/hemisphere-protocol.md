# 32F · All analyzer orientations and one unit

28 December 2026 UTC · [Source 9797263](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9797263217d5a2851638f52bd698a3ddc87bb64f)

Can a classical pulse that pays one unit in one pad at the minimum mean transfer reproduce the full angular law of a pure qubit? Does interpreting the hidden vector as real incident optical energy impose an independently checkable restriction? Use a uniformly random analyzer direction independent of the wave and full capture. The optimal value of a quarter in [32E](axes-proof.md) is prior.

## Overlap established before deriving

* [Kochen and Specker, J. Math. Mech. 17 (1967), 59–87](https://doi.org/10.1512/iumj.1968.17.17004), via [Leifer, Quanta 3 (2014), Example 4.6, Eqs. (29)–(33) and Appendix B](https://arxiv.org/pdf/1409.1570) and [Montina, Eq. (10)](https://arxiv.org/pdf/1206.2961), already use the nearest hemisphere and a cosine density for pure qubits. Treat that exact angular model as established. A hidden direction is not automatically the polarization of a physical incident wave. [Aaronson et al.](https://arxiv.org/pdf/1303.2834), introduction and qubit example, discuss symmetry and the limitations of extension to larger dimension.
* [Rubin, Inversion and characterization of the hemispherical transform](https://cris.huji.ac.il/en/publications/inversion-and-characterization-of-the-hemispherical-transform/), abstract on finite Borel measures, and [Gautier and Le Pennec, Proposition 5, P1.1–2 and §3](https://arxiv.org/pdf/1106.3503), on the odd part in binary choice, give the applicable inversion theory. The cosine ensemble and recovery from its odd part are no basis for a priority claim. Check the finite-measure version directly, allowing ties at particular directions.
* [20](../TemporalPaths/weights.md) separates outcome calibration from a hidden law. [26T](../Fields/steering.md) adds conditional preparations. [26W](../Fields/majority.md) and the [sphere follow-up](../Fields/sphere.md) assume quantum encodings and a collective readout. Here an incoming *classical* Stokes vector has a cost at the receiver. The separate response statistic is the mean of the pre-transfer polarization along the nominal preparation, estimated on independently selected untouched launches. [32D](budget-proof.md) identifies the associated switch and accounting hazards.
* Screened qubit simulation, sign rules, symmetry, hemisphere inversion, random coefficients and operational polarization. The original article and some follow-ups were available only in part or via later expositions. No priority claim.

## Frozen comparison

1. Measure costs in fractions of one known total unit. Use a fixed pure reference direction s. Characterize exact minimizers and the subclass reproducing $\Pr(+|u)=(1+s\cdot u)/2$ for all orientations, including singular measures if possible. Compare a single aligned classical field, the known cosine law, uniform polar-cap alternatives and a finite three-axis fit. Check what happens to the conclusion with missing axes or a mixed target.
2. At fixed winner rates and calibrated input polarization seek a lower bound on cost, with a robustness statement for small errors in those rates. Separate equality from a relaxation. Use the first angular moment as an accessible fallback. Test finite meshes and vary the alignment on an independent input sample. Check analytic identities by disk or sphere integration, a different numerical method and an explicit model with the same winner rates and different incident polarization. Seed 3206000, arithmetic $10^{-9}$, refined angular integrals $5\,10^{-4}$. Hold out oblique measurement settings. Report discretization separately.
3. A fixed experimental proposal uses 16,384 independent launches per choice of input polarimetry or winner measurement. Each launch has a fresh uniform direction in the winner arm. Compare a normalized first angular moment with the independently measured mean polarization along s. Allow full capture, one calibrated unit, .020 total residual systematic error in their difference and no discarded launches. Reject exact minimum transfer for absolute discrepancy above .080. Require size below .01 and miss below .05 against the aligned optical preparation and conventional one-photon responses. Test simultaneous 99% sampling ranges with seed 3206001. Any proof using ideal resolution must state what data or isolation are actually needed.

## Search ledger

~~~text
n6680  Kochen Specker qubit model uniqueness theorem Born rule hemisphere response distribution uniqueness all projective measurements deterministic maximally epistemic spherical harmonics
n6681  ontological models qubit maximally psi epistemic Kochen Specker unique qubit model deterministic response hemispheres constraints entropy
n6682  hemispherical transform identification odd measure sign sphere uniqueness density coefficients statistical binary choice recovery inverse Born qubit
n6683  Kochen Specker qubit model hemisphere Born rule derivation uniqueness Malus law threshold polarization wave classical optics deterministic sign angular projection
n6684  qubit hidden variable model single spin Kochen Specker Bell Mermin hemisphere difference spherical harmonics uniqueness qubit 2026
n6685  quantum theory derivation of Born rule Lambert cosine distribution classical light projection sign uniform hemisphere projected area ontological models
n6686  "Kochen-Specker model" "unique" qubit hemispherical distribution ontological model sphere vector probability Born rule measuring state
n6687  qubit "Kochen-Specker model" uniqueness hemispheres Lambert cosine law polarization ontic energy single qubit hidden vector Malus
n6688  hemispherical transform injective on odd measures finite signed sphere hemisphere Funk Hecke signs Rubin theorem
n6689  "Kochen-Specker model" Bloch vector hidden single qubit preparation contextual mixed qubit minimum information uniqueness 2025 2026
n6690  classical hidden vector photon polarization Malus law normalization field expectation Leggett-type inequalities hidden polarizations Born probabilities sign spin outcome cos theta as projection energy conservation
n6691  Boris Rubin hemispherical transform injective measures on sphere sign odd hemispheres theorem Fourier inversion
n6692  Kochen Specker model ontological qubit pure states probability distribution 1/pi Leifer psi epistemic models maximally nontrivial symmetric uniqueness
n6693  classical simulation arbitrary quantum measurements one qubit optimal protocols two bits Kochen Specker symmetry uniqueness ontic state distribution Born rule 2026
n6694  generalized Kochen Specker qubit hidden ontological model preparation noncontextuality hemisphere cosine density planar norm geometric model unique inverse theorem
n6695  optimal angular correlation mean fidelity first harmonic pure state Bloch vector hidden field visible Malus law classical premeasurement energy cost hemisphere minimum transfer
n6696  hemispherical transform injective on finite odd measures Rubin theorem definition sphere arxiv inversion sign functions
n6697  qubit model uniqueness Kochen Specker Born rule Leifer epistemic angular hemisphere cosine simulation constrained mean of hidden Bloch vector 2026 detection
n6698  "Inversion and characterization of the hemispherical transform" DOI Rubin finite measure hemispherical transform identification 1999
n6699  classical representation qubit Kochen Specker distribution citations operational unital measurement sphere mixed state Leifer 2014 DOI preparation noncontextuality followup 2026 single qubit
n6700  optical field minimum loss hidden Bloch vector bias mean projection bound classical energy hemisphere phase detector Malus law response angular qubit prediction thermostat threshold 2025 2026
~~~
