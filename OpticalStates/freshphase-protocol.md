# 53Z · What if each stage can change its rule?

30 December 2026 UTC · [Source ac2893f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac2893f3ba8b6bb66a044002c382c95ff87baad5) · [Plan](../RESEARCH_PLAN.md)

## Minimal test

At each of $r+1$ stations choose an independent uniform phase from an even grid of $K\ge4$ values. Each station sees only its own setting and the incoming label, and may send at most one of $d_i$ labels forward. Allow arbitrary station-specific probabilistic encodings and shared randomness independent of settings. The last station reports a number in $[-1,1]$. Seek the largest expectation of report times cosine of the sum minus a fixed reference. Seek an exact bound at least when each $d_i$ divides $K$, and check what breaks when they do not. The continuous uniform limit is a useful comparison. A coherent two-arm wave or path qubit has mean report equal to that cosine, hence score $1/2$.

## What already exists

* [Trojek et al., Eq. (1), p. 2 immediately after Eq. (4), Eqs. (5)–(6) and Table I](https://arxiv.org/pdf/quant-ph/0502066#page=2), [published experiment](https://doi.org/10.1103/PhysRevA.72.050305). Task B weights the uniform input by $(\pi/2)|\cos\sum X|$ and asks for its sign. Thus its fidelity is **exactly** $\pi/2$ times our continuous score at reference zero. With one bit per link their classical fidelity $(2/\pi)^r$ and quantum $\pi/4$ already give the corresponding comparison. Do not claim it anew. [Galvão, modulo four problem](https://arxiv.org/pdf/quant-ph/0106121#page=2), [published](https://doi.org/10.1103/PhysRevA.65.012318), uses promised inputs.
* [Sequential modulo task, Definition 2 and Theorem 1](https://arxiv.org/pdf/1501.03505#page=3), [published](https://doi.org/10.1103/PhysRevLett.115.120404), concerns exact computation with a promise. [Communication networks, Fig. 1](https://arxiv.org/pdf/1505.01736#page=1), [published](https://doi.org/10.1103/PhysRevA.92.022351), supplies the network framework. [Smania et al., communication protocols](https://arxiv.org/pdf/1608.00434#page=3), [published experiment](https://doi.org/10.1038/npjqi.2016.10), already send a qudit through many stations.
* [Wu and Zhang, Proposition 1, Eq. (10)](https://arxiv.org/pdf/1810.10718#page=3), preprint version, has the squared sinc factor for discrete phase shifts in a large random array. Equal-arc phase quantization itself is standard. The remaining question is a sharp score against a general sequence of finite alphabet decisions on a finite independent grid. Citation tracing and indexed searches are selective. No claim to priority.

## Numerical and experimental checks

Primary design $K=12$, nine links of four labels, ten independent controls. Fix the cosine reference before testing to the center phase of nine consecutive three-point cells plus a final six-point cell, each cell beginning at zero. Use 4,096 independent launches, 1% one-sided, total protected bias 0.02. Include a loss model and the calibrated efficiency needed for power. Exhaust tiny cases to $10^{-10}$, compare complete probability propagation to a Fourier transfer to $10^{-10}$, allow Monte Carlo deviation 0.008 at $2^{18}$ launches. Hold out mixed alphabet sizes and a nondivisor. Break independence by leaking settings. Vary stage rules and include the exact escape for a large enough alphabet. This is a replacement for the previous apparatus proposals.

## Queries

~~~text
1 sequential communication complexity sum of phases continuous inputs cosine product single qubit communication Brukner Zukowski classical one bit bound sin pi memory
2 communication complexity distributed addition phase sum modulo continuous variables qutrit sequential d messages finite dimensional classical one bit bound cosine product quantum advantage
3 site:arxiv.org quantum communication complexity sum of angles cosine distributed continuous phase single qubit d level communication complexity Brukner Galvao
4 site:arxiv.org classical simulation sequential quantum communication complexity temporal correlations Fourier coefficients modulo sum messages d level phase sin
5 site:arxiv.org classical message dimension witness summation phases cos multicontinuous sequential GHZ distributed phase estimation modulo addition Galvao evenodd message entanglement
6 site:arxiv.org sequential single qudit communication problem temporal correlations memory classical finite messages modulo promise cosine phase complexity
7 site:arxiv.org 'Experimental quantum communication complexity' cosine sum phases extensions higher dimensional communication complexity communication qudit Trojan horse
8 site:arxiv.org 'Trojan' 'quantum communication complexity' cosine single qubit distributed task higher classical efficiency 2026
9 site:arxiv.org 'experimental quantum communication complexity' single photonic qubit higher-dimensional classical simulation modulo communication sequential temporal d classical limited memory trigonometric function
10 site:arxiv.org memory accumulation of phase multiple independent distributed phase estimation communication complexity Fourier bias stochastic matrices branching programs modulo streaming online sum random walk precision space lower bound
11 site:arxiv.org quantum temporal correlations communication sequential modulo d modulo m spin higher dimensional classical simulation GHZ counter
12 site:arxiv.org 'cosine' classical bound 'communication complexity' qudit phase problem multipartite one way quantum advantage sine angular discretization general d 2026
13 Trojek Schmid communication complexity problem B cos distributed phase generalization dit qudit message classical multi angular communication cost sequential dimension
14 classical memory simulation temporal quantum correlations modulo phase accumulation limited message sequential communication modulo phase error Galvao multi party temporal signaling Brierley
15 uniform quantization complex phasor arcs finite alphabet phase shift sine pi over M fading loss optimal quantization discrete phase shift array gain Fourier sinc
16 sequential qubit memory message classical simulation time correlations periodic function task classical finite memory weighted automata random branching programs lower bound random walk phase sum Fourier character sine modulo
~~~
