# 46R · Does a mean energy and one clock test justify a sharp total?

30 December 2026 UTC · [Source aea9339](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aea933986775cc65964fd4d4d5792cdfbafbdefb) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[46Q](during-proof.md) assumed a whole energy budget on the accessible space. First isolate a stationary generator $H\ge0$, a known scale $E>0$, and a known upper bound $\langle H\rangle\le E$. Can we certify concentration of $H/E$ near one from the failure probability of a **single** relative time translation, without knowing its levels? The target metric is mean absolute difference from one. Do not assume the existence of a target eigenvalue.

* [Choi et al., Rodeo Algorithm, Eq. (2)](https://arxiv.org/pdf/2009.04092#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.127.040505)) gives exactly the conditional success filter used here. Random delays attenuate undesired eigencomponents in that algorithm. [46J](oneclock-protocol.md) cites the Ramsey measurement of energy characteristic functions and treats a meter whose **support** lies in the known interval, with both ends accepted. The present comparison accepts just the calibrated energy and removes the upper support bound.
* [Chau, Eq. (7) and its application](https://arxiv.org/pdf/1003.0726#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.81.062133)) uses absolute deviation from a median to constrain evolution speed. [Later Margolus–Levitin analysis, Lemma 1](https://arxiv.org/pdf/2305.10101#page=2) uses one-sided supporting lines to cosine. The usual speed-limit question bounds how fast states can separate. Here the desired direction is how little energy spread can hide near an apparently perfect comparison, against an unbounded positive tail.
* [Energy-constrained correlations, Eq. (26c)](https://arxiv.org/pdf/1905.09117#page=13) and [randomness from quantum speed limits, p. 2](https://arxiv.org/pdf/2506.14526#page=2) ([published version](https://doi.org/10.1103/bnrq-sp5w)) distinguish constraints on average energy or energy uncertainty in a different device test. [Araújo et al., p. 2](https://arxiv.org/pdf/1309.7976#page=2) ([NJP](https://doi.org/10.1088/1367-2630/16/9/093026)) explain the global phase obstruction to controlling arbitrary unknown operations. A bypass must be physically given.
* Checked moment bounds and filters, including [recent work on extreme points of moment sets](https://arxiv.org/abs/2606.21391). Convexification under one moment and the phase filter are prior tools. The narrow comparison is a sharp worst-case rate for this particular unbounded alternative with a mean cap. Access includes abstracts and preprints. No priority assertion.

## Registered comparison

1. Use a calibrated balanced reference to apply the stationary phase $e^{i\theta H/E}$ on one arm. Test the reference projection for $H=E$. Compare ideal certainty with arbitrary probability laws on $[0,\infty)$ with $\mathbb E X\le1$ and $\mathbb E|X-1|\ge D$, $X=H/E$. For one fixed angle up to a full turn, derive the infimum of failure and seek extremal laws. Compare known mean equality, uncertain calibration, absence of a bypass, negative energies, rare high levels, and a full turn. Keep exact support, absolute deviation and variance claims separate.
2. Check $D=.05,.2,.5,1$ with held-out $.13,.8$. Compare quarter, half, full and an optimized fixed delay. Test a discretized moment program without using the predicted law, a constructed family approaching any infimum, and explicit two-arm matrices. Refine the mesh and the maximum energy separately. Tolerances $10^{-9}$ on propagation and $10^{-6}$ for final continuous optimization when resolved. Retain discrepancies.
3. For $D=.2$ choose the best **fixed** angle from the mathematical lower envelope before computing sample sizes. Allow an independent mean cap of $1.01$ in the laboratory and .0002 absolute probability bias covering the reference, phase and readout. Target at most .01 error per direction with one pooled binomial decision. Compare shorter delays as sensitivity projections. Do not read the result as a derivation of the energy unit.

## Queries

~~~text
1 energy eigenstate certification mean energy single delay characteristic function quantum phase estimation energy deviation without gap Ramsey fidelity saturation spectrum aliasing nonnegative ground
2 site:arxiv.org verify eigenstate without gap energy probability distribution Hamiltonian energy measurement aliasing Ramsey spectroscopy controlled time evolution ground state energy certification
3 site:arxiv.org quantum speed limit Margolus Levitin energy above ground fidelity optimal characteristic function phase exact target equality energy survival amplitude
4 site:arxiv.org average energy known upper bound time translation amplitude quantum certification energy constrained preparation prepare measure black box oscillator quantum speed limit energy
5 site:arxiv.org certified eigenstate phase estimation mean energy positivity sharp energy unbiased phase wrap theoretical bound quantum energy spectroscopy rodeo algorithm
6 site:arxiv.org characteristic function stability mean absolute deviation distribution lower bound cosine mean energy positive Fourier maximal characteristic functions at one point extremal distribution
7 site:arxiv.org Hamiltonian eigenstate spectroscopy energy distribution tail error phase estimation unbounded spectrum alias sampling error rigorous estimate mean
8 site:arxiv.org Ramsey interferometry characteristic function energy statistics full phase controlled Hamiltonian ancilla work distribution phase detection energy scale normalization
9 site:arxiv.org maximum overlap energy eigenstates energy bandwidth without variance characteristic function quantum systems energy positivity measurement phase outcomes 2026
10 site:arxiv.org trust time evolution states energy spectrum speed limit theory device independent average energy witness 2026
11 site:arxiv.org rodeo algorithm eigenstate quantum energy filter cosine Choi Lee spectral weights random times excited state E E_obj original
12 site:arxiv.org state verification eigenstates time evolution certification unknown spectral gap quantum verification projection two energies sine squared
13 site:arxiv.org mean energy mass spectrum below cutoff semidefinite optimization quantum clocks survival amplitude bounded below Hamiltonians finite sampling energy expectation certification
14 site:arxiv.org bounds characteristic functions moments absolute deviation cosine concentration inequality convex hull probability moment problem Bertsimas Popescu
15 site:arxiv.org quantum device energy constraints upper bound mean energy transfer prepare measure signal time evolution expectation value quantum clock Ramsey 2025 witness
16 site:arxiv.org quantum time evolution global phases not observable controlled arbitrary unknown operations black box Araujo no-go time evolution
17 site:arxiv.org energy constrained eigenstate quantum verification characteristic function energy gap trigonometric inequality upper bound energy deviation filter resonance 2026
18 site:arxiv.org sharp moment bounds positive measures convex envelope minimax probability optimization finite support Richter two point Winkler  Bertsimas convex hull
19 site:arxiv.org extremal probability measures moment conditions Jensen inequality convex envelope Edmundson minimization two points
20 site:arxiv.org quantum speed limits extremal first moment positive energy phase Fourier relative amplitudes trajectory near saturation mean absolute deviation Chau time energy 2010 median deviation
21 site:arxiv.org average energy constraints optical quantum state measurement certification nonnegative Hamiltonian witness Van Himbeeck device independent energy distribution
22 site:arxiv.org quantum speed limit time delay phases certifying states average energy bound saturation 2026 optimal lower bounds trigonometric polynomial time evolution
23 "Margolus-Levitin quantum speed limit bound" Chau 2305.10101 doi 2023
24 "Correlations and randomness generation based on energy constraints" 1905 DOI
~~~
