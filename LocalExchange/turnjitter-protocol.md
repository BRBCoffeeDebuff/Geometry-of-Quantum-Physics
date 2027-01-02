# 75E · Can two joint readings rule out a repeatable shortest turn?

1 January 2027 UTC · [Source c0d518a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0d518a124acc945b013e6544a27c67d6a323d1d) · [Plan](../RESEARCH_PLAN.md)

## Literature screen

Fix the real pair, monotone half-turns, random stopping scheme and mean count of [75D](turnschedule.md). Determine the full range at fixed random-angle disagreement for repeated schedules and for mixtures. When one dial always leads, a second local analyzer setting can sample the signed sine of the lag. Test whether a single schedule can then be excluded without reading hidden paths.

* [Maheshwari, Sack and Scheffer, §1.1](https://arxiv.org/pdf/1512.03359#page=2), [Computational Geometry](https://doi.org/10.1016/j.comgeo.2018.01.001), define monotone matchings for the integral Fréchet distance. [A later direction in continuous time warping](https://doi.org/10.4230/LIPIcs.ICALP.2026.47) considers approximation. Here one dial weights the integral, two cost functions are compared, and the adversary may change the matching across launches.
* [Henrion, Lasserre and Savorgnan, p. 3](https://arxiv.org/pdf/0803.1570#page=3), [CDC 2008 proceedings](https://skoge.folk.ntnu.no/prost/proceedings/cdc-2008/data/papers/1181.pdf), describe trajectory occupation measures. The one-dimensional passage through all intermediate values is elementary and related to the [area formula](https://www.math.utoronto.ca/rjerrard/1501/notes/week5-6.pdf). No new optimization principle is claimed.
* [Vidrighin et al., Eqs. (2)–(3)](https://arxiv.org/pdf/1410.5353#page=2), [Nature Communications](https://doi.org/10.1038/ncomms4532), use phase averaging for diffusion. Measuring two components of a mean phasor is standard. The question is how geometry restricts those two components for a repeatable pair of monotone controls, without a Gaussian timing assumption.
* Searches included subsequent work, phase noise, rearrangement, moment problems, path matching and quantum speed limits. Selected public full texts plus abstracts and index entries. The screen is incomplete. No evidence for priority or for a universal physical least-time law is inferred.

## Controls and protocol

Run the two real rotations of 75D. Stop at uniform Alice angle. On independent samples record unequal $Z,Z$ outcomes or positive product $X,Z$. Assume both dials always move forward from zero to $\pi$ and Alice never trails. Compare one fixed schedule with a randomized choice of fully synchronized (80%) and Alice finishing first before Bob starts (20%). Match the ordinary disagreement under a fixed program before comparing the second analyzer. Try a reversal of the lead within a single program. Keep all raw outcomes and times, label misses zero in the binary tests. Use exactly one prospective rejection based on the lower attainable second rate at measured first rate. With 8,192 independent launches per analyzer, allow .01 bias per binary probability and split .001 equally across the two one-sided Hoeffding bounds. Simulate 20,000 experiments with seed 75005 including adverse bias. Check both limiting schedules by direct matrix propagation and independent quadrature, enumerate short control words and hold out unequal random paths, numerical error under $10^{-7}$ for analytic examples. Record grid and sampling uncertainty separately. All shape and upper-bound comparisons exploratory.

## Search log

~~~text
"occupation measure" "monotone" paths time delay mismatch maximum synchronous phase lag bounded derivative extremum distribution
bang bang optimal control "occupation measures" one dimensional state constraints velocity bound moment problem trajectory extremal theorem
inequalities Lipschitz function fixed mean derivative distribution rearrangement occupation measure coarea bathtub principle lower density
total variation sine integral phase probability shortest geodesic two qubits optimal scheduling two state occupation control current activity
sharp bound sin expectation given cos mean Lipschitz lag synchronization variance area binary entropy proof rearrangement
optimal transport occupation measure scalar integrator one sided velocity peak area minimum path moments lower bound trajectory time
"occupation measures" dynamic time warping monotone paths optimal phase alignment distributions
speed limits on occupation measure distributions evolution Hamiltonian quantum speed limits integrated populations 2026
site:arxiv.org "occupation measures" "Nonlinear optimal control synthesis" Majumdar Lasserre Henrion occupation measures optimal control equations
one dimensional area formula Lipschitz functions indicatrix Banach formula count preimages coarea theorem lecture notes
bathtub principle Lieb Loss Theorem 1.14 rearrangement inequalities lectures notes optimization
state constrained integrator "occupation measures" lower bound interval control velocity gap saturation 2025 2026
dynamic time warping continuous Fréchet distance two monotonic reparameterization weighted paths integral distances curves arxiv
"Nonlinear optimal control synthesis via occupation measures" Henrion DOI journal 2008
"Approximating the Integral Fréchet Distance" authors doi
integral frechet continuous dynamic time warping optimal path 2026 follow up monotone paths
Bell correlations sine cosine quadrature qubit relative rotation phase estimation interleaved measurements bias phase noise visibility wrapped distribution
Bell pair noise synchronized pulses oscillations estimation phase mean phasor detection jitter quantum clock synchronization qubits two quadratures
entangled probes reconstruct mean and phase diffusion phase angle first circular moment decoherence arxiv phase diffusion joint estimation measurements Szczykulska
optical clock jitter characteristic function phase synchronization entangled probes rotated analyzer estimating mean phase noise Bell
~~~
