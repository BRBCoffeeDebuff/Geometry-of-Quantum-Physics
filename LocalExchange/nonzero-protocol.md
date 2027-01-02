# 87Q · Can any finite sweep empty the center on a positive fraction of the ensemble?

2 January 2027 UTC · [Source 0eb11082](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0eb1108213a48e99b6ef8c472d6ea8526b264222) · [Plan](../RESEARCH_PLAN.md)

## Prior and missing step

Fix $m\ge2$, positive gains, **any** $T>0$, the analytic detunings and prescribed links of Note 12. Use a density in the share simplex. Test the claim that the center retains positive power and each active port receives positive power almost surely. Check that each individual port varies. This would remove the exceptional-duration qualification for the ensemble in [87P](twoorders.md). The [earlier audit](../PhaseRouting/FollowUp/audit.md) proves analyticity and makes the zero-measure inference for a **nonconstant** component. It does not establish that premise for every duration.

* [Beauchard, Coron and Rouchon, Theorem 5(i), p. 12](https://arxiv.org/pdf/0903.2720#page=12), [CMP](https://doi.org/10.1007/s00220-010-1008-9), continue a Bloch ensemble in a complex frequency. This does not settle a specific constant output for several correlated frequencies. [Burgarth et al., Remark 14](https://arxiv.org/pdf/2111.08961), [Quantum](https://doi.org/10.22331/q-2022-06-14-737), discuss time-dependent strong-coupling limits. Decoupling a single detuned port need not prevent perfect transfer through the others.
* [Mityagin, Proposition 0](https://arxiv.org/pdf/1512.07276), [Mat. Zametki](https://doi.org/10.4213/mzm12620), is the last step once nonidentity holds. Search included spectroscopy, subsequent control papers, analytic scattering, Volterra estimates and large complex detuning. Several false hits on different ensembles. Public sources and selected passages only. The comparison left is a pole of the **constrained** rational frequency law with endpoint zeros of the links. No priority claim.

## Design

Prove or disprove nonidentity via a single complex detuning, with a compensating share and other frequencies bounded. This is a proof device only. For independent numerical checks solve the scaled differential equations directly, compare their central and leaf endpoint scaling as the imaginary parameter grows from 16 to 512, in 2, 3 and 8 branches. Primary 70/30, $T=4$. Reserve $T=8$, a weak gain, a different pole, disconnected and constant-coupling controls. Check smaller imaginary parameters against independent time slicing and step refinement (target .001 relative). Compare opposite sweeps, real large detuning and a real share grid. Require the final scaled ratios within .10 of the derived leading terms in valid cases. Retain any slow convergence. The physical readout remains continuous intensity. No finite resolution certifies exact zeros. Use a finite-threshold comparison on a controlled tie instead. Ordinary unitary waves have the same prediction.

## Search log

~~~text
site:arxiv.org exact controllability ensemble two level systems continuum detunings impossibility finite time analyticity Bloch equations Beauchard Coron Rouchon
site:arxiv.org finite pulse two level systems exact inversion all detunings analytic continuation no-go ensemble controls bandwidth transition probabilities
site:arxiv.org multilevel star time dependent bounded control robustness analytic parameter continuum inversion no go exact Landau Zener
site:arxiv.org frequency selective spin inversion pulses compact support reflection coefficient analytic scattering off-resonance exact zeros
site:arxiv.org "imaginary" detuning large parameter multi channel scattering growing exponential asymptotic transition amplitude Volterra Dyson
site:arxiv.org transfer matrix large spectral parameter Dirac Zakharov Shabat exponential type asymptotic transmission time limited support
site:arxiv.org Volterra Dyson transfer matrix imaginary large spectral parameter transformation operator first order system spectral asymptotics boundary coefficients Laplace
"exact" "ensemble controllability" two level detuning impossible finite time 2026 quantum spins Beauchard
"universal inversion" quantum robust control impossible exact pulse unknown detuning finite bandwidth no-go
site:arxiv.org "ensemble" "analyticity" exact control continuous parameter unitaries approximate controllability quantum 2026
site:arxiv.org "transition amplitude" large spectral parameter exponentially growing imaginary frequency endpoint Dyson tilted Hamiltonian quantum Zeno projective
site:arxiv.org finite time exact inversion robust control quantum ensemble bounds detuning bandwidth 2025
site:arxiv.org multilevel large detuning fast oscillations decoupling quantum Zeno strong coupling adiabatic theorem averaging finite times Facchi Burgarth theorem
site:arxiv.org analytic transition probabilities ensemble continuous distribution absence atoms coarea smooth density real analytic functions measure
site:arxiv.org Zeno dynamics "strong coupling" time dependent Hamiltonian decoupling theorem finite dimensional
"ensemble controllability" Bloch analytic extension theorem obstruction ensemble inversion continuum "finite time" SIAM
site:arxiv.org sensitivity analysis Bloch equations ensemble bounded pulses return frequency large detuning no exact inversion proof 2026
~~~
