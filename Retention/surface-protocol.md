# 31O · How many independent polarization responses could a surface certify?

28 December 2026 UTC · [Source f20ce08](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f20ce0804371542ae2c4445ab69784610417460b) · [The linear readout](cone.md)

## Prior work

Small claim to check. For a single resolved Compton ray from an unpolarized target, compare the minimum number of mutually incoherent complex polarization amplitudes reproducing all **linear** measurements with the number reproducing all polarization data. Test when a boundary record would require every independent probability, and whether even that can identify the interior.

* [Sutter et al., November 2026 manuscript](https://arxiv.org/pdf/2611.09738), end material on the Compton instrument, Eqs. (23)–(35), explicitly constructs the Choi matrix and four operators from the polarization transfer matrix. Their supplement (S12)–(S15) gives the reordering and rank correspondence. Treat the resolved quantum operation and its eigenvalues as prior. [Fano matrix in the plane basis](https://arxiv.org/pdf/2210.14669), Eq. (3.2). [Related entangled photon treatment](https://arxiv.org/pdf/2504.04077), §IV. [PRA on scattering of annihilation photons](https://doi.org/10.1103/j7p7-ckp9), abstract, already analyzes angular regimes of separability for a scattered Bell pair. [Experimental comparison](https://doi.org/10.1038/s41598-025-87095-4) measures correlations in a different instrument. We do not propose a new entanglement witness.
* [Aiello et al., Phys. Rev. A (2007)](https://doi.org/10.1103/PhysRevA.76.032323), [Eqs. (19)–(21)](https://arxiv.org/pdf/quant-ph/0611179), interprets Cloude decomposition in terms of four incoherent Jones matrices and quantum operations. [Classical positivity](https://arxiv.org/pdf/1303.6990), introduction, and [polarization operations](https://arxiv.org/pdf/1912.01614), discussion after Eq. (18). The matrix equivalence does not supply quantum detection or prepare a quantum reference.
* [Ossikovski and Arteaga, JOSA A (2019)](https://doi.org/10.1364/JOSAA.36.000403), abstract, considers the nine linear entries under an assumption of no depolarization. [Gil et al., Optics Express (2026)](https://doi.org/10.1364/OE.581147), [manuscript Eqs. (10)–(12)](https://arxiv.org/pdf/2510.06305), completes a partial measurement by pairing real eigenvectors into **two** complex components. Treat this upper bound as prior. Check the sharp lower bound and degeneracies for the scattering family. The completion need not be the physical transformation.
* [Carmeli, Heinosaari, Schultz and Toigo, Proc. R. Soc. A (2017)](https://doi.org/10.1098/rspa.2016.0866), [Proposition 3.3](https://arxiv.org/pdf/1611.04388), deciding membership of a block containing only interior states requires informational completeness. Adapt the perturbation argument to a weak operation with unknown loss, without assuming a normalized conditional state. [Related projective simulation](https://arxiv.org/pdf/2410.14608), Sec. II and Theorem 4, considers alternative channels in a given measurement basis.

Screened the scattering, polarization reconstruction, quantum measurement and real sum of squares literatures, including recent preprints. Some journal material was limited to abstracts or manuscript versions. The question concerns a specific synthesis and its assumptions. No priority claim for the constituent theorems, a microscopic explanation or an experimental result.

## Comparison fixed before calculation

* Use the two electron diagrams from 31N as an independent amplitude calculation. Compute the operation on polarization through explicit spin averaging and separately from the established transfer law. Test $x=.35,1$ and held-out .61, angles 0°, 30°, 90°, 120°, 180° and held-out 73° and 179.9°. Include the zero-recoil limit. Check real inputs and analyzers, the two circular senses, a retained reference, and a passive dilation with unmeasured modes. Test a linear-only completion and remove one observable at a time. Tolerances $10^{-9}$ for operation identities, $10^{-6}$ for numerical refinements. Treat exact rank separately from a numerical cutoff.
* For a prospective single-photon **emulator** only, set $x=1$ and $\theta=90^\circ$. Normalize the differential operation by removing $r_e^2 r^2$ and multiplying by .20 as a known throughput. It is a success branch. Retain all failures. Test against rank at most three without assuming the Compton functional form. Use the 16 Cartesian products of input and analyzer states 0, 1, equal positive real superposition and equal superposition with second component $+i$, in the perpendicular and in-plane basis. Count analyzer transmission per scheduled launch. No normalization by success.
* For each of the 16 probabilities allow total systematic error .0001, statistical error .0004. At 30 million independent attempts per pair, reject rank at most three only if the raw linear inversion has smallest eigenvalue greater than .012. Require size under .01 and miss under .05 or withdraw. Use one tenth and full exposure with seeds 3115001–2 on the target and a rank-deficient alternative. Report 99% simultaneous binomial range checks. No projection onto positive matrices before testing. Hold-out angles and incomplete probes are algebraic controls only. Count physical assumptions, particularly the scale, preparation, loss and readout.

## Search ledger

~~~text
n6228  Compton scattering single photon quantum channel completely positive amplitude polarization Choi rank Kraus rank minimal spin electron Compton Fano polarized
n6229  "Compton" "Kraus" "entanglement" scattering at arbitrary energy entanglement breaking Choi depolarizing channel photon entangled electron spin beyond 2025
n6230  Klein Nishina Mueller matrix coherency Cloude decomposition Compton scattering polarization hidden variables entropy rank Jones Matrices
n6231  polarization matrix Mueller Jones decomposition Cloude classical coherence completely positive trace non increasing quantum channel loss unitary dilation rank
n6232  classical optics polarimetry Mueller nonquantum information completely positive Choi Jones ensemble four states purity treatment unitarity hidden modes
n6233  Compton scattering single scattered entangled photon angular dependence entanglement sudden death polarization 90 degrees PPT loss concurrence 2025 2026
n6234  "Compton" "entanglement-breaking" Klein Nishina map photon Kraus annihilation polarized photon channel witness interval scattering angles 2026 Choi
n6235  Compton scattering polarized photon Choi matrix entanglement vanishing concurrence photon state scattered angle orthogonal unpolarized electron 2026 single Compton scattering annihilation decoherence
n6236  Compton scattered photon entanglement exactly zero "concurrence" 90 degrees entanglement critical angle Klein Nishina formula negativity Kasday 2026
n6237  Compton "entanglement" angles separability spin partial transpose density matrix polarized 2026 new paper entanglement witness 2611.09738
n6238  Quantum Compton scattering Choi Mueller minimum Kraus rank tomography nonzero eigenvalues residual Jones non-depolarizing mixture rank measured 2026
n6239  polarization channel rank certification Choi tomography four angles lower bound Choi rank finite samples dimension trace moments Mueller coherency matrix noise eigenvalue confidence
n6240  "Entanglement, steering, and separability in Compton-scattered annihilation photons" arxiv Choi Schrödinger spin angular regimes
n6241  "Stokes-parameter representation" "entanglement" scattering scattered Compton arxiv breaking polarized photons angle energy Mueller matrix 2026
n6242  "Quantum error channels in high energetic photonic systems" Choi Kraus entanglement breaking paper scattering 2026 measured
n6243  Compton scattering "entanglement breaking" minimum entanglement scattering photons channel relative energy boundaries angle polarized annihilation photon formula matrix QED
n6244  Compton "entanglement" annihilation angle interval critical Klein Nishina separability preprint concurrence partial transposition scattering matrix 2026
n6245  minimal Jones matrices Mueller partial polarimetry linear polarization 3x3 partial Mueller matrix completion coherency rank minimum two Jones measurements linear analyzer
n6246  incomplete Mueller matrix 3x3 completion physical rank depolarization linear polarization circular measurements Cloude Jones number rank two coherency optics
n6247  linear polarimetry can 3x3 Mueller measurements determine nondepolarizing system Jones matrix equivalent unpolarized depolarizing incoherent minimum
n6248  decomposition binary biquadratic sum squares rank 2 forms real optical polarization tensor complex Jones matrices no circular input output
n6249  minimum number of Jones matrices partial Mueller 3x3 decompositions physically realizable depolarizing general polarimetry incomplete Mueller 2025 2026
n6250  Compton scattering circular polarization Mueller rank linear input polarization independent entanglement impossibility missing circular polarization linear measurements real Choi matrix
n6251  Jones Mueller partial linear measurement 3x3 completion "two-component" Gil most general rank 2 "Consistent reconstruction" 2026 covariance reconstruction missing projection
n6252  "Compton" "Mueller matrix" rank partial Jones maps two component linear polarimetry condition pure elements real Jones circular scattering spin 2026
n6253  linear polarimetry minimal number Jones matrix maps real part coherency Gram partially reconstructed Mueller reduced rank interpretation sufficient two Jones 2026
n6254  "Linear optics and quantum maps" Aiello authors DOI quant-ph/0611179 Kraus
n6255  minimum rank matrix positive semidefinite factorization biquadratic polynomials biforms 2 by 2 sums squares Segre variety quadratic rank three real biquadratic no complex two squares
n6256  "Complete Positivity of Classical Polarization Maps" 1303.6990 paper DOI
n6257  polarimetric purity tomography rank witness single channel Choi minimum eigenvalue finite error bounds Mueller matrix rank four polarimetry optical tomography variance certification
n6258  quantum tomography certify full rank all measurements necessary interior density matrix strictly positive incomplete tomography rank membership property kernel null space Carmeli full rank
n6259  quantum tomography necessary decide full rank density matrix quantum property certification interior states boundary single copy rank measurement membership problem theorem
n6260  minimum measurements Choi rank certify Kraus rank full process matrix incomplete quantum channel tomography positive semidefinite kernel lower rank map mirror symmetry Compton
n6261  Mueller rank four certainty incomplete partial matrix full rank proof polarization tomography rank 3 complete measurements physical realizability 15 Mueller matrix elements
n6262  quantum process tomography property testing quantum channels Kraus rank strategies pure mixed classical process certify dimension full rank tomography necessary
n6263  measurements membership quantum states assumptions Carmeli full rank informationally complete rank at least boundary tomography convex positivity
n6264  Carmeli Heinosaari quantum membership problems states rank full informational completeness boundary density matrix full rank arxiv rank d decide
n6265  quantum tomography informational completeness necessary rank testing full rank single-copy expectation values kernel boundary Carmeli Schultz Toigo
n6266  full rank process matrix informationally complete number measurements Kraus rank membership Choi rank testing channel spoofing rank lower bound theorem
~~~
