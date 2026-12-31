# 46E · Can one missing signal constrain a joint wave?

30 December 2026 UTC · [Source 4ba98ab](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4ba98ab9313648ba9218ecadf81d8b0728272401) · [Plan](../RESEARCH_PLAN.md)

## Prior results and remaining question

Compare two independently prepared copies of the same unknown multimode source. Sum like modes and subtract like modes. Can a missing first-order event on the difference outputs determine the **form** of the joint quiet scan, even if no state matrix is assumed? What is lost if we never mix different physical modes?

* [Van Herstraeten and Chabaud, preprint, Theorem 1](https://arxiv.org/pdf/2609.29388#page=2) characterize single-mode Bargmann-entire operator rank by displaced minors. See [46C](oneabsent-protocol.md) for the exact overlap and the planar theorem on smooth zeros of Moroianu and Moroianu (Thm 1.3). [Chabaud and Mehraban, §4 and §4.3](https://arxiv.org/pdf/2111.00117#page=44) ([Quantum 6, 831](https://doi.org/10.22331/q-2022-10-06-831)) describe the target multimode representation and its factorization. Use these as established background.
* [Banchi et al., Thm 1](https://arxiv.org/pdf/1806.02436#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.121.250402)) reconstruct a fixed photon-number state from interferometers and counts. [Xiao et al., Eq. (4)](https://arxiv.org/pdf/2507.11204#page=1) ([PRA](https://doi.org/10.1103/qj9y-wk92)) give a construction of $d+1$ bases. [Weyl–Heisenberg measurements, §2 at Eq. (2.4), preprint](https://arxiv.org/pdf/2512.22111#page=3) and its Refs. 1 and 7 give the orbit test and optical motivation. These are standard ways to span the Hermitian matrices. Apply them to a local derivative of the log scan. Distinguish a lower bound on linear inversion from a lower bound on **all** tests.
* [Simon, Eq. (5)](https://arxiv.org/pdf/quant-ph/9909044#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.84.2726)) identifies reflection in one momentum with partial transposition. Use this as a deliberate counterexample. [Twin beams under passive mixing](https://doi.org/10.1038/srep26523) are standard Gaussian optics.
* Searched single and multimode versions, rank, phase reversal, zeros on complex lines, passive tomography, cited optical work and newer studies. Abstracts or indexed passages only for some papers, incomplete forward coverage. No priority claimed. The step to check is an operational route from **one unconditional null**, together with positivity of specified subevents, to joint factorization of the entire kernel. The joint amplitude need not factor between physical modes.

## Before the tests

1. Assume independent copies, Gaussian blank, inverse passive mixing of quiet settings, area and marginal rules. Use either smooth scans or the signs of [46D](oddtaps-proof.md) grouped across modes. Try a fixed network of weak taps with $d^2$ monitored outputs. Compare with separate taps. Give the conventional exchange-symmetry prediction and a classical mixture control. Look for failures of uniqueness, regularity and sensitivity at zeros.
2. Check an entangled Gaussian pair against its reflection by a direct truncated number calculation and independent quadrature of ignored taps. Resolve signs in complex directions as well as real ones. Check rank and completeness, including held-out dimensions 3–5 and a broken phase network. Target absolute errors below $10^{-9}$ for converged bounded probabilities. Refine quadrature and number cutoff separately. Retain false event probabilities.
3. Compare a paired coherent superposition with independent phase averaging between launches at the same number distribution. Fix amplitude ratio $1/2$, tap power .40 with absolute error .01, detector efficiency .94–.96, independent dark probability at most .0002 per output per window, residual probability error .004 per model including mode mismatch and source drift. Use monotonic bounds, no selection, one predeclared midpoint test at one-sided .01 for each direction. If intervals overlap, report failure. Simulations and planned comparisons only.

## Queries

~~~text
1 site:arxiv.org multimode Husimi pure characterization rank one differential minors multiple modes partial derivatives vacuum test Bargmann log pluriharmonic
2 site:arxiv.org quantum pure state characterization multimode bosonic Husimi function complex Hessian logarithm separability Bargmann rank positive
3 site:arxiv.org two copy multimode balanced beamsplitter difference mode one photon probability purity displaced Fock measurements 2026
4 site:arxiv.org passive measurements informationally complete projective bases d+1 dimensions construction tomography minimal bases weak phases informational completeness
5 site:arxiv.org minimal bases POVM direct measurements d+1 informational complete arbitrary dimensions explicit deterministic bases 2026
6 site:arxiv.org two mode squeezed vacuum partial transpose unphysical covariance passive mixing beam splitter Husimi subharmonicity determinant PPT criterion Gaussian coherent state partial time reversal
7 site:arxiv.org partial transpose indistinguishable optical number statistics wrong basis beam splitter squeezed thermal duality partial time reversal Gaussian phases
8 site:arxiv.org pluriharmonic smooth nonnegative function log pluriharmonic away from zero modulus squared holomorphic Bargmann entire rank one coherent optical amplitudes
9 site:arxiv.org difference mode purity quantum states two copy balanced multiport multimode photocounting Tomography direct single modes nonGaussian Bu 2026
10 site:arxiv.org multimode passive linear optics informational completeness state tomography single photon rotations multimode number resolving minimal Banchi 2018
11 site:arxiv.org Simon Peres Horodecki criterion continuous variables transpose partial reflection phase space mirror 9909044
12 site:arxiv.org two-mode squeezed vacuum partial transposition photon numbers after beam splitter duality optical negative probabilities thermal
13 site:arxiv.org two mode squeezed vacuum Gaussian state partial transposed photon number negative witness beam splitter entanglement test interference nonclassicality
14 site:arxiv.org multimode pure mixed rank heterodyne Q functions Van Herstraeten Chabaud displaced minor Husimi functions multimode Choi theorem
15 site:arxiv.org quantum effects equality finite bases D+1 informationally complete tomography qudit projective linear independent SU(d) operator frames unitary designs
16 site:arxiv.org multimode phase space density characterization pure states multimode Bargmann Segal coherent states holomorphic representation Chabaud Mehraban
17 site:arxiv.org density matrix from two-copy collective measurements optical projection rank coherence complete bases complex phases partial transposition states squeezed P function Q function
18 site:arxiv.org joint entangled state preparation principle generalized probabilistic theory Gaussian real vs complex quantum theory phase reference interference partial transpose nonlinear correlations
19 site:arxiv.org Laguerre generalized orthogonal polynomials generating recurrence parameter alpha roots upper bound Jacobi 18.12.13
20 site:arxiv.org informationally complete measurements Weyl Heisenberg orbit fiducial nonzero overlap covariant phase space finite d tight operator frame IC proof theorem
21 site:arxiv.org Naimark dilation linear optics implementation informationally complete POVM qubit tetrahedron polarization single photon optical trine tomography phase network
22 site:arxiv.org minimal IC single photon measurement multiport linear optics d^2 modes generalized measurements doubled 2025
23 site:arxiv.org Weyl covariant phase space informational completeness nonvanishing discrete finite dimensional Kiukas Carmeli rank one POVM
24 site:arxiv.org pure state tomography d2 outcomes minimal informationally complete measurement qudit photonic tetrahedral Stokes parameters optical qubit experiments four detectors
25 site:arxiv.org optimal tomography photonic states single measurement setting informationally complete POVM Naimark Banchi theorem d^2 output modes linear photon counting
26 site:arxiv.org several complex variables pluriharmonic log smooth nonnegative function zeros squared modulus holomorphic functions Moroianu extension lines
27 site:arxiv.org rank displaced Fock minors multimode after:2026-09-25 generalized Van Herstraeten Chabaud multipartite Bargmann kernel
28 site:arxiv.org holomorphic restriction along complex lines through a point smooth Forelli theorem holomorphic extension Hartogs separate analyticity uniform convergence
~~~
