# 39R · Charge for the meter

29 December 2026 UTC · [Source 0b3b670](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0b3b670565e1372783a5daab10605eac4ee492cf) · [Ideal observation](gatecost.md) · [Endpoint model](meter-proof.md)

## Small question and prior results

For the coherent reversal, maximize the Fisher information in the readings of the endpoint model at fixed mean energy it adds to the outgoing field on a blank. Can splitting the job across many initially correlated pointers beat a single Gaussian one? Determine the work to realize the previously sufficient Gaussian precision with 15 and 16 coherent preparations.

* [38K, Eqs. (1) of the dynamics](meter-proof.md) and [of the energy calculation](meter-cost.md) give the scattering and energy. [Hotta, published Eqs. (38)–(45)](https://arxiv.org/pdf/0908.2674#page=19), [Yusa et al., published after Eq. (3)](https://arxiv.org/pdf/1109.2203#page=4) and [the regularization screen](meter-protocol.md) precede this question. [Fröb and Much, preprint, Prop. 5.2](https://arxiv.org/pdf/2611.17948#page=28) supply the ideal regional field bound. None of these by itself fixes the cost of attaining a specified fraction with this family of readouts.
* [Escher et al., PRL 109, 190404](https://doi.org/10.1103/PhysRevLett.109.190404), [Eqs. (8), (15)–(16)](https://arxiv.org/pdf/1207.3307#page=4) vary a purification to bound precision under phase diffusion. [Macieszczak, manuscript Eq. (10)](https://arxiv.org/pdf/1403.0955#page=4) bounds Fisher information under correlated Gaussian dephasing. An inverse-information sum is prior work. Here even the vacuum quadratures that act on the different probes can fail to commute. The quantity constrained is the radiated line energy, which weights the time derivatives of the pulses. Followed earlier and later indexed work on correlated noise, Gaussian estimation, quantum probes and local field metrology. Not all full texts were indexed. Query 10 gave no useful result.
* [Biagi et al., manuscript, opening operator and Theorem 1.1](https://arxiv.org/pdf/2005.06907#page=2) study the sum of a Laplacian and a fractional Laplacian. Treat the variational inverse, weak solvability and the boundary regularity problem as established mathematics. Also screened singular perturbations, logarithmic endpoint energy, signal processing and inverse covariance weighting. No claim of priority.

## Fixed comparisons

1. Keep the independent inputs, vacuum and amplitude convention of [39Q](gatecost-count.md). Allow a fixed finite bank of initially correlated probes of finite momentum variance, with conserved commuting momenta, independent of the field. Read the probes and independent ancillas only. No feedback to the line, no access to the outgoing field or hidden source record. Cost in $\hbar/\tau$ is the increase of free line energy for blank input. Compare the best single Gaussian pointer and arbitrary quantum readout of the bank. Keep the cost of optics, holding, a clock and the final record separate.
2. Fix the sufficient precision at effective strength 10.8, a specific receiver goal for the earlier cost. Compare 15, 16, 20 inputs and one earlier gate of four extra durations at 15. Hold out a shorter extension of one quarter duration before the pulse. Check an ideal timed weight, its 64-piece version, an elementary smooth weight and a false zero-work case. Test high and low prices, seeking at least a leading asymptotic or a counterexample. Record the gap between a result about Fisher information and one about the mean loss with any receiver.
3. Use distinct numerical bases or a residual enclosure against every admissible weight. Aim to bracket the 15 and 16 preparation energy thresholds to 5% relative width or better. Compare derivative energy with a separately measured noise variance on the same profile. Include deliberately wrong resource counting. Give a measurable calibration target and a failure condition. No fitted experimental data.

## Ledger

~~~text
1 quantum Fisher information bound dephasing phase sensing additive inverse Fisher information parallel noise entangled multi probe purification Escher Demkowicz covariance gaussian phase diffusion quantum metrology energy
2 site:arxiv.org optimal estimation displacement signal coherent amplitude probes Gaussian dephasing inverse QFI bounds continuous variable Fisher information Stam inequality energy arbitrary probes
2 site:arxiv.org quantum measurement backaction energy cost field measurement precision work gaussian pointer scalar field quantum information field probes
3 site:arxiv.org quantum regional fisher information cost measurement injected energy quantum field optimal local measurement smeared field Gaussian apparatus Hotta 2026
3 site:arxiv.org estimating amplitude with local probes bosonic field optimization work energy emitted position measurements dephasing information quantum sensors information Fisher
4 mixed order fractional half and ordinary Laplacian Dirichlet problems spectral boundary layer asymptotic energy singular perturbation (-Delta)^1/2 epsilon Laplace equation elliptic
4 optimal matched filter finite time interval colored power spectrum gradient energy constraint fractional derivative noise integral equation
5 site:arxiv.org Macieszczak fisher information bound Gaussian dephasing correlated noisy quantum metrology noise matrix inverse bound many qubits
6 site:arxiv.org Escher Davidovich phase diffusion purification noisy quantum fisher information upper bound 1 over 4 phase generator Fisher variance dephasing Escher
7 site:arxiv.org quantum field theory measurement energy cost precision measurement pointer detector backaction Hotta causality Fewster 2026 local quantum metrology gaussian instruments energy cost
8 site:arxiv.org singular perturbation interval mixed fractional local Laplacian regularity energy normalized fractional pde half laplacian convergence rate nonlocal diffusion vanishing laplacian
8 site:arxiv.org mixed local nonlocal torsion fractional laplacian plus Laplacian regularity Dirichlet higher regularity
9 quantum metrology multi mode Gaussian noise upper bound information matrix and energy dephasing finite variance Macieszczak Fisher information amplitude quadrature 2026
9 continuous variable optimal estimation noisy displacement quantum Fisher information additive noise Stam inequality energy constrained homodyne arbitrary input states
10 site:arxiv.org local quantum metrology information energy-cost measurement backreaction finite Gaussian field pointer minimum energy localization Fröb
10 site:arxiv.org energy cost injected measurement local quantum field optimal quantum Fisher information derivative coupling probing current dephasing
11 logarithmic divergence half Laplacian mixed elliptic dense membrane crack-tip elasticity small surface tension singular perturbation fractional |D| Schrodinger capacity high energy half order one dimension boundary layer inverse minimization
12 fractional local Dirichlet Laplacian boundary layer perturbation order one plus epsilon laplacian vanishing viscosity weak solution rate Dirichlet energy logarithm site:arxiv.org
12 site:arxiv.org Gaussian probe momentum displacement estimation optimal Fisher information Gaussian additive displacement noise Stam bosonic dephasing entangled squeezed 2025 2026
13 "Quantum Metrological Limits via a Variational Approach" 10.1103 equation 16
13 "Upper bounds on the quantum Fisher Information" Macieszczak Gaussian dephasing DOI
14 site:arxiv.org Laplacian plus fractional Laplacian mixed operators regularity boundary optimal exponent Dipierro Biagi Soave Valdinoci mixed local nonlocal
15 "energy cost" linear Gaussian probe measurement bosonic quadrature quantum Fisher information additive noise field "derivative" detector von Neumann precision displacement metrology quantum-limited Gaussian channel variance site:arxiv.org
~~~
