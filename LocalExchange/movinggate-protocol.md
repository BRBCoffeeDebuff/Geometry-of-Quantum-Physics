# 73G · Can one short observation certify the whole outgoing vacuum for the reversal test?

1 January 2027 UTC · [Source d3e99267](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d3e9926751730430cfee066699e9776879a22e94) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality

In [73F](blankmode.md), take the discarded system to be the entire optical field and the replacement to be the vacuum. Ask when a randomly selected short observation on a separate calibration arm suffices to lower-bound the full vacuum probability without a photon-number cutoff. Determine the best constant from passive single-photon response, including noncommuting settings. Test a clock circle, a specified finite recording and an unbounded time line. One setting is selected independently per launch, shared by **all** photons in the launch.

* [Rossi, Olivares and Paris, Eqs. (1–2)](https://arxiv.org/pdf/quant-ph/0405139#page=1), [PRA](https://doi.org/10.1103/PhysRevA.70.055801), already give the single-mode no-click effects. [Van Enk, Eq. (35) and following](https://arxiv.org/pdf/1705.09033#page=4), [PRA](https://doi.org/10.1103/PhysRevA.96.033834), integrates the detected single-photon wave over a finite time interval. Compare [61A's finite shutters](shutters.md) and [71V's matched counters](balancedquiet.md).
* [Ye, Lemma 1, Eqs. (5–6), Appendix A and Theorem 1](https://arxiv.org/pdf/2607.04186#page=2), preprint v2, December 2026, already identifies threshold silence with a symmetric tensor power for a finite-mode analyzer. It cites second quantization in Bratteli and Robinson, Ref. 37, and develops cross-click monotonicity. Use the silence formula as prior work. [Pallister, Linden and Montanaro, Eq. (6) and following](https://arxiv.org/pdf/1709.03353#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.170502), give the spectral-gap reasoning for randomized tests of a pure state.
* [Egidi and Veselić, Theorems 1.2, 1.4 and 1.6](https://arxiv.org/pdf/1609.07020#page=4), [Annales Henri Poincaré](https://doi.org/10.1007/s00023-020-00957-7), relate thickness and spectral restrictions to observability. [Barnett, Theorem 1](https://arxiv.org/pdf/2004.09643#page=3), arXiv version, treats ill-conditioned contiguous Fourier submatrices. Compare randomized wave observation [ZAMM](https://doi.org/10.1002/zamm.201500181). Different random ensembles must be distinguished. These results do not directly evaluate a joint optical memory return.
* Screened related and citing work where accessible, including subsequent detector and verification papers. Coverage for several was limited to abstracts or snippets. The optical and verification tools are established. Check the operational consequence for [the recovery test](blankmode.md) and where a finite observation fails. No priority claim.

## Predeclared comparison

Use the threshold photodetection law with vacuum environment, passive coupling and all removed modes counted. Compare the full symmetric tensor calculation with an explicit propagation into detected and lost outputs, plus diagonal temporal bin counting. Classical coherent pulses obey exponential silence at the transmitted intensity. Classical fields without a quantized input can be arbitrarily weak. Include vacuum, one photon, multiple photons together or apart, noncommuting effects, zero efficiency, missed polarization, settings correlated with emission and a pulse shifted outside a fixed window. Compare a quarter-period observation to a random one of four disjoint equal windows. Refine the numerical integration independently of the number of frequency components. No uniform claim from a finite matrix alone.

For one fixed three-arm test pick an ideal efficiency .8, coverage 1/4, a known minimum efficiency .78 and absolute missed click bias .0005. Use 73F's two-label example at vacuum occupation .90, acceptance .93, a one-photon residual, and repeat the detached label control. Compare 5,000 and 100,000 independent samples per arm (seed 73007). Require binomial simulations within five standard errors plus .0001. Use one-sided exact limits with .001 total error split equally, .002 acceptance and .003 return biases. Reject the specified model if the upper return limit is below the inferred minimum. A mathematical comparison fails for error above $10^{-9}$ on exact finite matrices. Record quadrature convergence separately. Give the precision cost of partial coverage. The physical coverage, isolation and detector model must be established separately.

## Search log

~~~text
vacuum population lower bound no click threshold detector single efficiency unknown photon number optical on off constraints
multimode photodetection "no-click" operator eigenmodes efficiency second quantization lower bound nonvacuum weight
quantum optical tomography randomly shifted time gate no-click photon probability temporal window sampling lower bound vacuum
finite time window photon detection "no click" bandlimited prolate eigenvalues efficiency temporal modes
random time shifts uniform gate time bins quantum key distribution detection efficiency mismatch averaging randomized assignment
randomized observability wave equation geometric control constant random sensor time average spectral observability GCC
continuous tight frame resolution identity time translates random optical gates vacuum detection bosonic Fock loss bound
general photodetection POVMs multimode spectral temporal filter photon click operator second quantization loss eigenvalue multimode no click
"vacuum probability" lower upper bound on-off detection photon statistics efficiency bound no click single detector arxiv
site:arxiv.org single photon weight "vacuum component" no click mean photon click probability detector efficiency bound
site:arxiv.org "vacuum" quantum state verification passive optical measurements single photon gap threshold detection random measurement
site:arxiv.org single photon detectors detection modes time bandwidth eigenvalues van Enk quantum measurement spectral modes
site:arxiv.org passive linear optics threshold detection POVM "tensor product" multimode no-click detector mismatch efficiency eigenvalues
site:arxiv.org quantum state verification coherent states vacuum threshold single detector mode tests spectral gap
random time bins gate selection photon detection security proof time shift equalization detection "efficiency" mode scrambling BB84
site:arxiv.org "quantum state verification" spectral gap homogeneous strategies verification operator pure state
quantum verification spectral gap pure state fidelity bound testing Pallister optimal quantum verification tutorial arxiv
site:arxiv.org multimode "no-click" detector passive photodetection single-particle subspace multiphoton tensor operator efficiency renner squashing
site:arxiv.org detect efficiency mismatch "randomly" detection time pinhole swaps detector multiphoton lower bound eigenvalues
site:arxiv.org QKD "at least one click" "smallest" eigenvalue threshold detectors efficiency multiphotons squashing
site:arxiv.org multilmode photodetectors "no click" normal ordering efficiency vacuum projection unbalanced multimode POVM
site:arxiv.org "no click" "efficiency" multimode optical Fock state detector product bound threshold quantum key
site:arxiv.org verification Fock states gap coherent state zero photons no click "vacuum" verification strategy continuous variable
site:arxiv.org quantum guessing no-click operator second quantization determinant photon counting Fock vacuum threshold photodetection efficiency
"Analytic properties of cross-click operators" Zhangdong Ye cites monotonicity threshold 2026 detector bounds photon number
"no-click" "symmetric tensor" photodetection arbitrary threshold linear optics theorem lower bound detection gap
"Optimal verification of entangled states" continuous variables spectral gap vacuum measurement fidelity estimation homodyne on-off detectors lower bound
"random" "vacuum probability" time gate efficiency-weighted no-click optical pulse threshold detector modes
optical detector random gates blind spots randomized observation uniform windows time-of-arrival tight frame vacuum verification photon pulses mathematical proof
site:arxiv.org Kovrijkine Logvinenko Sereda theorem thick sets concentration bandwidth interval translates L2
site:arxiv.org "least eigenvalue" arc partial Fourier matrix Slepian prolate condition number lower bounds Fourier restriction bandwidth submatrices
site:arxiv.org optical "vacuum" "randomly chosen" detection time slots gate efficiencies QKD vacuum projection bound verification
site:arxiv.org "How exponentially ill-conditioned are contiguous submatrices" Fourier Barnett prolate limit submatrices contiguous
site:arxiv.org periodic spectral inequalities torus Logvinenko Sereda thick sets scale-free estimates theorem
"lower bound" "probability of detecting" at least one photon uniformly random window detection modes quantum memory no click probability single photon tomography fidelity
"verification" "vacuum" "spectral gap" photodetection efficiency all optical vacuum verification any photon threshold untrusted memory
~~~
