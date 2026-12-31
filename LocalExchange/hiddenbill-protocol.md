# 69K · Can every clock-preserving circuit miss fluctuations in a separately conserved quantity?

31 December 2026 UTC · [Source 2d1d710a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2d1d710a8b57f691b681cc0348bb4cebfaa33998) · [Plan](../RESEARCH_PLAN.md)

## Countermodel to test

[69J](octaveswap.md) still needs a separate high-to-low scale calibration. Investigate whether any number of coherent phase, swap, mixing and conversion tests can supply it. Use finite systems with commensurate nonnegative clock labels and time-independent closed operations preserving total angular rate. Allow an extra additive nonnegative observable, initially distinct from the time generator. Seek a product embedding that realizes every allowed local gate by a gate preserving both observables on the same sites, with consistent coherent control, compositions and output laws on the prepared states. Test whether the extra quantity can have the same mean as a sharp value but nonzero width. A separate hidden charge is not automatically a mechanical energy.

## Prior results

* [Bény, Kempf and Kribs, Theorem 9](https://arxiv.org/pdf/0705.1574#page=10), [PRA](https://doi.org/10.1103/PhysRevA.76.042303), gives the commutation criterion for correction of an algebra. With projections onto charge sectors as noise operators this contains the compressed-projector criterion. [Harlow, Theorem 5.1](https://arxiv.org/pdf/1607.03901#page=22), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-017-2904-z), treats operator reconstruction on a subsystem, relevant to the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). Compare [54K](../OpticalStates/clockreader-proof.md) for a degenerate quantum message. These are mathematical precedents, with no assumption of gravitational duality here.
* [Marvian and Spekkens, Theorem 11](https://arxiv.org/pdf/1104.0018#page=13), [NJP](https://doi.org/10.1088/1367-2630/15/3/033001), relates pure-state equivalence to characteristic functions. [Energy-preserving alignment, Theorem 3](https://arxiv.org/pdf/1502.00259#page=9), [PRA](https://doi.org/10.1103/PhysRevA.96.022327), supplies the single-pair version. [Decomposable coherence, Theorem 2.5](https://arxiv.org/pdf/1812.08159#page=6), [Quantum](https://doi.org/10.22331/q-2019-11-11-202), already explains product energies via ordinary convolution. [26M](../Fields/energy.md) covers meter statistics, including loss of identifiability.
* Treat these tools as known. The remaining work is an explicit composable optical countermodel, its exact domain and a small control that breaks it. Searched earlier and later studies of observable reconstruction, covariant encodings, optical conserved quantities and changes of representation. Accessible sources and indexed results only.

## Tests

Classify a single finite embedding by compressing every extra-charge projector, with a separate clock-compatibility premise. Challenge necessity on the full space and on restricted inputs. For a unit-frequency price of 1 or 3 equally often (energies in calibrated units), compare with fixed price 2 per frequency unit. Build the smallest local conversion between labels 2 and 1+1 and simulate overlapping gates, a bypass and a clock-preserving control. Check both commutators, state recovery, purity and gate order, then break the price law and the measurement restriction. Hold out longer circuits and complex phases. Numerical tolerance $10^{-9}$, seed 69011, five standard errors.

For a separate direct measurement of the proposed quantity at two frequency units, compare the probability of reading exactly 4 in calibrated bins. One rule favors sharp payment at 72 or more middle-bin reports in 96 independent preparations. Include missing readings and calibration in an absolute .02 probability allowance per law. Require directional risks below .001. This is a test of an additional coupling and no claim against ordinary optics.

## Search log

~~~text
site:arxiv.org exact encoding with conserved charges transversal covariant quantum operations all charge conserving unitaries isometry dilation conditional projection fixed charge sectors Knill Laflamme noiseless subsystems
site:arxiv.org resource theory asymmetry pure states characteristic functions equality Gram matrices group covariance equivalence unitary Marvian Spekkens
site:arxiv.org "energy preserving" optimal quantum operations pure transformation equal probability energy spectra sector alignment energy preserving circuits any unitary block
site:arxiv.org "conserved quantities" hidden degrees of freedom energy rank encoding passive quantum circuits indistinguishable charge sectors superselection operational equivalence
site:arxiv.org "superselection rules" noiseless subsystems multiplicity spaces covariance local operations arbitrary symmetry encoding U(1) reference frames
site:arxiv.org "convolution semigroup" coherent states product systems Fock Poisson measures square root measure independent increments isometry
site:arxiv.org quantization mark frequencies phase invariance arbitrary additive conserved observable probability distributions photon energy unit Manley Rowe invariants quantum three wave
site:arxiv.org approximate compact group covariant encodings symmetric quantum states tensor products charge sectors locality covariant isometries source 2026
site:arxiv.org quantum simulator "superselection" physical charge encoding local equivalence isometry measurements reference frames observable algebra tensor product additivity coherent states
site:arxiv.org "quantum clocks" "energy" decomposable coherent work transformations product energies convolution law catalytic exact energy distributions
site:arxiv.org Bernstein function subordinators positive convolution semigroup Levy Khintchine probability positive additive infinitely divisible law Laplace transform
site:arxiv.org exact symmetry of all operations Stinespring isometric intertwining channels Noether quantum reference frames observer conservation decoherence free noiseless subsystem
site:arxiv.org operator algebra quantum error correction Bény Kempf Kribs correctable algebra commutant condition V dagger projection P noise Kraus operators theorem
site:arxiv.org exact complementary recovery operator algebra encoded reconstruction commuting operators condition Bény Harlow quantum error correction algebra exact equality commutation
site:arxiv.org quantum error correction commutant lifting intertwining isometries unitary representation all logical operations algebra relative commutant Harlow AdS CFT
site:arxiv.org "isometry" "operator algebra" quantum error correction equivalence "complementary channel" unitary implementation information disturbance commutant algebras holography 2026
site:arxiv.org Eastin Knill charge conservation sector-preserving unitaries code charge fluctuations encoded quantum simulation projected charge incoherent measurements holographic
site:arxiv.org holographic quantum error correction charge sector fluctuations central operators area entropy commuting wedges Harlow unitary operator reconstruction exact algebra
site:arxiv.org conserved quantity unitary extension invariant operator algebra commutant V isometry simulation unitary representations multiplicity charge QRF
site:arxiv.org tensor products energy preserving lifts general input battery simulator product commuting energy preserving isometry subordination quantum convolution clock
~~~
