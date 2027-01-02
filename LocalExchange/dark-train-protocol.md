# 61O · Do equal time steps constrain both unusually bright and unusually dark readings?

31 December 2026 UTC · [Source 8d31fdda](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8d31fddad823482c64231396153f3bbee8c46150) · [Plan](../RESEARCH_PLAN.md)

## Prior results and target

* [Merikoski and Virtanen, Linear Algebra Appl. (1997)](https://doi.org/10.1016/S0024-3795%2897%2900067-0), [abstract](https://www.sciencedirect.com/science/article/pii/S0024379597000670), give two-sided eigenvalue bounds from trace and determinant. The publisher abstract establishes scope, the full text was not checked. Treat both roots by arithmetic–geometric mean as established. [61N](volume-protocol.md) gives equal-pivot and trace-probe references.
* [Cook, Random Matrices Theory Appl. 6, 1750012 (2017), Eq. 5.5](https://arxiv.org/pdf/1508.00208#page=17), [DOI](https://doi.org/10.1142/S2010326317500125), uses the inverse second moment identity relating inverse singular values and distances from the remaining vectors, following Tao and Vu. The elementary finite positive definite version follows by completing the square. See also the [Schur comparison in 61L](two-windows-protocol.md).
* The preceding upper-only comparison missed an alternating-phase control. Check both roots. Then exploit the fact that on an equally spaced train a delay by an integer number of steps returns a suffix of the train to the very same input basis. Can this impose an additional inverse-trace restriction? Do any of the algebraically sharp examples from 61N become impossible? Searches through matrix extremal and shift literature, including later optics, were limited. No priority claim.

## Prospective design after the 61N control

Use the [three group design](volume-protocol.md) on hypothetical **new** trials. Preserve the old failed control. Use the same bias and sampling allowances and a single two-sided feasibility rule using the equal-step inequality if proved. Take the relative slot spacing small enough to allow delays of one through $N$ steps. Compare 2, 3, 4 and 8 slots, arbitrary coherent ordered mixtures, the geometric-mean extremizers and coherent controls with real, alternating and rotating phases. Seek a pure response with all three observed probabilities equal to an ordered power response. Directly verify the compressed matrix conditions and compare inverse-diagonal calculations to vector projection distances to $10^{-8}$. Check a singular model and the zero-reference limit. Keep separate the full optical order, the order tests on a finite span, and compatibility of three readings alone.

## Search log

~~~text
sharp smallest eigenvalue bound trace determinant positive definite matrix AM GM merikoski lower and upper bound exact monotone
shift inequality positive definite Gram matrix contraction unipotent triangular cross terms Toeplitz stationary process conditional variance prediction error Cholesky triangular innovations
positive matrix order lower bound eigenvalue trace inverse Schur principal minor individual entries Cauchy inequality conditional variance explained determinant
compression of contractive weighted right shift finite dimension common gram domination multiple powers Stein inequality displacement rank defect near equality
site:arxiv.org upper lower extreme eigenvalue determinant trace matrix AM GM inequalities equal trace condition optimal bounds factorization 2026
"Bounds for eigenvalues using the trace and determinant" authors DOI pdf positive eigenvalues largest smallest equal roots theorem Merikoski
site:arxiv.org gram matrix distance span other vectors diagonal inverse negative second moment identity rows singular values Tao Vu lemma
site:arxiv.org positive matrices eigenvalues prescribed arithmetic geometric harmonic means determinant sharp lower upper bounds three means
site:arxiv.org delay shift signal pulses maximal eigenvalue time response detector tomography trace inequalities optical 2025 2026
~~~
