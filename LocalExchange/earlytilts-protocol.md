# 80W · Can two final directions expose the stop when ordinary sign rates agree?

1 January 2027 UTC · [Source dcd1929d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dcd1929dd9295040c1ffb84654029360efb2973f) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Keep the [80V rank stop](relaxclock.md) for a transverse incoming pure state. Give a local instrument a physical completion time and use a second analyzer with a free choice made *after* the flag is recorded. Ask for joint rates involving the first sign, early flag and disagreement with the second sign. Standard comparator is a calibrated qubit analyzer on any intervening state including one correlated with the record. Also compare an ideal projection given exactly the same time marginal. The Arrow model uses a sign of a classical direction at that same analyzer. These response laws are distinct physical assumptions.

* [Oppenheim and Wehner, Science (2010)](https://doi.org/10.1126/science.1192065), [Eqs. (4)–(6)](https://arxiv.org/pdf/1004.2507#page=2) give the probability formulation of uncertainty for a randomly chosen next question. [Ren and Fan, Phys. Rev. A 90 (2014)](https://doi.org/10.1103/PhysRevA.90.052110), [Eq. (6)](https://arxiv.org/pdf/1312.6744#page=2) is **exactly the needed upper bound** for the sum of agreements with two spin directions. The bisector saturates it. We claim no new qubit inequality.
* A forward reference is [Rastegin, Quantum Inf. Process. (2016)](https://doi.org/10.1007/s11128-016-1286-z), [ref. 30 and its spectral norm approach](https://arxiv.org/pdf/1508.03925#page=11). Its application is separability. Here only a local sequence is used.
* [Larsson and Gill, Europhys. Lett. (2004)](https://doi.org/10.1209/epl/i2004-10124-7), [Theorem 2](https://arxiv.org/pdf/quant-ph/0312035#page=4) concerns the coincidence restriction in CHSH. Here precommit one flag before the independent random choice and count every launch including delayed, unresolved and absent reports. No coincidences or remote choices.
* The comparison to a specific smooth rank-based stopping mechanism is the remaining question. No identical example found in these sampled searches, which do not establish priority.

## Design before simulation

Use equal odds between two opposite tilts of .45 radians from the first axis. Primary deadline one relaxation time. Allow .02 absolute error in scaled time, .01 radians in final tilt for the sign device, and for the qubit an operator error of .002 in the averaged effect including any coin bias. Allow another .004 absolute error **among early launches** for corruption including unresolved second signs, to be bounded externally. Require independent heralded trials. Predeclare 1,500 launches. Test qubit calibration and response by at least 825 early and at most 18 early disagreements. Test the specified rank device by at least 19 early disagreements. Evaluate power as well as size, especially few early records. Report all counts. Retain a full table with late events and flag losses. This design is prospective. A common physical device and these calibrations remain to be justified.

Use seed 80023, at least 300,000 samples for the primary comparison. Hold back .41 radians. Compute ordinary and joint probabilities by longitude integration and direct three-dimensional signs, independently compute eigenvalues of Pauli effects, refine quadrature separately. Absolute rate tolerance .004. Check a shuffled time label and a single known direction as broken controls. Other tilts and deadlines are descriptive only. Check where clock error, voluntary delay, setting leakage, additional modes or imperfect polarization would invalidate a claim.

## Search log

~~~text
site:arxiv.org fine grained uncertainty qubit two projective measurements maximum average guessing probability eigenvalue arbitrary angle Landau Pollak
site:arxiv.org two qubit measurements "fine-grained" inequality probability operator norm two spin projectors direct sum uncertainty Deutsch
site:arxiv.org rank one quantum instrument compatible channels pure posterior measurement subsequent measurement outcomes independent classical flag
site:arxiv.org early late filtering temporal steering inequality two time qubit time tagged post selection independence choice measurement fair sampling
site:arxiv.org Kochen Specker qubit hidden variables delayed measurement time classical spherical update correlated timing second sign eigenvalue
site:arxiv.org tests hidden variable using detector timing coincidence time loophole sequential measurements qubit time tag
site:arxiv.org "measurement duration" correlations direction time resolved quantum trajectories stopping times sign measurement joint distributions sequential Stern Gerlach
site:arxiv.org anticorrelation qubit instrument outcome conditional information time of arrival duration of measurement hidden variables sequential measurements axes
site:arxiv.org fine grained uncertainty principle biased two observables guessing probability angle spin steering optimal measurement hidden state arbitrarily chosen axes effects qubit
site:arxiv.org measurement time loophole homodyne detection Kochen Specker model time tags sample bias 2025 2026
site:arxiv.org "Ren" "Fan" fine grained uncertainty relation qubit two measurements inequality direct sum 2025 2026
site:arxiv.org Ren Fan "general fine-grained" two spin measurements uncertainty qubits temporal steering references
site:arxiv.org Kochen Specker qubit measurement challenge hidden delays consecutive times early postselected fine grained relation
site:arxiv.org conditional states preparation uncertainty before choice random projective measurements steering "fine-grained" quantum probability measurements two EPR
site:arxiv.org "measurement duration" qubits postselection loopholes Kochen Specker model realistic time windows quantum time resolution measurement disturbance
site:arxiv.org stopping time classical measurement hidden spin "measurement time" model polarization qubit Kochen Specker sequential time predictions conditional
site:arxiv.org time resolved measurement qubit hidden variable geometric hidden Markov hidden state independent clock sign 2025 2026
site:arxiv.org "Kochen-Specker" qubit classical simulation time between two consecutive measurements hidden variable hemisphere model noncontextual timing
site:arxiv.org "measurement time" Stern Gerlach magnet delay time foundations stopping rule hidden variables correlated detection time outcomes two sequential measurements
site:arxiv.org classical model stationary measurement dynamics waiting time arrival qubit instruments conditional qubit state stopping time distribution time duration of projective collapse
~~~
