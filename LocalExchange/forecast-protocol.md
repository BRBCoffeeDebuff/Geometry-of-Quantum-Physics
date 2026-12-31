# 60J · Can one prediction error bound both blurred readings and a wrong energy ladder?

31 December 2026 UTC · [Source ce17c02d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ce17c02d6b19041d0be8cfc9a7402c1736dbfaca) · [Plan](../RESEARCH_PLAN.md)

## Claim under review

The [extra contact](cross.md) assumed exact conservation and projective meters. Instead let the input be randomized to the maximally mixed state on average, write down a forecast for the final sum before an independent random choice of a calibrated resonant operation, and use the same local meter effects on each trial. Compare the squared forecast error with the intrinsic uncertainty of the local meters and the distance of their first moments from a common affine clock law. Can this still work with hidden clock multiplicities? Do not assume a specific first instrument or equality of its law to the last one.

## Prior screen

- [Massar, Eqs. 7–8](https://arxiv.org/pdf/quant-ph/0703036#page=2), [PRA 76, 042114](https://doi.org/10.1103/PhysRevA.76.042114), gives the positive operator for intrinsic dispersion of a generalized measurement. [Venkatesh, Watanabe and Talkner, §3](https://doi.org/10.1088/1367-2630/16/1/015032) and [Watanabe et al., §III](https://doi.org/10.1103/PhysRevE.89.052116) study two generalized energy measurements, including sums of independent error variances. [Janovitch and Landi, theorem at Eq. 7](https://doi.org/10.1103/PhysRevA.105.022217) optimize a predictor of observable change from a measurement record. Here the forecast is arbitrary, the final measurement is fixed and a concealed intervention is randomized after the forecast.
- [Li, Zou and Hsieh, Eq. 10](https://arxiv.org/pdf/1912.09492#page=3), [PRL 124, 160502](https://doi.org/10.1103/PhysRevLett.124.160502), and [Moudgalya and Motrunich, Eq. 23 and § on previous methods](https://arxiv.org/pdf/2302.03028#page=12), [PRB 107, 224312](https://doi.org/10.1103/PhysRevB.107.224312), use singular gaps and kernels to identify conserved operators. Compare [Qi and Ranard](https://doi.org/10.22331/q-2019-07-08-159) on full correlation matrices. Use the established methods to test an operational scalar loss, including the noise term and the possibility of extra conserved quantities. Accessible literature only. No claim of priority.
- [26M §2](../Fields/energy-proof.md#2-which-frequencies-share-one-constant) already shows that equality of separate energy distributions allows independent random increments, even with many converters. Check same-run predictions instead.

## Tests

Compare direct joint outcome probabilities with an operator decomposition and a gap computed independently from calibrated unitaries. Use two three-level clocks, a held-out unresolved multiplicity, sharp affine, nonlinear, noisy and noncommuting effects. Test weaker randomization, a fixed contact, a disclosed choice, deficient preparation and meter memory. Fail on any excess above $10^{-9}$ under the assumptions. Give a bounded-error test for the sum and a clear calibration limit. Ordinary quantum theory supplies the probability law. A classical comparison on diagonal labels should be shorter.

## Search log

~~~text
site:arxiv.org unsharp measurement two point work POVM difference variance additive noise maximally mixed state moment operators measurement error Lüders two point measurement energy
site:arxiv.org generalized two projective measurement quantum work second moment POVM noise unsharp measurements quantum fluctuation theorems Talkner
site:arxiv.org intrinsic noise POVM moment operator approximate sharpness second moment variance Ozawa Busch Massar repeatability sequential measurements POVM
site:arxiv.org conserved quantities quantum circuits local observables measurement charge inference commutator Gram matrix local integrals motion correlation matrix conserved quantities nullspace quench
site:arxiv.org local conservation laws Dirichlet form quantum channel random unitaries Poincare inequality fixed point subalgebra trace spectral gap noncommutative
site:arxiv.org measurement conservation additive observable sharpness energy change two time measurement initial maximally mixed Schmidt symmetry instrument repeatability orthogonality noise operator
site:arxiv.org thermodynamics work fluctuations unsharp instrument estimation two time measurement energy error variance repeated measurements covariance universal measurements
site:arxiv.org quantum Hamiltonian learning quench complete Hamiltonian reconstruction energy conservation null space singular gap Li conserved quantities
site:arxiv.org conserved quantities common commutant inverse Hamiltonian local eigenoperators superoperator smallest singular value commutant matrix Moudgalya Motrunich
site:arxiv.org two-time measurement POVM second moment trace measurement error work difference maximally mixed rms noiseless Ozawa Busch 2014
site:arxiv.org Hamiltonian reconstruction nonunique parent hamiltonian local covariance matrix eigenstate Qi Ranard local conserved charge spectral gap
site:arxiv.org quantum instrument unknown predictor measurement noise nonselective maximally mixed input unsharpness variance law total variance ensemble sharpness POVM repeatability
site:arxiv.org "guessing" measurement choice hidden maximally mixed state decomposition quantum randomness intrinsic measurement uncertainty POVM side information variance untrusted
site:arxiv.org variance decomposition random unitary twirling channels measurement noise convexity intrinsic POVM postprocessing quantum variance conditional expectation fixed point
site:arxiv.org unsharpness POVM moments noise operator nonselective instruments sharpness Busch intrinsic noise measure randomization variance
~~~
