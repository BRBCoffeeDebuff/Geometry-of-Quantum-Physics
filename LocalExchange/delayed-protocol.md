# 61G · Can the distance between time histories limit an apparent enhancement?

31 December 2026 UTC · [Source 89b0b1d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/89b0b1d1def3c72bb3fd561defad50c0060e41f3) · [Plan](../RESEARCH_PLAN.md)

## Proposed comparison

Relate the [61E optical test](open.md) to the [minimum surface cost](../OpticalStates/route.md) between a wave and its delayed copy. Take a fixed delay of the filtered path relative to the open path. Separate a delay-insensitive receiver from a monotone receiver that reads the timing and from one whose firing probability has a uniform incremental gain bound. Can the squared distance protect the comparison at strict throughput margin? Can two waves differing only by a translation attain the general overlap bound with direct timing alone?

## Nearest prior work

* [Barnett and Croke, Adv. Opt. Photon. 1, 238 (2009), Eqs. 11–12](https://arxiv.org/pdf/0810.1970#page=6), [DOI](https://doi.org/10.1364/AOP.1.000238), give the Helstrom limit for unequal priors and two pure states. Priors proportional to the two path transmissions give the same radical here. [Sason, Prop. 1](https://arxiv.org/pdf/1403.7164#page=3), [IEEE Trans. Inf. Theory, DOI](https://doi.org/10.1109/TIT.2014.2387065), gives sharp Bhattacharyya versus total variation bounds at equal weights. We use elementary Cauchy–Schwarz. The question left is sharpness under **rigid translation of the same pulse** with the time basis fixed and the link to the coefficient of the optical test.
* [Larsson and Gill, EPL 67, 707 (2004), Theorem 2](https://arxiv.org/pdf/quant-ph/0312035#page=4), [DOI](https://doi.org/10.1209/epl/i2004-10124-7), address changing the accepted sample by matching coincidence times. Here every gate is retained. A time-dependent response can defeat comparison of optical inputs within one gate even without any time matching.
* [Deffner and Campbell, J. Phys. A 50, 453001 (2017), §2](https://arxiv.org/pdf/1705.08023), [DOI](https://doi.org/10.1088/1751-8121/aa86c6), review speed bounds using generator spread. [Salazar-Serrano et al., PRA 89, 012126 (2014), Eqs. 1–2](https://arxiv.org/pdf/1312.4469#page=2), [DOI](https://doi.org/10.1103/PhysRevA.89.012126), give a delay measurement by spectral interference. [Sumaya-Martinez and Olmos-Lopez, arXiv:2606.28586, Eqs. 7–12, 22–25](https://arxiv.org/pdf/2606.28586) distinguish time shifts from phase and consider Fisher information. The last is a preprint. A local estimate of a delay does not bound the response of a counter to an arbitrary waveform.
* The [61C gain bound](leakage.md), [exception accounting](exceptions.md) and surface norm are reused. Indexed searches through discrimination, time measurements and later optical work were limited. No claim to priority for the inequality or the applications.

## Before computing

Retain the 0.98 filtered throughput and the 61E all-pump rule. Test a nonzero lag with an abrupt timing gate, unchanged total energy and no loss of trial labels. Compare the positive part of the power difference integrated over time to the unequal-prior formula. Try a pulse train with two geometric tails, shortening one side as a broken control. Refine its length separately from the frequency and time grids for an independent smooth-wave calculation. Check translation by a direct time shift versus a Fourier phase, global phase changes, equal throughput, zero delay and high carrier frequency. Compare calibrated response limits in dimensionless units. Numerical tolerance $10^{-9}$ on finite exact comparisons. Treat any threshold or energy limits as operating assumptions. No new physical data.

## Search log

~~~text
optical Bell test "no enhancement" delay time shift filter detector efficiency mismatch polarization pulse arrival times timing loophole optical Bell inequality
optical receiver pulse delay shift-invariant detection polarization no-enhancement detector time-delay calibration Bell inequality timing detector integrated power loophole unequal response
trace norm difference two pure states unequal prior discrimination Helstrom binary quantum test expression prior overlap positive part trace norm
temporal modes time delay distinguishability pulse shift bandwidth bound overlap energy variance Mandelstam Tamm quantum speed limit time translation pulse arrival
positive part integral two classical pulse intensity delay difference optical attenuation upper bound trace distance fidelity shift time centered bandwidth projection optical pulses 2026
optics pulse envelope H minus half norm electric field action photon wave function energy divided frequency distinguishability distance time delay Fubini Study
Barnett Croke quantum state discrimination 2009 doi adv optics photonics equation Helstrom bound
site:arxiv.org timing loophole detector efficiency shift allowable "no enhancement" fixed coincidence slots detector calibration polarization local optical Bell Clauser Horne 2025 2026
site:arxiv.org spectral variance linear time delay pure state overlap temporal mode discriminability distinguishability energy time separation central bandwidth shift optical light pulses quantum estimation 2025 2026
"Helstrom bound" time shifted temporal modes photon temporal discrimination time of arrival optimal pulses time translation two pure states TOA minimum error time measurement
"Helstrom" time-bin translated pulse delay states direct intensity detection optimal discrimination time resolved wavefunction measurement Fisher information shifted pulses
Bhattacharyya coefficient total variation sharp inequality time translated distributions overlap likelihood ratio constant two sided geometric distribution shift unequal weights binary bounds f divergence
quantum distinguishability two time shifted pulses "trace distance" under arrival time measurement direct detection delay pure state Gaussian Helstrom 2026
sharp inequality Bhattacharyya coefficient Bayes error binary priors upper bound total variation Hellinger distance extremizers likelihood ratios Fuchs van de Graaf Sason
asymmetric geometric distribution privacy optimal mechanism translated sharp overlap attenuation classical hypothesis test total variation Bayesian Hellinger ratio
~~~
