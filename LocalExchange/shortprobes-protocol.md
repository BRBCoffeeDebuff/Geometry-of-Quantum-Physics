# 80I · Can one measure the crossing cost without fitting a phase profile?

1 January 2027 UTC · [Source bbc5df64](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bbc5df64c54a32cd175639f5809b77d1b03941c6) · [Plan](../RESEARCH_PLAN.md)

## Prior screen and decision

Two proposed calibrations for [80H](equatorflow.md). First, sample normal velocity at randomized times and phases under a hard envelope. Second, sample a whole subinterval by preparing the same uniform state distribution at its start and comparing the endpoint signs. Can either certify a limit on the disagreement of the two balanced records? Challenge by rare pulses and controls that respond differently to calibration. Retain no extra diagnostic if the comparison is known.

* [Karrasch, Eq. (1)](https://arxiv.org/pdf/1501.07804#page=4) covers selected-material flux. [Hoeffding, JASA 58 (1963), Theorem 2](https://doi.org/10.1080/01621459.1963.10500830) supplies the bounded-variable tail estimate. Sampling with a density proportional to a known upper envelope is ordinary importance sampling. The impossibility of distribution-free mean inference without tail control is the Bahadur–Savage obstruction, see [lecture notes §10.1](https://bpb-us-e1.wpmucdn.com/sites.northwestern.edu/dist/4/216/files/2021/06/LectureNotes-Econ481.pdf#page=57). Give an explicit positive-spike example here.
* The subinterval triangle is **established prior work**. [Emary, Lambert and Nori, Rep. Prog. Phys. 77, 016001](https://doi.org/10.1088/0034-4885/77/1/016001), [Eqs. (7), (36)–(37)](https://arxiv.org/pdf/1304.5133#page=16), give the Leggett–Garg bound and the sequential qubit cosine. [Halliwell, PRA 93, 022123](https://doi.org/10.1103/PhysRevA.93.022123), Eq. (2.2), addresses no signalling in time. Also see [66C](secondport.md) for an earlier project use of a temporal triangle. Repreparing a uniform classical distribution removes the need for an intermediate recorded observation, at the cost of requiring the same subsequent dynamics. Do not equate this with quantum noninvasiveness.
* Partial search of calibration, temporal inequalities, flux, statistics and optical memory literature. Some textbook and journal access by abstracts or summaries only. No priority claim for either test.

## Protocol before simulation

Use two balanced fresh inputs or two independent ranks as rate comparison, against one closed uniform sphere. Main record score M is disagreement of the first and last label. Use independent calibration probes. For a reference uniform rigid rotation of total angle π/3 either calibration should give mean disagreement budget 1/3, whereas independent records have mean 1/2. Distinguish a separate coherent single-qubit sequential measurement with state update.

Use 10,000 independent main pairs and 10,000 independent probes per design. Score M minus the calibration cost. Reject the common calibrated memory if the difference exceeds 1/12, allowing total absolute mean error .02. Require one-sided false rejection probability below .005 per design. Do not discard losses. Check cancellation of a reversed drive, a nonuniform time profile, a narrow hidden spike, and a model which changes its generator when probed. Seed 80009, at least 150,000 sampled points per direct control, tolerance .006 for bounded means, and separate design risk calculations. Failures of calibration equivalence are not evidence of new physics.

## Search log

~~~text
site:arxiv.org randomized flux estimation crossing surfaces uniform random phases trajectories Monte Carlo transport rate upper confidence bounds bounded amplitude finite samples
site:arxiv.org gross flux integrate random samples normal speed surface Liouville crossing estimators rare events kinetic flux time sampling transition state
site:arxiv.org impossibility upper confidence mean nonnegative unbounded Bahadur Savage mean finite moment robust estimator bounded variance
site:arxiv.org nonasymptotic upper bounds on mean bounded variance nonnegative random variables impossible finite sample Bahadur Savage theorem median means
site:arxiv.org finite time transport turnstile volume crossing cumulative probability inequality sums discrete intervals one way flux tracer particles boundaries incompressible mixing
site:arxiv.org finite time probability flux estimating from trajectories transfer operators Lagrangian coherent sets dynamic Laplacian time subintervals mass exit probability leakage mixing
site:arxiv.org Leggett-Garg inequality temporal correlation disagreement probability chain macrorealism non-invasive measurements stationarity separately prepared ensembles quantum simulations triangle
site:arxiv.org union bound deterministic temporal correlations time Markov transition passive memory sequential measurements Leggett-Garg operational equivalence memory transition channel
site:arxiv.org Boole inequalities disagreement metric temporal correlation Leggett Garg uniform marginal calibration finite classical dynamics independent transitions measure preserving
site:arxiv.org memoryless quantum channel calibration transition probability subinterval composition randomized tests reset maps process tomography dynamical maps
site:arxiv.org incompressible maps set symmetric difference triangle inequality exchange region leakage integrated boundary flux global time cocycle transfer upper bound
site:arxiv.org "Gross flux" recrossings population exchange fixed set random samples Liouville finite differences endpoint probability statistics Lagrangian dynamics
site:arxiv.org Leggett-Garg inequalities temporal Bell single qubit projective spins maximally mixed state equal time intervals C12 C23 C13 cos 3/2 original Emary Lambert Nori review theorem
site:arxiv.org "Leggett-Garg" exact quantum experiment maximally mixed single photon polarization qubit temporal inequality no signaling in time violations clumsiness loophole
site:arxiv.org stationarity Leggett Garg temporal inequality repeated separated measurements non-invasive Markov transition probabilities K3 transition probability quantum no-signalling qubit
site:arxiv.org "Bahadur" "Savage" no upper confidence bounds finite mean impossibility one-sided theorem
site:arxiv.org importance sampling probability density importance weights randomized quadrature bounded functions Hoeffding stratified confidence mean spatial sampling estimate integrals
site:arxiv.org "Bennett" "Hoeffding" sample bounded variable confidence interval distribution free non-asymptotic sample mean
site:arxiv.org quantum "speed limit" "Leggett-Garg" qubit evolution temporal correlations normal speeds angular velocity
site:arxiv.org measurement disturbance ontological models qubit Montina Wolf measurement invasiveness Leggett Garg marginals uniform maximally mixed KS epistemic hidden measurement disturbance update uniform hemisphere
"Bahadur" "Savage" theorem impossibility finite upper confidence bound mean positive nonnegative no assumptions proof
site:arxiv.org distribution free inference "Bahadur" "mean" theorem impossibility Gleser no nontrivial test finite moments impossibility mean nonparametric
site:arxiv.org Hoeffding finite sample confidence bounded interval random variables exact one sided inequality 1963 no distribution
site:arxiv.org random phase rectangular quadrature unknown velocity flux speed calibration direct time measurement statistical confidence cap events
site:arxiv.org "K3" "Leggett-Garg" cosine arbitrary two level system qubit maximally mixed density operator temporal triangle measured on separate ensembles 2025
~~~
