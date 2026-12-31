# 39G · Can vacuum and a laser replace number calibrations?

29 December 2026 UTC · [Source 271678d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/271678d5b1fcc065b97ec90f1ab8c5370a479d46) · [Earlier comparison](poisson.md)

## Smallest claim and prior work

Keep the two unknown-source records of 39F. Bound an additional linear contrast **uniformly over the uncalibrated receiver** using its responses to a laser and vacuum. Does the prediction for one photon in the matched sweep still cross this limit? This would be a source test conditional on a reference and a monitor.

* [Lundeen et al., Nature Physics 5 (2009)](https://doi.org/10.1038/nphys1133), [Eqs. (3)–(4)](https://arxiv.org/pdf/0807.2444#page=2), give a diagonal detector and coherent Poisson response matrix for tomography with a cutoff. [Valente and Lezama, JOSA B 34 (2017)](https://doi.org/10.1364/JOSAB.34.000924), [Eq. (3)](https://arxiv.org/pdf/1610.06854#page=2), give the phase-randomized mixture without a cutoff and infer single-photon statistics. These supply the response law.
* [Kovtoniuk et al., PRA 109 (2024)](https://doi.org/10.1103/PhysRevA.109.053710), [Eq. (5)](https://arxiv.org/pdf/2310.14263#page=3), already give the support over coherent states for specified measurements. See [39F](poisson-protocol.md) for earlier work and successors. [Pauwels et al., preprint](https://arxiv.org/pdf/2606.14365#page=4), Eqs. (2)–(3) and the following coherent-probe model, use a linear guessing score to bound detector resolution. [Jung et al., preprint](https://arxiv.org/pdf/2603.06319#page=3), Eqs. (3)–(6), review moment and probability witnesses requiring other statistics. This comparison asks about the source with a common unknown binary response and a known high-count bit. Optimizing a linear score over an effect is standard binary decision theory.
* Related [finite preparations](finite-protocol.md). Checked cited and later indexed work and accessible manuscripts. The specific weights and high-count measurement motivate an application of existing mathematics. No claim of priority.

## Freeze before calculation

* Randomly assign four independent batches with equal sample sizes. Use identical single-mode delivery and an independent uniform optical phase for every probe. Let $R_U,R_v,R_0$ be hit probabilities for the unknown source, a coherent probe of mean $v$ and vacuum. $M_U$ flags at least three photons on separate unknown launches. Primary score $S=R_U-M_U-tR_v-R_0$ at $v=1,t=0.8$. The null includes all positive mixtures of coherent light with arbitrary energy and any common binary quantum effect. Predict power with the 39F model at $g=1/128$ and a one-photon input. Those model data are already known. Do not use them to restrict the null.
* Prove or refute a sharp upper bound. Use the midpoint of that bound and the conservative model prediction. Allow adverse total score bias 0.005 under each model, sum of error bounds 0.01. Count ambiguous launches against rejection. If no margin, report failure. Compare a direct number meter. Only one primary score. Diagnostics at $t=0,1$, monitor threshold two and held-out $v=0.5,1.5$ or $g=1/32,1/64$. Try to break the limit by omitting vacuum and phase randomization separately.
* Verify a sharp endpoint with independent finite optimization and refined sampling. Target analytic agreement within $10^{-9}$ on the maximizing input. Bound any discarded tail of the reference. Report the distinction between receiver calibration, monitor trust and an assumption about the source. No new measurement data.

## Search ledger

~~~text
n10045  optical detector tomography coherent states recover single photon detector response arbitrary intensity finite coherent probe inequalities few probes bounds POVM phase randomized without tomography
n10046  calibrated coherent states quantum detector witness nonclassicality convex hull finite settings support function data patterns detector response without tomography detector calibration
n10047  tight discrete nonclassical light test single calibrated laser arbitrary phase insensitive threshold response coherent probe interpolation bounds two photon responses calibration detector tomography
n10048  probe state analysis quantum detector tomography with coherent states finite decoy measurement simulation phase-insensitive detectors response bounds using coherent states factor reconstruction photon probabilities
n10049  arbitrary measurement unknown device quantum optical nonclassicality witnesses using coherent states calibrated detector agnostic detector tomography data-pattern fitting nonclassical probes few states
n10050  2026 finite coherent input probes certification of single photon statistics detector with unknown response phase randomized measurement tomography bounds photon number detector
n10051  number diagonal arbitrary measurement witness nonclassicality one calibration coherent state Poisson total variation vacuum bright click detector witness
n10052  coherent state mixtures semi device independent single photon certification using probe states and arbitrary detectors phase randomized Poisson mixture threshold vacuum tomography
n10053  quantum optical detector tomography unknown calibrated reference Poisson bins total variation distance source lower bound detector residual CV witness 2026
n10054  unknown detector certification nonclassicality using data patterns coherent reference states linear inequalities upper bound coherent mixture quantum measurement laser benchmarks photon-number-resolving detector 2026
n10055  distinguishing Poisson distributions total variation crossing probabilities difference positive sum two intensities monotone likelihood ratio
~~~
