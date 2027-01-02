# 62I · Can an unobserved static source stay empty if the receiver starts at its energy or above?

31 December 2026 UTC · [Source e64231e0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e64231e00d636d64f34b55211ab48c05e2f20be8) · [Plan](../RESEARCH_PLAN.md)

## Precise comparison

Take [62F's source](spectrum.md) with initial mean zero. The compression of the static generator to its orthogonal complement obeys $B\ge\Delta I$, $\Delta\ge0$. The coupling vector has norm $K>0$. Include continuous spectra. Ask for the best universal lower bound on return probability at one time, its long-time average, and a **finite** average over the absolute difference of two independent uniform delays. This involves one destructive measurement per fresh launch. Compare a resonant pair, a continuum and a receiver with frequencies on both sides of zero. Do not infer a permanent mark from absence at the source.

## Prior work and scope

* [Kostrykin, Makarov and Motovilov, Integral Equations Operator Theory, Theorem 2.4(i,iii), Eq. 2.15](https://arxiv.org/pdf/math/0302020#page=6) already bound rotation of the lower spectral subspace for an off-diagonal perturbation, including ordered spectra meeting at a threshold. In one source dimension this gives the half-weight bound and its gap correction. Treat it as prior and derive the scalar case directly.
* [Facchi, Ligabò and Lonigro, J. Math. Phys. 62 (2021), Theorems 4.1 and 4.3](https://arxiv.org/pdf/1910.05957#page=13), [DOI](https://doi.org/10.1063/5.0013032), give a more general spectral analysis. [PRA (2026), bound states in a factorizable Friedrichs model, Eqs. 11–15](https://arxiv.org/pdf/2512.17207#page=3), [DOI](https://doi.org/10.1103/qvnj-zw99), counts negative roots by monotonicity. The isolated state and its effect on decay are established physics.
* [40K's review](../OpticalStates/persist-protocol.md) covers the Wiener and RAGE theorems and randomized observation times. [Malabarba et al., PRA (2014), Eq. 8](https://arxiv.org/pdf/1402.1093#page=3) uses purity of time averages. [Uniform quantum recurrence, preprint Theorems 1–3](https://arxiv.org/pdf/2612.09541) studies returns of approximants. Positive Fourier kernels, spectral averaging and the triangle inequality are standard. Check specifically the finite difference-of-times test and simultaneous sharpness over allowed compression spectra at fixed coupling and lower edge. Selective search and citation following only. No priority claim.

## Controls before computing

Units $K=\hbar=1$. Compare $\Delta=0,1,2$. Expect a universal mean return floor of at least 1/4 even at zero gap. Look for a continuum sequence approaching the floor, respecting the compression constraint and holding $K$ fixed. Check a finite resonant pair at a complete transfer time. Use the signed infinite chain of [62F](spectrum.md#independent-continuous-spectrum-check) as an alternative at delay range 80. Independently evaluate the time integral, positive frequency kernel, finite matrix exponential and root with precision and grid refinement. Aim for $10^{-9}$ on exact identities. Attempt to break the result with sharply selected times, a finite recurrence and an omitted lower mode.

For the finite test use 2,000 independently prepared launches, with delay $|U-V|$ from independent uniform draws on $[0,80]$ per launch. Include all recorded returns, losses and ambiguous events. Fix an absolute bias allowance of 0.02 and sampling radius 0.05 on return. Reject the one-sided model only for a strict shortfall after allowances. Time-integral nodes are not data. Standard coherent dynamics supplies all wave probabilities under the assumed readout.

## Search log

~~~text
site:arxiv.org Friedrichs Lee model vacuum decay bound state population trapping excited level below threshold residue asymptotic survival
site:arxiv.org bound states threshold Friedrichs model self energy non-decay trapped population residue 2026 bath bound states
site:arxiv.org survival probability lower bound overlap eigenstate gap energy bound half decoherence atom reservoir below band bound state general
site:arxiv.org off diagonal perturbation gap tan two theta theorem Davis Kahan spectral subspaces exact norm rotation
site:arxiv.org "bound state" atom reservoir isolated pole residue "survival probability" half emission band gap quantum optics population
site:arxiv.org Wiener theorem spectral point measure RAGE survival average time decay
site:arxiv.org probability return quantum walk half line boundary defect bound state survival single impurity spectral density tight binding
site:arxiv.org "singular Friedrichs-Lee" Hamiltonians spectral theory eigenvalues spectral characterization
site:arxiv.org "triangular" survival probability bound positive Fourier Fejer function time averaged spectral quantum dynamics Wiener
site:arxiv.org Fejer kernel quantum return probability finite time bound density purity time average triangle Fourier probability squaring positivity
site:arxiv.org triangular window positive Fourier transform survival probability bound spectral measure quantum recurrence minimum return peak 2026
site:arxiv.org Jaume Ruseckas decay threshold bound state non-Markovian population decay single emitter band residue below optical waveguide
site:arxiv.org "bound state" asymptotic survival probability qubit Ohmic environment "1/4" threshold energy population photo band gap
site:arxiv.org emitter bound state outside band gap survival probability self energy residue dynamics tight binding semi infinite chain spontaneous decay single mode Longhi
"Spectral properties of the singular Friedrichs-Lee Hamiltonian" doi 2021
"Bound states and decay dynamics in N-level Friedrichs model" DOI
site:arxiv.org emission "bound state" Guo Decoherence residue "Z" trapped population survival probability J(omega) steady state eigenstate exponential
site:arxiv.org "triangular" "survival probability" quantum dynamics average time window Fejer kernel suppression sharp bounds 2612.33926
site:arxiv.org transition probability uniform lower bound Wiener finite time probability spectral measure atoms Fejer minimum sinc return
"generalization of the tan 2" Kostrykin DOI theorem 2003
site:arxiv.org population trapping overlap survival lower bound bound states subradiance "band edge" negative energy bound state localized modes waveguide 2026
Kostrykin Makarov Motovilov "A generalization" 2 theorem DOI spectral operator theory 2005 gap tan
site:arxiv.org positive time average survival probability energy eigenstate overlap lower bound memory triangular Fejer decoherence survival quantum revivals 2025
site:arxiv.org variance width quantum survival average two independently sampled times difference fidelity purity Gaussian time average 1402.1093
~~~
