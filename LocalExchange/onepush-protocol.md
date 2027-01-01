# 72W · Can a single finite push certify the physical energy per clock step?

1 January 2027 UTC · [Source cae72cd4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cae72cd4516062e85b0594f484856d954a67e1e2) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Take the [72V oscillator with possible hidden multiplicity](onefrequency.md). Its measured clock K and an independently defined calorimetric energy H need not be proportional. Require a Gibbs preparation for H, stationary for K. Compare the mean energy change in a **single nonzero displacement** with statistics of clock differences for it and its controlled inverse. Seek an equality condition forcing a fixed energy step on every transition of the visible oscillator. Try to hide a parity-dependent energy cost in a second register. Keep the energy unit and temperature independent of timing. Check that a finite comparison can bound the fraction of failures without requiring an unbounded exponential sample mean.

## Prior work and decision

* [Talkner et al., Eqs. (35)–(37)](https://arxiv.org/pdf/0803.2808#page=6), [PRE](https://doi.org/10.1103/PhysRevE.78.011115), already give the oscillator's work statistics. [Two-measurement work formula](https://doi.org/10.1103/PhysRevE.75.050102) and [Kawai et al., Eq. (5) and discussion of coarse graining](https://arxiv.org/pdf/cond-mat/0701397#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.98.080602), relate work, reversal and lost information. [Parrondo et al., §4, Eq. (39)](https://arxiv.org/pdf/0904.1573#page=12), [NJP](https://doi.org/10.1088/1367-2630/11/7/073008), give a quantum relative entropy identity. Here the work is the mean change of H in a cyclic unitary and the reverse is the adjoint applied to a fresh preparation.
* [Kim et al., Eqs. (1)–(3)](https://arxiv.org/pdf/2003.04166#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.125.140604), optimize an antisymmetric score minus its negative exponential for entropy production. See [subsequent estimation work](https://arxiv.org/abs/2303.02901) and [rare-event sampling](https://arxiv.org/abs/cond-mat/0603185), arXiv versions consulted. The variational inequality, logarithmic ratio at equality and fluctuation relation are established. Use a fixed score of the clock difference and ask about the resulting algebra of **all** pulses.
* [Stone–von Neumann with multiplicity, Theorem 4](https://arxiv.org/pdf/math-ph/0511030#page=12), [published lectures](https://doi.org/10.1007/3-540-32579-4_3), gives the commutant structure. The step to check is whether equality for one push gives commutation with the entire displacement family once the independently observed clock rotation is imposed.
* Initially screened an infinitesimal heat or displacement comparison. [Isoperimetry, Eq. (8)](https://arxiv.org/pdf/1606.08603#page=4), [JMP](https://doi.org/10.1063/1.4974224), [conditional de Bruijn identity, Theorem 1](https://arxiv.org/abs/1706.00440), [CMP](https://doi.org/10.1007/s00220-017-3082-8), [meta log-Sobolev, Theorem 1](https://arxiv.org/pdf/2311.09572#page=9), [AHP](https://doi.org/10.1007/s00023-024-01487-2), and [later multimode work](https://arxiv.org/abs/2610.28902), 2026 preprint, already give related Gaussian extrema. Prioritize the finite-size comparison which avoids an additional derivative. Also searched sum rules, hidden dissipation, quantum jumps, thermal state characterization and partial fluctuation relations. Access was limited to snippets or abstracts for some sources. No assertion of novelty.

## Before testing

Use a visible oscillator with clock step one, a two-valued hidden register and physical inverse temperature one in chosen units. Set the candidate dimensionless energy per step to $b=\log 2$. The visible number probabilities are $2^{-n-1}$. The hidden conditional probabilities are .9 and .1 for all n in the reference, exchanged on odd n in the alternative. H is minus the logarithm of the corresponding joint probabilities up to a constant. Keep all clock data, including offsets, fixed. The register remains unchanged by the push. Check the standard quantum comparator which sets H proportional to the clock on each connected ladder. An ordinary modal wave reproduces the transition intensities. Thermality and the work reading require separate assumptions.

Exponentiate displacements at strengths .5, 1 and $\sqrt2$ in dimensions 16, 32, 64, 128. Test a kick with the wrong proposed b and a zero push. Compare directly summed energy changes, the independent oscillator formula and a calculation from the forward and reverse log probability ratio. Require $10^{-9}$ finite identities and $10^{-6}$ convergence at the largest cutoff. Include a small degenerate-clock matrix with a non-diagonal H, and a control where a pulse commutes with the correction but the clock does not. Check the effect of capping or discarding the score outside the central range of step differences.

At primary $\sqrt2$ use a registered score equal to $bk$ on clock changes $|k|\le4$, zero outside. Include all trials. Compare the resulting nonnegative residual for the two specified models using their predicted midpoint. Independent ensembles of 500,000 forward clock, inverse clock and calorimetric readings, seed 72023, with 5,000 as a pilot. Seek risk below .001 per specified case by Chebyshev under absolute bias .02 in the final scalar. Require agreement to five standard errors plus .0001. Assess the bound on per-transition errors of at least one thermal energy. No other settings select this rule. Check gain, total work, clock scale, gate inverses, energy-temperature units, readout saturation, omitted work by the controls, losses and unobserved heating independently.

## Search log

~~~text
quantum harmonic oscillator displacement work entropy production minimum thermal Gaussian fixed mean photon number relative entropy Fisher information displacement
site:arxiv.org thermal quantum states minimize displacement Fisher information divergence based isoperimetric inequality Gaussian entropy power heat flow Bosonic
site:arxiv.org bosonic divergence based quantum Fisher information isoperimetric entropy photon number thermal Gaussian optimizer displacement channel log Sobolev
site:arxiv.org quantum de Bruijn identity divergence based quantum Fisher information minimum fixed energy bosonic thermal states conditioning memory entropy production
quantum Fisher information Kubo Mori displacement minimum thermal distribution mean photon number log 1+1/n quantum isoperimetric inequality
site:arxiv.org bosonic passive state minimum entropy gain additive noise one mode fixed entropy De Palma Trevisan Stam inequality thermal equality
site:arxiv.org quantum entropy production minimum Gaussian state fixed covariance displacement heat flow conditional entropy power inequality quantum memory beamsplitter
site:arxiv.org entropy production bosonic quantum diffusion semigroup Fisher information sharp isoperimetry minimizer thermal 2026
site:arxiv.org weak cyclic displacement work thermodynamics oscillator f sum rule thermal equilibrium log mean frequency detailed balance Kubo Jensen
site:arxiv.org inequalities over Bogoliubov Duhamel inner product quadratic fluctuations Brooks Harris Falk Bruch criterion excitation sum rule single spectral mode equality
"thermal" "Fisher information" bosonic diffusion fixed average photon number "log" quantum isoperimetric heat semigroup 2025
site:arxiv.org "Fisher information" "thermal state" minimum Gaussian heat semigroup log Sobolev bosonic entropy photon number inequality contractivity
site:arxiv.org bosonic quantum Ornstein Uhlenbeck log Sobolev inequality optimal thermal number lowering operator log sum inequality entropic inequalities
site:arxiv.org quantum Fisher information entropy production thermal eigenoperators lowering criterion entropy photon number log-sum bosonic isoperimetric inequality
site:arxiv.org isoperimetric inequality constrained minimum output entropy one mode phase covariant Gaussian channels De Palma log n thermal entropy rate
site:arxiv.org quantum Fisher information divergence based displacement modes bounded photon number Holevo thermal state entropy power isoperimetric multimode conjecture
site:arxiv.org quantum Gaussian state minimizes relative entropy displacement for fixed entropy non Gaussianity curvature displaced state
site:arxiv.org Gibbs state oscillator commutator inequalities temperature bound oscillator strength sum Jensen single line saturation Hohenberg Mermin Wagner Bogoliubov
site:arxiv.org "Falk-Bruch" inequality thermal double commutator lower bound variance harmonic oscillator Jensen equality energy spectral distribution
site:arxiv.org thermodynamic uncertainty relation time reversal logarithmic ratio Jensen saturation entropy production current detailed balance quantum response oscillator strengths
"log-sum inequality" coarse graining entropy production equality rates stochastic network reverse flux Schnakenberg
site:arxiv.org entropy production log sum inequality coarse graining quantum transitions hidden entropy stationary quantum Markov jump processes rates
site:arxiv.org quantum response sum rule Jensen frequency equilibrium Kubo Duhamel variance commutator bound oscillator temperature
site:arxiv.org "Bogoliubov" "Falk-Bruch" inequality expectation generalized unbounded thermal reversal equilibrium Ginibre inequality
site:arxiv.org bosonic entropy production equality entropy production vanishes Spohn oscillator constant temperature jump thermal state condition
site:arxiv.org modular eigenoperators Gibbs energy differences equality relative entropy production quantum detailed balance logarithmic Sobolev
site:arxiv.org quantifying entropy production transition probabilities relative entropy chain rule forward backward reversible measurements coarse graining conditional Kawai Parrondo Van den Broeck
site:arxiv.org thermodynamic bound energy-weighted sum rules double commutator inverse temperature coth Bogoliubov quantum variance tanh
site:arxiv.org coarse grained work distribution entropy production equality relative entropy Crooks forward backward sufficient statistic work distribution Kawai quantum two point measurements
site:arxiv.org fluctuation theorem coarse-grained work sufficient statistic dissipation saturation Crooks quantum work equality partial measurement energy degeneracy
site:arxiv.org thermodynamic inference exact saturation entropy production coarse grained currents equal affinities equality condition no hidden dissipation
site:arxiv.org "coarse graining" entropy production equality condition sufficient statistics work fluctuation theorem conditional probabilities log sum
site:arxiv.org inference affinity entropy production observed flux hidden transitions log-sum rates equality tightly coupled molecular motors
site:arxiv.org loss of entropy production coarse graining work partial energy quantum fluctuation theorems two-point measurements Landi
site:arxiv.org oscillator displacement transition amplitude ground generalized Laguerre polynomials displacements photon number transitions trapped ion formula vacuum
site:arxiv.org displacement bosonic tomography single displaced thermal state recover distribution energy work transitions diagonal Laguerre nonzero transitions
site:arxiv.org "variational" entropy production "Donsker" "exponential" optimal estimator dissipation current fluctuation theorem equality antisymmetric
site:arxiv.org thermodynamic inference exponential tilt variational equality thermodynamic uncertainty entropy production current underdamped Kim stochastic
site:arxiv.org "Donsker-Varadhan" "entropy production" fluctuation theorem f divergence machine learning equality d x current neural
site:arxiv.org Jarzynski equality variational bound reversible exponential equality saturation dissipation fluctuating work inferred observables quantum transitions
site:arxiv.org quantum fluctuation theorem thermodynamic inference partial current fluctuation theorem tight coupling energy charge particle number entropy production zero
site:arxiv.org "higher-order thermodynamic uncertainty" bound cumulant generating function entropy equality proportionality conditions
site:arxiv.org Gaussian quantum oscillator displacement commuting unitaries phase space circle generates all displacements Weyl twirling commutant
site:arxiv.org modular group eigenoperator uncertainty relation equality detailed balance Bohr frequencies physical temperature energy from quantum clock KMS
site:arxiv.org variational representation entropy production f-divergence fluctuations exponential "neural" NEEP relative entropy equality Kim machine learning
site:arxiv.org "thermodynamic inference" "variational" Jensen entropy production exponential bound equality Otsubo Manikandan
site:arxiv.org "exponential" higher-order thermodynamic uncertainty relation Dechant Sasa scaled cumulant generating function equality
site:arxiv.org thermodynamic inference entropy production optimal variational representation jump process entropy neural estimator exp negative equality hidden
site:arxiv.org Crooks theorem quantum unitary reverse two point transition probabilities inclusive work Jarzynski relative entropy Gibbs Kawai quantum
site:arxiv.org saturation thermodynamic uncertainty relation conditional relative entropy current quantum measurement displacement heat energy ratio equality 2026
site:arxiv.org "work" displacement equilibrium Hamiltonian spectrum rigidity Jarzynski equality inverse fluctuation theorem Gibbs reconstruction thermal boson
site:arxiv.org heat cost displacement phase space conserved observable commutes with all displacements commutant irreducibility CCR Weyl Stone von Neumann
site:arxiv.org "tight coupling" entropy production work currents hidden statistics equality frequency affinity transitions quantum clock Hamiltonian
site:arxiv.org force oscillator work characteristic function Jarzynski quantum work average exponential reverse protocol energy transfer deviations truncated oscillator
~~~
