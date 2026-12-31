# 29U · What does it cost to change the returning wave?

28 December 2026 UTC · [Source 0efb691](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0efb691f5d3bd97c19d754b5c7169b07944e0a23) · [Ideal recorder](when.md)

## Prior work and smallest comparison

Keep the cyclic dephasing curve of [29T](when-proof.md). At elapsed time $s=\lambda t$ take the half spectral width of the joint dimensionless Hamiltonian as speed budget g. Use a fixed product environment, no free instantaneous kicks and a fixed interaction picture. Can a single Fourier probe certify the least integral cost of following the unread curve, or the least possible worst channel error over all durations if the speed is capped? A single endpoint, a succession of different devices, a time-independent bath and a readable pointer are different problems.

* [Dive, Mintert and Burgarth, PRA 2015](https://doi.org/10.1103/PhysRevA.92.032111), [Eq. (16) and Fig. 2](https://arxiv.org/abs/1503.01010) already treat divergent initial strength, a finite cutoff and the quadratic onset of a binary dephasing channel. The displayed bound there concerns the error in the unitary. [vom Ende, Open Syst. Inf. Dyn.](https://doi.org/10.1142/S1230161223500038) addresses the autonomous obstruction. His [approximation theorem](https://doi.org/10.1142/S1230161224500045), [Theorem 1](https://arxiv.org/abs/2306.03667), supplies general finite-dimensional approximations. See also [2026 thesis §4.3](https://arxiv.org/abs/2605.04096). Look specifically for a sharp uniform half diamond error with a prescribed bound on the joint generator.
* [Fung and Chau, PRA 2013](https://doi.org/10.1103/PhysRevA.88.012307), [Eq. (52)](https://arxiv.org/abs/1305.5776), give the endpoint angle for the identity plus traceless Kraus class. [Channel fidelity and Fisher information](https://arxiv.org/abs/1506.00819) and [Hu et al., §2.2](https://arxiv.org/abs/1601.00150) address the local angle. [Acevedo and Falcó, J. Phys. A](https://doi.org/10.1088/1751-8121/ae6add), [Props. 1–2 and Theorem 1 in the manuscript](https://arxiv.org/abs/2601.00735), consider dilation complexity with a subtraction for bath controls. We count the full width, allowing a global scalar shift.
* [Fujiwara and Imai, J. Phys. A 2003](https://doi.org/10.1088/0305-4470/36/29/314) study estimation of generalized Pauli channels. [Pauli measurement designs, Theorems 1–2](https://arxiv.org/abs/1511.06662) optimize a different measurement class. [Ito and Dechant, PRX 2020](https://doi.org/10.1103/PhysRevX.10.021056), [Eq. (15) and App. C](https://arxiv.org/abs/1810.06832), give decreasing Fisher information in homogeneous Markov evolution. The square roots of the probabilities travel at half the Fisher speed in that convention.

Searched dilation and simulation, speed limits, measurement cost, Fisher geometry of heat flow, Hamiltonian cutoff, minimax approximation and cited precursors and later treatments. Some records supplied abstracts or index snippets only. No priority claim. Retain the established singularity and endpoint results as controls.

## Comparison fixed before computation

Use $K_{ij}=\exp[-s\sin^2(\pi(i-j)/n)]$. Quantum theory gives a Schur multiplier and ordinary random phase kicks give the same mean intensities. For the equal superposition recombined into the Fourier ports, measure the full distribution p and in particular the probability outside the matched port. No hidden path labels. Fix the clock, preparation, unobserved bath and output reference before each run. No fitted parameters.

1. Compare a proposed least-speed dilation to propagation of columns by a joint Hamiltonian, independent matrix evolution of probabilities and a partition of square-root probability arcs. Test n = 2, 3, 4, 8 with 5 and 16 reserved. Include times 0, .25, 4 and 32. Refine the partition and solver tolerance separately. Seek absolute error below $10^{-8}$ in columns and $10^{-10}$ in probabilities. Expect the two-slot endpoint to be sufficient. Try cutting the coupling off without catching up.
2. Try to saturate the bound from escape probability alone with one time-dependent bounded joint device for every stop time. Use half diamond distance, worst over s from zero to infinity. Check peak, deficit and attainable error for g = 8, 16, 64 and held-out 11, with 1 as an additional stress test outside the planned large-g claim. A violation by more than $10^{-9}$ defeats the proposed schedule in its stated range. Check a failed control, a wrong initial state, and distinguish grid checks from a proof.
3. Single prospective rejection at n = 8, g = 1, s = .25. Count every launch, including missing outputs. Budget .002 absolute probability uncertainty per hypothesis including timing, calibration, false reports and loss. Compare a bounded device to ideal exponential decay with exact binomial upper tail at 1% size, at least 95% design power, no selection over variants. Report independent-launch Monte Carlo as a check only. No evidence about an intrinsic action scale or a unique event follows from an unread channel.

## Search ledger

~~~text
m4974  quantum speed limit channel Stinespring dilation time energy cost Kraus dephasing channel maximum fidelity Fung Chau Kraus operator angle time energy measurement
m4975  Hamiltonian minimum spectral norm unitary dilation path differentiable quantum channels Stinespring semigroup divergence t=0 short time finite dimension Dive Mintert Burgarth open channels Bures length
m4976  continuous time minimum cost of unitary dilation of quantum dynamics dynamical maps instantaneous Hamiltonian norm quantum speed limit square root Lindblad semigroups dephasing regularity
m4977  finite energy constraints Hamiltonian realization Lindbladian short times divergent coupling costs finite dimensional time dependent dilation differentiable CP channels 2026 quantum Zeno
m4978  quantum Fisher information of channels phase damping teleportation covariant random unitary Pauli probability derivative orthogonal Kraus exact QFI purification bound Qa parameter time
m4979  quantum Fisher information channel Pauli noise random Weyl covariant channels classical Fisher information error probabilities circulant dephasing time speed limit optimal purification
m4980  quantum speed limit minimal Hamiltonian norm action geodesic quantum channel trajectories Fisher Rao classical distribution Hellinger commuting channel Bures quantum angle integrated cost
m4981  exact time energy cost dephasing phase shift channel Weyl operators probability distribution quantum operations minimum time norm dilation measurement von Neumann
m4982  quantum Fisher information classical speed limit random walk heat kernel cycle Fisher length path integral entropy Fisher Rao asymptotics rate dimensionality Gaussian
m4983  Fisher Rao length Markov chain heat kernel cycle graph diffusion thermodynamic length logarithmic growth asymptotic information geometry random walk Skellam distribution time Fisher information Bessel
m4984  time cost Markovian dynamics approximations Stinespring curve dilation hamiltonian continuity finite speed Lipschitz approximation near t zero vom Ende finite environment 2026
m4985  minimum time measurement finite Hamiltonian speed limit orthogonal record environment angular velocity closeness distinguishability apparatus energy speed measurement
m4986  measurement time vs strength finite efficiency trajectory Hamiltonian projective measurement minimum integrated norm interactions Wigner Araki Yanase speed limits controlled unambiguous measurement
m4987  optimal worst case approximation exponential decay dephasing channels quantum speed limit finite coupling bound diamond norm initial singularity matching time lag Lindblad dephasing dilations
m4988  channel distance direct sum Kraus angle speed limits Bures angle minimal Hamiltonian derivative path Kato parallel transport derivatives unitary extension spectral diameter minimal channel time energy cost 2026
m4989  quantum channel speed limits phase probability estimation Fisher classical Markov processes speed geometry optimal dilation short time exponential 2026
m4990  time energy cost channels exactly arccos square root p0 Pauli channel orthogonal Kraus bound Fung Chau Max fidelity angle theorem
m4991  optimal time energy quantum measurement time energy cost positive operator valued measurements Fung Chau maximum projective POVM unitary implement dilation spectral angle
m4992  Pauli channel quantum Fisher information probability vector classical Fisher estimation Fujiwara Imai optimal input condition generalized Pauli channels qudit complete basis Fisher metric
m4993  finite strength approximate simulation Lindblad semigroups time dependent Hamiltonian norm squared inverse epsilon error sharp diamond distance dilation dephasing tangent t Dive 2026
m4994  Lindblad simulation singularity short time Hamiltonian diverge Hamiltonian norm scaling 1 sqrt t regularization bounded error dilation first order dephasing curves diamond norm quantum Zeno 2025 2026
m4995  Fisher information heat kernel time diffusion circle logarithmic length Fisher Rao speed stochastic thermodynamics Brownian motion Skellam
m4996  Hellinger length classical heat kernel time thermodynamic length random walk distribution Gaussian variance divergent Fisher information time path entropy cycle
m4997  quantum speed limits dilation approximating channels finite spectral width near zero short time quadratic linear decay uniform approximation Markovian memory sharp constant
m4998  finite bath Hamiltonian complexity Markovian exponential decay short times zero quantum speed limits diamond norm error scaling autonomous optimum Approximate Quantum Markovian dynamics 2026
m4999  Minimum interaction cost decoherence channel nondemolition measurements Hilbert space generator norm action finite detector energy Hamiltonian measuring apparatus
m5000  Approximate dilation quantum dynamical semigroup Stinespring error versus Hamiltonian operator norm infinitesimal quantum speed limit simulation lower upper bound 2026 arxiv
m5001  A dilation-based approach quantum dynamics cost exact approximation near singularities Hamiltonian strength Axel vom Ende evolution curves CPTP decay 2026
m5002  bounded Hamiltonian Stinespring optimal minimax diamond distance linear decay square root cost finite environment coupling strength dilation uniform in time Lindblad simulation
m5003  'Markovian' 'bounded' dilation diamond norm lower bound approximation dephasing speed limits minimax time dependent cutoff approximate dynamics strength error short time Dive Burgarth 2026
m5004  Lindblad quantum simulation dilation scaling norm Hamiltonian 1/sqrt epsilon minimum norm scaling time dependent 2025 2026 lower bounds bath finite dimension
m5005  unitary dilation quantum channels Fisher angle lower bound dephasing optimal approximate dynamics bounded Hamiltonian Zeno region matched probability
m5006  bounded control optimal approximation Stinespring semigroup channels error scaling spectral norm approximation divergent Hamiltonian dephasing 2026 quantum simulation
m5007  Hamiltonian strength quantum channel approximation lower bound error Markovian dynamics dephasing finite ancilla approximate semigroup Hahn Burgarth Dive citations
~~~
