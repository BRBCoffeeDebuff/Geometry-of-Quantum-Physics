# 37S · Can two minimum-action fillings be joined into the assumed probability map?

29 December 2026 UTC · [Source aab3372](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aab3372bf6f705322692a1ebd81cb132a78ffb39) · [Last test](orthogonal.md)

## Claim to test

Take the real boundary primitive $f$ of the power-normalized field, cost $\mathcal A$ and measured-wave candidate $P(f,g)=\exp[-\mathcal A(f-g)/a]$. Can a local quadratic filling, joined to its reflection along a common cut, supply this same Gram kernel, a phase, or an experimentally meaningful probability? Compare minimizing along the cut with integrating the cut data. Fix the meaning of reflection on the primitive and on its derivative separately. The optical match, an unnormalized boundary weight and a normalized state overlap are separate possible outputs.

## Nearest established results

* [33G](../ActionScale/boundary-proof.md), [33H](../ActionScale/credit.md), [33I](../ActionScale/blind.md), [33J](../ActionScale/ceiling.md) and [33K](../ActionScale/overlap.md) already give the homogeneous half-derivative form, the causal continuation problem, the phase caveat and a calibrated coherent comparison. [36H](clock-proof.md) fixes the periodic weight by comparison symmetries. [37P](quarter-proof.md) requires a probability geometry extending the waves. [27A](../WaveHistory/join-proof.md) tested minimizing the intermediate label in a network of guides. Its propagation claim differs from joining two halves of an auxiliary sheet.
* Caffarelli and Silvestre, [preprint Eq. 3.7](https://arxiv.org/pdf/math/0608640#page=5), published extension theorem. Kandel, Mnev and Wernli, [two-dimensional scalar field gluing, preprint §4.1 Eqs. 4.1–4.3](https://arxiv.org/pdf/1912.11202#page=24), apply the established Burghelea–Friedlander–Kappeler determinant relation to boundary integration. [Pickrell, §5](https://arxiv.org/pdf/math-ph/0702077#page=12) discusses sewing surfaces as operators. Their field measures, regularizations and boundary spaces are substantial inputs. Use a finite graph first. Do not claim a continuum flat measure on the cut.
* Jaffe and Ritter, [preprint Eq. 1.11, exponential matrix criterion and Theorem 1.2](https://arxiv.org/pdf/hep-th/0609003#page=8), give Gaussian reflection positivity for the **inverse** massive Laplacian. Our boundary **cost** uses the modulus of a derivative. Neeb and Ólafsson, [Example 3.6, Eq. 22 and §4](https://arxiv.org/pdf/1206.2039#page=20), give the half-line Laplace power identity. The global distribution at power two needs a convention at zero. We work on separated supports for the cross term. [Jorgensen, Neeb and Ólafsson, §7, pp. 19–20](https://arxiv.org/pdf/1805.02593#page=20) explicitly use the opposite involution for a fractional Brownian covariance. The process and indexing differ. The sign trick and the reflection construction are prior.
* Searched by gluing, homogeneous kernels, the sign of the fractional form, Gaussian reflection and subsequent work. The ledger includes unsuccessful searches. Some access was limited to abstracts or excerpts. No priority claim. Residual question is which sign and normalization are compatible with these specific pulse comparisons and whether this reduces the physical inputs.

## Choices before calculation

1. Use a symmetric nearest-neighbor lattice with boundary primitive pinned at the cut and a free internal seam, and a strip with one real Fourier coefficient. Compare direct minimization with boundary elimination and Gaussian integration, including the normalization and the omitted or pinned zero mode. Refine depth and mesh separately. Check scale, odd sign, wrong edge weight and determinant. Test cross terms by independent Laplace and Fourier calculations on the open line and the periodic counterpart if appropriate.
2. On the line take the positive tent $f(x)=\max(1-|x-2|,0)$ on $[1,3]$, zero elsewhere. Primary comparison is the chance of silence for the **two complete** histories $f+\theta f$ and $f-\theta f$, where $\theta f(x)=f(-x)$. Normalize so the isolated tent gives $\mathcal A(f)/a=1$. Compare both to the phase-insensitive independent-time-bin conjecture fixed by the same isolated blank. Sole primary is the signed difference of the two rates. Absolute bias .001 per rate, midpoint, one-sided risk .01. No postselection. Check shifted tents and opposite signs, a truncated spectrum and a zero-coupling control. Include the ordinary coherent and classical comparators, bandwidth and mode calibration. The test concerns a specific receiver law.
3. Try the smallest Gram minor before relying on numerical spectra. Compare full and joined normalized kernels. Distinguish the optical field, auxiliary depth and reflected boundary parameter. Target $10^{-9}$ for finite algebra and high-accuracy continuum integral identities. Report finite mesh and cutoff errors explicitly. If joining supplies only real pairings, screen the recovery of complex structure separately.


## Search ledger

~~~text
n9334  reflection positivity fractional Laplacian exp quadratic form Gaussian white noise negative Sobolev 1/2 Dirichlet to Neumann reflection odd sign
n9335  reflection positivity Hurst index fractional Brownian motion negative correlations odd reflection sign current chiral free boson boundary field positive energy
n9336  Gaussian free field gluing Dirichlet to Neumann operators exponential Dirichlet integral segmentation reflection positivity free boson boundary amplitude Gaussian Hilbert space
n9337  Osterwalder Schrader reconstruction chiral boson current two point kernel 1/(s+t)^2 sign reflection unitary positive energy coherent states Euclidean
n9338  site:arxiv.org reflection positivity gaussian Jorgensen Neeb Olafsson fractional Brownian motion theta reflection sign Hilbert spaces exponential
n9339  site:arxiv.org reflection positivity conformal group complementary series half line distributions fractional Sobolev space inverse square kernel
n9340  site:arxiv.org Gaussian free field gluing Dirichlet to Neumann determinant boundary partition function harmonic extensions Segal axioms free boson
n9341  site:arxiv.org reflection positivity fractional laplacian Gaussian field on circle covariance sign Fourier frequencies positive energy chiral current
n9342  site:arxiv.org Dirichlet action boundary reflection positivity Neumann kernel half laplacian free boson gluing Gaussian wave functional
n9343  site:arxiv.org order reflection positivity derivatives currents sign CFT Euclidean time negative 2 point function reflection positive
n9344  site:arxiv.org 'reflection positivity' 'fractional Laplacian' cross term half space sign inequalities Frank Seiringer Dirichlet forms
n9345  site:arxiv.org 'reflection positive' 'half line' 'positive definite' Neeb distribution x^{-s} Laplace transform example absolute value homogeneous sign
n9346  site:arxiv.org 'reflection positivity' gluing Gaussian free field determinant boundary values lattice cuts discrete Dirichlet Gaussian integrals combinatorial formula
n9347  site:arxiv.org 'reflection positivity' negative fractional Gaussian noise reflection time derivative Brownian Hurst 2018 sign twist
n9348  site:arxiv.org 'reflection positivity' chiral current 1/(z-w)^2 U(1) one particle space half derivative Hardy Fock conformal field sign
n9349  site:arxiv.org 2025 2026 'gluing' free field Dirichlet energy gluing boundary Gaussian scalar field harmonic extensions H^1/2 Segal functor
~~~
