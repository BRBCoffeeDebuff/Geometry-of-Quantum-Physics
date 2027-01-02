# 88Z · How accurately can we bound the missing information from the hidden signal’s energy?

2 January 2027 UTC · [Source d6788ef4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d6788ef46dbfeaa6b711c44f807f57953e1bd378) · [Plan](../RESEARCH_PLAN.md)

## Restricted question

In [88Y](passedwave.md) let a swap compare only a visible subsystem V with purity $p$. Let an unmeasured subsystem B also reach the second reader. First try to defeat the comparison while conserving energy. Then assume a known nonnegative hidden Hamiltonian H with ground energy zero and an independent upper bound E on its mean. Determine the smallest possible full purity at this $p,E$. Compare a gap alone with a resolved spectrum and known finite visible dimension d. Check if the answer is simply the best separate estimate of hidden purity followed by the known marginal entropy inequality. Seek an attainable bound, not a dynamics claim. Treat the source of the action unit separately.

## Prior results

* [Audenaert, Theorem 1, Eq. (1)](https://arxiv.org/pdf/0705.1276#page=1), [J. Math. Phys.](https://doi.org/10.1063/1.2771542), gives the Schatten norm bound. [Morelli et al., Theorems 3–4, Eqs. (61)–(71)](https://arxiv.org/pdf/1903.11887#page=9), [Linear Algebra Appl.](https://doi.org/10.1016/j.laa.2019.09.008), give the tight global linear entropy at **two fixed marginal purities** and dimensions. This is the closest comparison. The mean energy of a nondegenerate multilevel hidden system constrains the arrangement of its eigenvalues in a way one purity need not capture.
* [Berry and Sanders, Theorem 1 and (8)–(9)](https://arxiv.org/pdf/quant-ph/0305059#page=4), [J. Phys. A](https://doi.org/10.1088/0305-4470/36/49/008), give the extremal spectrum for sums of scalar entropies with a specified second sum under strict curvature conditions. Check nonsmooth limits rather than assuming strictness. [Karelin, Eqs. (15)–(21)](https://arxiv.org/pdf/quant-ph/0411067#page=4), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/28/012), reduces related purity bounds to weighted oscillator level optimization. The single constrained distribution problem and positive-part quadratic minimizers are familiar.
* See [75T](sameflag.md) on identical visible histories with hidden energy and [88Y](passedwave-protocol.md) on discrimination and purity. Screened communication costs, graph and source coding descriptions, gap and energy assumptions, sharp entropy inequalities, constrained spectra and generalized entropies. These are selected public references, not an exhaustive priority search. Set aside direct minimum-cost coding with overlapping answer sets in favor of a bound that does not depend on the code.

## Check before computing

Include degenerate quiet levels, vanishing cost, two levels, a ladder with unequal spacings, zero and loose budgets, pure and fully mixed visible marginals. Require an explicit separable saturator for finite cases if claiming sharpness. Compare against Morelli et al. after separately optimizing the hidden purity. Test a product ansatz and an unrestricted joint probability table solver, including independent random visible spectra and at least 200 complex mixed states. Set tolerance $10^{-7}$ for the numerical optimization and $10^{-9}$ for analytic identities. Give an operational example with energy and purity calibration errors. A bound on the hidden carrier's energy is not a bound on information in degenerate degrees of freedom.

## Search log

~~~text
quantum graph orthogonal representation minimum entropy of average orthogonal representations graph entropy Lovasz quantum chromatic entropy probabilistic graphs cointerval graphs
site:arxiv.org quantum chromatic entropy von Neumann entropy orthogonal representations average graph entropy minimum quantum source coding zero-error confusability
site:arxiv.org quantum source compression orthogonal representation graph minimizing entropy chromatic versus graph entropy quantum distribution nonorthogonal states exact communication
site:arxiv.org "chromatic entropy" "orthogonal representation" entropy sum weighting distinguish nonorthogonal quantum oblivious communication perfect graph
"minimum sum coloring" co-interval graphs unit cointerval proper interval graph clique partitions minimum weighted sum coloring NP hard
"minimum sum coloring" "co-interval" graphs complement unit interval graph minimum entropy coloring weighted clique partition
site:arxiv.org minimum entropy coloring co interval graphs graph cardinality maximum k colorable subgraph majorization sum coloring color classes
site:arxiv.org "photon" energy constraint perfect transmission classical information quantum state discrimination zero error cost lowest energy probabilities passive weighted encoding
site:arxiv.org quantum source coding maximum energy Hamiltonian minimum average energy discrimination classical signal exact codeword passive communication
site:arxiv.org communication identity perfect distinguishability low energy overlap leakage ground quantum message encoding graph zero error contextuality interval graphs
site:arxiv.org "purity" "marginal purities" lower bound global purity fixed reduced states bipartite linear entropy tight inequality square root constraints
site:arxiv.org "DSSA" dimensionally sharp subadditivity linear entropy purity tight entropy fixed marginal entropies bipartite systems
site:arxiv.org quantum marginal problem maximum linear entropy minimum global purity given quantum marginal Renyi2 Hilbert Schmidt bipartite state
site:arxiv.org tight bounds global purity given local purities square root reduced density matrix Hilbert Schmidt subadditivity finite dimension generalized state
site:arxiv.org "linear entropy" state marginals lower bound purity sqrt Tr rho_AB^2 >= dimension independent sharp
site:arxiv.org quantum entropy minimum purity fixed Hamiltonian expectation passive states inverse purity energy bound ground state occupancy marginals
site:arxiv.org "minimum purity" "fixed energy" purity density matrices maximum mixedness given excitation energy bound harmonic oscillator Gibbs cooling
site:arxiv.org quantum thermodynamics bound energy cost of low purity hidden signal correct energy gap compression entropy finite rank concentration fidelity
site:arxiv.org linear entropy triangle inequality energy ground-state population purity trace of reduced density matrices minimum norm hidden subspace leakage
site:arxiv.org Rényi entropy order 2 tight subadditivity dimensions classical quantum minimum joint purity Audenaert Appel 2026
site:arxiv.org Audenaert "subadditivity" q entropies Schatten norms norm rho_A + norm rho_B 1 2007
site:arxiv.org "dimensionally sharp" subadditivity purity continuous dimension sharp bounds Morelli Huber 2 linear entropy 2026
site:arxiv.org "energy-constrained" subadditivity linear entropy quantum entropies Audenaert fixed energy thermal entropy Renyi
site:arxiv.org "minimal purity" energy constrained oscillator states purity uncertainty relations Dodonov harmonic oscillator minimum energy given purity
site:arxiv.org energy cost of purity harmonic oscillator non Gaussian passive state purity bounded mean occupation linear decreasing optimal distribution
site:arxiv.org quantum "minimum purity" fixed energy passive states generalized Gibbs second Renyi maximal entropy mean energy oscillator probabilities linear
site:arxiv.org charge conserving hidden information quantum system zero energy degeneracy measurement record degenerate Hamiltonian communication energy cost symmetry thermodynamics
site:arxiv.org unrelated spectating charge superselection hidden coherent transfer degree freedom energy cost orthogonal signals vacuum probabilities degeneracy
site:arxiv.org "energy constraint" "purity" hidden communication channel energy eigenvalues quantum prepare and measure energy cost communication information arbitrary states vacuum levels degenerate
site:arxiv.org maximal Rényi entropy at fixed Hamiltonian average energy generalized Gibbs state exact finite rank cut-off order two quantum
"purity" "marginal" "energy" optimal bound global purity marginal energy second Rényi entropy fixed marginal state Hamiltonian
"linear entropy" "energy constraint" conditional linear entropy subadditivity quantum bipartite minimum purity fixed marginal and average energy Hamiltonian other
"purity" fixed marginal "minimum purity" quantum bipartite Hilbert-Schmidt norm prescribed marginal probability matrix transportation coupling norm nearest product
site:arxiv.org "minimum" "purity" harmonic oscillator "Dodonov" purity bounded uncertainty relation states diagonal finite Fock minimum purity fixed entropy
site:arxiv.org "purity-bounded" uncertainty harmonic oscillator mixed states optimal purity dependence purity covariance distribution Dodonov Bastiaans minimum
"fixed energy" "minimum purity" oscillator quantum maximum entropy purity thermal fock distribution Dodonov Renyi2
site:arxiv.org Rényi 2 free energy minimization Gibbs linear spectrum positive part equilibrium density matrix truncation variational 2 quantum many body
site:arxiv.org quantum Gibbs state variational Rényi ensemble mean energy constraint cut-off distribution Purity Gibbs generalized 2-Renyi
site:arxiv.org maximum Rényi entropy second order mean energy finite support probabilities quadratic entropy Hamiltonian cutoff power law distribution finite dimension
site:arxiv.org quantum information "energy" "subadditivity" linear entropy entropy cone one fixed marginal Hamiltonian constraint 2026 Huber purity
site:arxiv.org minimum sum probability convex function fixed collision probability one large rest equal Berry Sanders entropy maximum generalized third derivative sign
site:arxiv.org "Bounds on general entropy measures" Berry Sanders convexity f entropy fixed purity tight eigenvalues one large
site:arxiv.org extremal distribution "index of coincidence" fixed Shannon maximum one large probability Harremoes Topsøe Rioul entropy general
site:arxiv.org optimization sum prescribed first two moments third derivative negative quadratic Hermite majorization extremal probability vector one large equal finite dimension
site:arxiv.org Rényi "marginal" "purity" max energy entropy joint state Hilbert Schmidt conditional energy constraint exact linear entropy bipartite
site:arxiv.org minimum purity energy hamiltonian passive states "Rényi" truncated Gibbs ensemble variational free energy truncated Hamiltonian powers
site:arxiv.org second "Rényi" Gibbs ensemble "cutoff" efficient Hamiltonian thermal states finite temperature tensor network positive parts maximal entropy
site:arxiv.org optimal coupling joint probability matrix minimum squared probabilities transportation Rényi entropy marginal distribution positive part quadratic regularization
site:arxiv.org "linear entropy" "subadditivity" tight quantum marginal finite bipartite Morelli Appel Reitzner minimum global positivity 2026
site:arxiv.org "entropic inequalities" marginal linear entropy exact entropy cone Huber maximal mixedness Schatten bipartite 2025 2026
~~~
