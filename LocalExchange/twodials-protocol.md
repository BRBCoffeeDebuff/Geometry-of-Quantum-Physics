# 90H · Can independent output phases cover phase-sensitive counters?

2 January 2027 UTC · [Source f33efca4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f33efca4c66e6c6b16556c24dac530605f2c58b8) · [Plan](../RESEARCH_PLAN.md)

## Target and precedents

Can a test of [90G](threequiet.md) use real convex silent sets even when the counter has a phase reference? For the first attempt include zero in every nonempty set. Use the same balanced trine. At each output place a phase shifter controlled independently of both the past and the other shifter. Average over six rotations 60 degrees apart in the direct setting, offset by 30 degrees at a mixer. Test $\sum C_j\ge3D/4$ for direct transmission through 3/8. Seek a precise failure with common rotations and a way to handle phase errors. Keep the classical input fields unrestricted, responses local to each port given any previous information and current noise seeds independent of the present choices.

* [Zhang et al., New J. Phys. 14, 115005 (2012)](https://doi.org/10.1088/1367-2630/14/11/115005), [Fig. 1 and pp. 5–6](https://arxiv.org/pdf/1207.3501#page=5), use a phase-sensitive weak-field homodyne detector in the tomography problem. [Chrzanowski et al., manuscript §2, p. 6](https://arxiv.org/pdf/2107.12118#page=6) randomize the oscillator phase to sample quadratures in conditional reconstruction. Phase scanning, detector coherence and phase averaging are prior. An averaged phase-independent click probability need not be a mixture of phase-invariant convex silent sets.
* [90G](threequiet-protocol.md) gives the no-click and erasure references. For the elementary triangle inequalities here, see the prior half-integrality theory of [Nemhauser and Trotter, Math. Programming 8 (1975)](https://doi.org/10.1007/BF01580444). We will solve the three-variable case directly. The step to check is a **product of conditional fractions over two independent choices**, even with shared threshold noise. We found no exact comparison in the public texts and abstracts screened, including related indexed work and later implementations. This is no claim of priority.

## Set the comparison

Compare the six discrete rotations against the full circle. Derive which phase errors can be covered without assuming continuity of the response. For calibration errors try replacing a shifted phase by its two neighbours on a fine grid. Retain the weaker resulting bound if needed. Test inversion coefficients, independently enumerated linear inequalities, random convex intersections, an explicit failure of locked phases, and a nonconvex control. Check 0.33 transmission, ideal 0.375 and slightly above. Use seed 90008 and tolerance $10^{-9}$. Hold back a perturbation of the mixer angles of 0.02 radians and a rotation error of 0.01 radians.

For a single physical design use the six exact rotations and 0.33 transmission, uniform choice of the four main settings, all gates counted. Score +0.75 for a direct double, −1 for a mixed double, zero otherwise. Use [90G](threequiet.md) ordinary photon and noise assumptions, test matched and 1% loss of squared overlap and 1% extra photon. Forecast power for 4,000 triggers at evidence 200, sharing the 0.01 budget with 90G. Use 20,000 synthetic repetitions and exact binomial conditioning. Require matched power over 90%. Treat the finite-error variant as a sensitivity analysis without collecting a second sample.

## Search log

~~~text
"phase randomization" detector tomography phase sensitive detectors convexity of detection responses phase displacement local oscillator on off quantum detectors nonclassicality balanced homodyne POVM
"phase sensitive" detector tomography phase randomized no click convex nonclassicality detector independent optical witness threshold phase twirl interferometer two inputs
"Hong-Ou-Mandel" output phase randomization local oscillator phase randomized threshold detectors semiclassical field coincidences phases postselection
site:arxiv.org phase randomization at output optical measurements phase sensitive detector independent phase twirling symmetry detector quantum tomography random phases phase invariant optical POVM incomplete randomization discrete optical phase
site:arxiv.org hong ou mandel threshold phase randomized output detectors classical simulation phase quadrature measurement inequality nonclassical coincidence homodyne random phases
site:arxiv.org discrete phase randomization photon detector phase uniform finite set practical passive linear optics threshold detector measurements phases
"fractional vertex cover" odd cycle half integral triangle Nemhauser Trotter extreme points half integral linear programming vertex covers cycle fractional vertex cover optical exclusivity constraints
fractional vertex cover "contextuality" product graph triangle fractional packing inequalities no detection exclusive events noncontextuality graph measurements
classical waves noncontextuality optical detection interference random phase detector threshold hidden variables quadrature interference detector click response incoherent phase randomization thresholds
nonclassical phase sensitive measurements full detector tomography weak field homodyne detection phase displacement Zhang cold weak measurements POVM coherent pulse phase reference
site:arxiv.org "phase-sensitive" detector tomography optical displacement detector POVM coherent phase measurement Zhang Lundeen tomography detectors phase free
phase randomized homodyne detection photon statistics phase averaging optical tomography phase insensitive POVM diagonal 1996
site:arxiv.org "phase randomized" homodyne detection photon statistics optical homodyne randomized phase detection nonclassical quadrature witness experiments direct sampling density matrix displaced on off detectors
site:arxiv.org "phase-sensitive" tomography of quantum detectors phase photon counting receiver measurement coherent reference single photon avalanche
site:arxiv.org optical hidden variables homodyne double click nonclassicality inequalities no click photons phase random independent local oscillators click detectors phase settings optical threshold
site:arxiv.org recursive quantum detector tomography Zhang phase sensitive detector weak field homodyne detector reconstruction 2012 POVM
site:arxiv.org optical detector tomography phase sensitive characterization detector coherent weak field homodyne full detector counting photon phase information
~~~
