# 39T · Does the sheet select both ends of a transmission?

29 December 2026 UTC · [Source 4ac90ca](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4ac90ca2e84248cc09a65f6c7959d301b7aa6848) · [39S](replycost.md)

## Screen

* **Known principle.** [Temporal shaping of wave fields, Phys. Rev. Research 5, 013144 (2023), Eqs. (2)–(4)](https://dbouchet.github.io/assets/publications/PhysRevResearch.5.013144.pdf#page=2) selects the top eigenvector of an information operator under independent constant-variance Gaussian sampling. It builds on [the spatial result, published in Nature Physics, p. 2 of the paper](https://doi.org/10.1038/s41567-020-01137-4). [Recent multiparameter work](https://arxiv.org/abs/2606.01445) extends the eigenvector idea to diffraction measurements. Here the amplitude of a known shape is unknown. The vacuum samples are correlated and there is a price for the interaction. Optimizing an eigenvector and classical noise whitening are established ideas.
* **Known spectral problem.** [Kulczycki et al., published in 2010](https://doi.org/10.1112/plms/pdq010), [§11 and numerical value on p. 27](https://arxiv.org/pdf/0906.3113#page=27) treat the killed Cauchy process on $(-1,1)$, with second eigenvalue near 2.7547547422. [Kwaśnicki, Table 2](https://arxiv.org/pdf/1012.1133#page=11) and [recent work on the interval, manuscript](https://arxiv.org/abs/2608.23457) concern the ordinary fractional Dirichlet spectrum. We must also handle a mean subtraction and a local energy term. [39Q](gatecost-protocol.md) screened Green functions and local coherent measurements. [39R](effort-protocol.md) screened the cost model.
* Looked for twisted eigenvalues with a zero-mean constraint, mixed local and nonlocal forms, waveform design and the logarithmic kernel. The mean restriction here is on the **source**. The weight vanishes outside the measurement gate and need not have zero mean. A logarithmic Fourier multiplier also differs from the logarithmic convolution used here. Literature searches 1 and 2 returned nothing. Some full-text links, including a Springer article on constrained domains and the arXiv PDF of the spatial paper, were unavailable directly. Followed citations from temporal to spatial information modes and checked later optical and fractional work. Incomplete coverage. No priority claim.

## Test before computing

On the open pulse interval $(0,1)$ allow any unit-energy real zero-area source shape, known up to a scalar amplitude. The amplitude can encode the hidden coefficient of the original task. The desired reply shape is fixed independently, so changing the encoding cannot make the task trivial. Fix the blank mean meter energy $E$ and full-strength source energy $B$ separately. Use the fixed 39R bank and an ideal clock and phase reference. Compare information per incident energy with unrestricted complete-mode access, ideal in-gate access and the finite meter. Also compare the classical colored-noise matched filter with the same covariance.

1. Can the pulse of maximum total free action maximize locally read information? One rigorous reversal of ordering breaks the ordering principle. To exclude a common maximizer compare their actual optimizers or the necessary equations. Include both odd and even parts around the midpoint. Determine whether the best source and weight have the same shape for all $E$. Test a single sinusoid and retain the original step. Try zero energy, the ideal limit and removal of the source area constraint.
2. Seek a bound covering every allowed pulse and weight and an independent finite calculation. Use $E=10.5$ for comparison with 39S. Reserve $E=1,100$ as checks, with no refit of a proposed simple shape. Refine the basis and compare a second representation. Aim for a certified gap below 2% for a simple waveform at the primary energy or report the gap. Record an accessible observation, precision, controls and rejection rule. Separate a better way to send a classical label from lowering the joint cost of replying to a physical reversal. Do not infer a quantum of action from an optimizing shape.

## Queries

~~~text
1 site:arxiv.org energy optimal pulse shape quantum metrology displacement estimation temporal modes coherent matched filter optical time limited access pulse shape estimation vacuum noise
1 site:arxiv.org simultaneous optimization transmitter receiver time limited waveform energy detection additive colored noise minimum eigenfunction pulse shaping optimality
2 site:arxiv.org mixed local nonlocal Laplacian first eigenvalue Dirichlet interval second eigenfunction zero integral twisted eigenvalue sign symmetry rearrangement fractional Laplacian
2 site:arxiv.org one dimensional twisted eigenvalue fractional Laplacian zero mean nonlocal Poincare inequality eigenfunction interval
3 site:arxiv.org maximum eigenvalue logarithmic energy integral operator zero mean interval Chebyshev logarithmic kernel odd eigenvectors spectral bounds
3 site:arxiv.org extremal average number photons finite time pulse electromagnetic field energy action maximal fixed energy photon number pulse shape bound
4 site:arxiv.org mixed local nonlocal Laplacian first eigenvalue Dirichlet interval second eigenfunction zero integral twisted eigenvalue sign symmetry rearrangement fractional Laplacian
4 site:arxiv.org one dimensional twisted eigenvalue fractional Laplacian zero mean nonlocal Poincare inequality eigenfunction interval
5 site:arxiv.org "optimal" probing waveforms homodyne detection coherent states temporal mode measurements maximum Fisher information displacement variation
5 optimum waveform design colored Gaussian noise time limited receiver matched filter eigenvalue minimum energy stationary channel pulse design
6 site:arxiv.org first odd eigenvalue one dimensional fractional Laplacian interval Kulczycki Kwasnicki Cauchy problem half-Laplacian even Dirichlet eigenvalue
6 site:arxiv.org mixed local nonlocal eigenvalue interval eigenfunction antisymmetric Laplacian first odd mode symmetry principal eigenvalue
7 "twisted eigenvalue" Laplacian fractional integral constraint mean zero Dirichlet eigenvalue nonlocal
7 eigenvalues logarithmic kernel interval largest odd Chebyshev Symm operator integral eigenvalues segment Galerkin
8 "maximum information states" scattering operator Fisher modes optimal wavefront shot noise Fisher matrix eigenstates homodyne 2026
8 site:arxiv.org 2002.10388 Fisher operator Eq coherent states measurement homodyne
9 "Cauchy process" interval eigenvalue simplicity killed antisymmetric eigenvalues Cauchy interval Dirichlet Kulczycki rigorous bounds 2.754
9 site:arxiv.org interval eigenvalues fractional Laplacian Cauchy process eigenvalues bounds 2.754 Theorem
10 "fractional" "twisted eigenvalue" fractional Laplace mean eigenvalue integral zero nonlocal 2026
10 site:arxiv.org interval "fractional Laplacian" "mean zero" sharp Poincare variational optimal constant compact support interval antisymmetric
11 Dirichlet energy mean free Rayleigh quotient sharp Poincare inequality compact support L2 deviation from the mean mixed fractional order Poincare Wirtinger interval nonlocal
11 site:arxiv.org real antisymmetric first eigenfunction eigenvalue fractional Laplacian interval Dirichlet 2025 2026
12 "maximum information states" "Fisher information operator" Eq 3 Fisher operator scattering Davy homodyne Bouchet 2021 optimal eigenvector Science Nature
12 site:arxiv.org maximum information states coherent scattering eigenstates homodyne operator experimental 2025 temporal
13 site:arxiv.org coherent raw field real energy zero-area pulse shot noise optimal source displacement information regional estimation interval massless fields 2026
13 site:arxiv.org optimization maximum Fisher information pulse shape coherent wavefront metrology homodyne temporal degrees of freedom maximum information states wave shaping time
14 site:arxiv.org 2211.16903 temporal maximum information state Fisher equation noise scattering eigenvalue emitter optimal
14 "Temporal shaping of wave fields" "Fisher information operator" Eq. temporal white noise wave fields optimally precise eigenstate
15 "temporal shaping of wave fields" 2026 Fisher colored noise time domain displacement pulse eigenstate scattering temporal Fisher operator measurement variance time domain Fisher matrix
15 "Temporal shaping of wave fields" Fisher information measurement eigenstate temporally shaped broadband field time reversal scattering 2025 2026
~~~
