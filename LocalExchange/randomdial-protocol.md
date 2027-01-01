# 74H · Can randomized phase strengths test an unknown common amount at finite precision?

1 January 2027 UTC · [Source 8d0d375c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8d0d375c9b3b1ee9a07065005c49cedbde2ad065) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

Keep the pooled equal-gain stored energies of [74G](twochords.md). Draw new analog strengths in [0,1] after storage. Seek a bounded, monotone averaged probability with no return at large phase using density $3(1-s)^2$. Compare two independent pooled samples by probing each for activity and their difference for inconsistency. Try to bound the frequency of substantial splits and compare with testing the ports directly. Remove exact independence, continuity and preservation of each deposit in turn. Contrast probabilities are also the conventional predictions of commuting quantum controls and a classical mixture with independent reference readout noise.

* [Rodeo Algorithm, Eqs. (1)–(2)](https://arxiv.org/pdf/2009.04092#page=2), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.127.040505). A controlled evolution, a target phase and Ramsey recombination give a cosine-squared pass probability. Random times and products suppress other energies. [Later optimization](https://arxiv.org/pdf/2602.05978#page=4), p. 4, preprint, compares Gaussian time choices and structured iterations. The basic response, randomization and products are prior work. Here both amounts in the comparison are drawn independently and no spectral line is specified.
* [Gleyzes et al., Fig. 1 and Methods](https://arxiv.org/pdf/quant-ph/0612031), [Nature](https://doi.org/10.1038/nature05589). Nondestructive Ramsey probing of stored microwave photons motivates a control assumption. It does not establish linear gain on arbitrary optical deposits or an unchanged classical store over our three tests.
* [Tlas, main theorem](https://arxiv.org/pdf/2003.12364#page=1), [J. Approx. Theory](https://doi.org/10.1016/j.jat.2022.105742), constructs compact smooth bumps with monotone Fourier transform. We only need an elementary polynomial density. The required sign is a form of the [classical Cusa–Huygens inequality, opening discussion](https://arxiv.org/pdf/2009.01688#page=1), [Results Math. or linked journal edition](https://doi.org/10.1007/s00025-021-01392-8), proved directly below for the needed range.
* [72Z](onealarm.md) already uses random pulse strengths against discrete returns. Screened characteristic functions, spectral filtering, two-copy measurements, support tests and positive definite kernels. Selected texts and records only. No priority claim for the inequality, the filters or this application.

## Tests set before computation

Sole confirmatory comparison uses 65,536 independent pairs of launches, uniform choice of left, right or both per launch. Truth has a 25% blank fraction and a fixed active total of $2\pi$ in base phase units. Hold out a rival replacing .10 of all launches by equal splits with the same total. Other active launches have exclusive conditional odds 70/30. Each pair gives one warning if all three randomized phase probes fire. Test the *entire* blank-or-one exclusive family at size .001 by the upper binomial tail with maximum per-pair absolute bias .00005. Compute exact lower power at the rival after bias, confidence limits for zero warnings, and a check at 4096 pairs. Simulate 20,000 count experiments plus a direct random-strength experiment. Include a direct two-probe sharing comparison as a diagnostic. No selection of pairs by their readings.

Use seed 74008. Compare explicit reference probabilities with the averaged expression, independent numerical integration with refinement and simulated launches. Tolerance $10^{-9}$ for ordinary numerical identities, simulation differences within five standard errors plus .0001. Vary the size, port occupancy, analog and digitized controls. Try extreme recurrences, tag-dependent storage, correlated draws, tiny and rare large inputs and altered reference gains. Separate errors in the probe distribution from intrinsic variation of the input. Identify a realistic condition under which finite digital precision suffices.

## Search log

~~~text
"x - sin x" "x^3" strictly decreasing function Cusa Huygens inequality for all real Fourier transform monotonic average cosine
"6(x-sin x)" characteristic function positive monotone density compact support quadratic polynomial Fourier transform strictly decreasing
"strictly decreasing" Fourier transform compactly supported even density positive decreasing Pólya characteristic function monotone minimal compactly supported
site:arxiv.org "Cusa-Huygens" (x-sin x)/x^3 strictly decreasing x>0 inequality
"6" "x-sin x" power spherical kernel Wendland radial function positive characteristic function cosine transform monotonic Fourier dimension walks
"positive decreasing" Fourier transform of truncated power autocorrelation monotone characteristic function compactly supported nonnegative decreasing Wendland functions
randomized Ramsey interferometry characteristic function random times anti alias bounded phase sampling compact support filter positive decreasing spectral estimator
"randomized" "quantum phase estimation" "filter" aliasing random evolution times moments compact supported distribution gap spectral filtering no energy bound
site:arxiv.org "random" phase estimation random times double Ramsey null energy verification sinc squared arbitrary energy eigenvalue in energy window
site:arxiv.org "rodeo algorithm" random time energy filtering eigenstate target product sin cosine evolution times Gaussian distribution
site:arxiv.org random time evolution Hamiltonian eigenstate verification phase estimation energy eigenvalue two tests uniform times sinc reject eigenvalues except target
"characteristic function" "random time" energy filter Ramsey two target eigenvalues rodeo projectors two pass subspace null test product two target
site:arxiv.org quantum state verification eigenstate random times projector certification multiple targets subspace energy filters sinc function
site:arxiv.org two photon energy deposition coincident nondemolition Ramsey probes dispersive tomography microwave photon numbers QND
characteristic function random projections moments consistency test probability distribution finite support statistical zero or one impulse deterministic characteristic functions bounded randomized frequencies
"positive" "superresolution" "dual certificate" support nonnegative zeros possible spikes product sin^2 locations characteristic functions continuous frequencies
site:arxiv.org rodeo algorithm one cycle quantum computing cosine equation random times energy rodeo Gaussian Choi
site:arxiv.org generalization rodeo "multiple" energy eigenvalues multi rodeo simultaneous excited states superposition multiple targets energy filters 2026
site:arxiv.org Ramsey "photon" cavitiy number quantum jumps Haroche photon non destructive detection phase shift cos equation
site:arxiv.org "random" "spectral projector" "sinc" random evolution verification phase probability Hamiltonian energy projection cos sinc filters
site:arxiv.org randomized quantum algorithm ground energy projector sinc rectangular triangle window spectral filters time finite cost rodeo signal processing 2026
"monotonic" Fourier transform "compactly supported" Askey truncated power (1-t)^2 positive definite decreasing Fourier transform Wendland function unit ball
site:arxiv.org monotonicity Fourier transform Askey (1-r) positive radial basis function dimension walk derivative strictly decreasing Fourier transform Wendland
"strictly decreasing" "sin x" "Cusa-Huygens"  x - sin x divided x cubed proof decreasing x^3 trig inequality
site:arxiv.org "sin x" "x^3" Cusa Huygens 3 sin x < x(2+cos x) on 0 pi refinement
"randomized" "Ramsey" random evolution time characteristic function zero crossings "eigenstate" two probe coincidence sine squared energy multiple filters measurement verification
site:arxiv.org phase estimation two copies eigenstate witness coherence purification swap test variance difference controlled energies sin squared random time
site:arxiv.org verification eigenstate Hamiltonian without known energy two copies randomized measurements basic energy variance unknown eigenvalue compare two samples
site:arxiv.org two copies Ramsey interferometry entanglement energy difference clock variance measuring purity unknown spectrum vacuum controlled operations multiple ancilla
"support size" kernel test single point distribution discrepancy independent copies characteristic functions two sample measures centered kernel moment rank equality
~~~
