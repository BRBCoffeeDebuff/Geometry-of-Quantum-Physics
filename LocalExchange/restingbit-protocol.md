# 65V · Can three resting readings price a hidden disturbance after writing?

31 December 2026 UTC · [Source caeeb81e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/caeeb81eee1d1aa21a77a048e570d0051659c3d7) · [Plan](../RESEARCH_PLAN.md)

## What has already been done

[65U](keptbit.md) needs the thermal conditional law of unseen states for each recorded bit. Drop that assumption on written launches. Separately measure a stationary sequence of three passive bit readings. Use only the probability of the central bit, a neighboring change and a change on both sides given that bit. What lower bound follows on the nonequilibrium free energy **inside** the written bit from one subsequent change probability? Try to attain the bound with a full reversible transition law, rather than an abstract random variable.

* [Aldous and Fill, §3.5 Eqs. (3.50)–(3.52)](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html) use an equilibrium autocorrelation. Here the conditional second moment of a hidden change probability is sought from three observations. [Prados and Brey, §3](https://doi.org/10.1088/1742-5468/2010/02/P02009) study a Kovacs memory response in master equations. [Degro et al., Fig. 1](https://arxiv.org/pdf/2612.26056#page=2), December 2026 preprint, relate peak response to memory energy in a linear system. Neither physical preparation is assumed here.
* [Dechant and Sasa, Eqs. (3)–(5)](https://arxiv.org/pdf/1804.08250#page=2), [PNAS](https://doi.org/10.1073/pnas.1918386117), bound response using relative entropy and a generating function. [Later multivariate theory](https://doi.org/10.1103/PhysRevX.11.041061) uses correlations to improve estimates. [Nishiyama, Theorem 1 and Proposition 1](https://arxiv.org/pdf/1907.00288#page=2) use the moments of both laws and give a binary equality case. Here the variance of the hidden change probability after writing is unavailable.
* [Hoeffding, Theorem 3, Eq. (2.8)](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf), [JASA 1963](https://doi.org/10.1080/01621459.1963.10500830), gives the bounded-variable variance-sensitive exponential comparison. Take the two-point extremal inequality and the variational entropy inequality as prior work. The scan had limited text indexing. Reprove what is needed. No priority assertion.

## Protocol before calculation

Use a stationary, reversible **discrete** Markov step for the full thermal state, including hidden variables. Test separately whether a continuous-time equilibrium chain could attain the same example. Assume binary passive readings and a reproducibly written zero. Compare actual hidden relative entropy with the bound and the relative entropy obtainable from the later bit alone. Include a broken readout that changes a hidden state. Check both directions of probability change. Test full joint probabilities, randomly generated reversible chains, boundary cases and an independent constrained numerical search. Use tolerances $10^{-10}$ for probabilities and $10^{-6}$ for optimization, refine the grid separately.

Target a central zero with probability 1/2 and equilibrium conditional change probabilities 1/8 or 1, in proportions 6 to 1. Prepare these subgroups equally on written launches. Test the null of hidden excess at most $.25 k_BT$. Use a fixed linear witness determined by those design values before drawing data. Sample two million independent thermal triples and two million independent written pairs. No deletion of invalid or late records. Seed 65022, adverse bias allowance .01 in the final dimensionless statistic. Aim at risk below .001 and state separately the work assumptions needed to interpret a violation.

## Fixed test after algebra, before simulation

Pair independent thermal triples and written pairs by index. Write $I$ for a resting central zero, $L,R$ for left and right changes relative to the middle, and $Y$ for a change away from the written zero. Set $a=1/8$, $\theta=(8/7)\log 6$, $M=12/7$, $A=(5-\theta(1-a))/(1-a)^2$. For each pair compute
$$
 I\left[\theta(Y-a)-\log M+1-.25
  -\frac{1+\theta((L+R)/2-a)+A(LR-a(L+R)+a^2)}M\right].
$$
Reject for a sample mean above .026. The witness includes all central ones as zero scores. Apply the most adverse valid score to invalid events and account for residual errors in the .01 budget. Use one independent experiment per index for the concentration bound. Other models, meshes and diagnostic scans do not enter this decision.

## Search log

~~~text
site:arxiv.org equilibrium correlations bound free energy initial perturbation response arbitrary time reversible Markov dynamics fluctuation response inequality relative entropy chi squared detailed balance
site:arxiv.org minimum free energy prepare nonequilibrium distribution from time dependent observations equilibrium correlation functions relaxations bound distinguishability hidden states
site:arxiv.org equilibrium autocorrelation nonequilibrium initial distribution response Cauchy Schwarz bound variance chi squared fluctuation dissipation initial state Markov chain
site:arxiv.org free energy bounds relaxation Mpemba effect variance of observable equilibrium correlations chi square divergence Markov dynamics hidden states
site:arxiv.org unknown non-equilibrium initial condition reversible Markov minimum entropy production relaxation bounds time dependent projected dynamics two observations
site:arxiv.org irreversible relaxation free energy initial distribution contrast bound Markov chi squared correlation matrix Chapman Robbins multivariate projection multiple observables
site:arxiv.org thermodynamic bounds improvements correlation coefficient Chapman Robbins equilibrium fluctuations multiple observables minimum relative entropy moments chi-square divergence Hammersley
site:arxiv.org detailed balance test equilibrium hidden Markov eigenfunction initial preparation "autocorrelation" response before after conditional variance FDT
site:arxiv.org conditional expectation Markov process reversible semigroup maximal correlation lumpability regression matrix autocorrelation deflation variance lag 2 prediction
site:arxiv.org "Fluctuation-response inequality" initial distribution relative entropy bound correlations trajectory 2025 2026 Dechant
site:arxiv.org hidden states conditional variance two sided past future detailed balance prior autocorrelation Markov equilibrium deviations dynamic heterogeneity exchange rates persistence four point fluctuations conditional joint
site:arxiv.org detailed balance three time probabilities Markov hidden equilibrium single molecule heterogeneity conditional past future independence lumpability
site:arxiv.org exact tight relative entropy lower bound change in expectation one variance bounded support Bennett binary divergence mean variance extremal distribution
site:arxiv.org "Kovacs" "memory" equilibrium relaxation bound Markov deviation free energy hidden temperature 2025 2026
site:arxiv.org "relative entropy" "Bennett" variance mean support sharp extremal moment upper bound two point distribution mgf
Bennett inequality exact mgf quadratic majorant bounded above variance two point variable Hoeffding theorem 1963 Bennett symmetric Theorem 3 Pinelis
site:arxiv.org bounded above variance "Bennett" two-point arithmetic distribution quadratic majorant moment generating Pinelis Hoeffding
site:arxiv.org "Memory Storage and Dissipation Select Maximal Kovacs Response" relative entropy 2026
site:arxiv.org three-time correlations detailed balance "lumpability" Chapman-Kolmogorov test projected state equilibrium spectroscopy
site:arxiv.org equilibrium three-time correlations hidden Markov memory conditional transitions detailed balance variance persistence single molecular reversible trajectories
Hoeffding 1963 probability inequalities sum bounded random variables theorem 3 2.8 variance upper bound (1963) pdf mean variance
"Fluctuation-response inequality out of equilibrium" doi Dechant Sasa PNAS
site:arxiv.org inequality Kullback Leibler divergence lower bound mean bounded observable Bennett given variance exact binary distribution data processing conditional
~~~
