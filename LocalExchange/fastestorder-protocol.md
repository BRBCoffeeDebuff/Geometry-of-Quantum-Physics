# 91Q · Which ordered signals minimize mean wait with one spare pattern?

2 January 2027 UTC · [Source 83d3a747](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83d3a74716ea1057e3c36ff6658983800ad56ec3) · [Plan](../RESEARCH_PLAN.md)

## Can arbitrary phase programs beat the sign patterns on mean time?

Keep [91P](unusedwave.md), $n$ equal slots, one spare dimension, uniform choices, ideal memory, no phase speed constraint. Minimize the mean permanent answer slot among exact readers. Test three nested comparisons separately, allowing any row order. Consider real signs, finite abelian character tables (which overlap with the signs), and finally arbitrary complex Hadamard programs. Normalize improvement by multiplying the reduction from $n$ by $(n-1)/n$. The first three nonzero allocations of the Sylvester order suggest the target $1-(1+1/\sqrt2)^2/4$. Try a bound on the longest matching suffixes from rectangular blocks. If it fails, retain the relaxation gap and identify sizes where discrete length restrictions help. No priority claim.

* [Ó Catháin and Wanless, published chapter](https://research.monash.edu/en/publications/trades-in-complex-hadamard-matrices/), [manuscript Lemma 6 and Theorem 8 proof](https://arxiv.org/pdf/1502.02353#page=6) use orthogonal-column norm counts, including the rank-one area equality for rectangular trades. [Repeated rows of strength-two arrays, published paper](https://www.sciencedirect.com/science/article/pii/S0012365X19301748), [Theorem 1.1 and preceding references](https://arxiv.org/pdf/1812.05147#page=2) give the standard repeated-row bound. These component inequalities are prior work. Use the parity of four signs and test an analogous relaxation for general phases.
* For character tables see [finite abelian uncertainty, opening discussion of subgroup indicators](https://arxiv.org/pdf/1003.5060#page=2). The order of a subgroup and size of its annihilator are elementary here. [91P's search](unusedwave-protocol.md) covers the reader. Additional searches cover order, submatrix size, strength two, and optical coding. The optimization across nested matches and the conditional decision rule are the specific questions left. Open manuscripts, metadata and indexed text only.

## Test

Compare exact small orders and permutations of Fourier and Sylvester controls against independent bounds, and seek a genuinely complex example violating any claimed bound. Use seed 91017. Test a noncharacter array, hold out cyclic order 12 and a larger binary order. Seek a rational exclusion independent of the search when possible. Absolute tolerance $10^{-8}$ in floating comparisons. Separate artificial lists of suffix lengths from realizable unitary matrices.

For a timing illustration randomly switch between natural and reordered Fourier signals with eight slots, recalibrating each exact reader separately. Use the first definitive answer or slot eight, with corrupted, wrong and missed trials charged the full wait. Forecast 50000 independent attempts per arm, bounded slot saving in $[0,7]$. Require a lower confidence bound above zero after allowing .01 slot of differential bias, total risk .005. Test a sign-based forecast only as an attainable design comparison. An experiment cannot prove global optimality from one slow receiver.

## Search log

~~~text
Hadamard matrix constant submatrix zero inner products all ones rectangular submatrix size rank bound complex mutual unbiased rank-one block largest all-ones pattern
site:arxiv.org order Hadamard matrix submatrix all-ones rectangle orthogonal columns constant submatrix rank one 3-row partial Hadamard count repeated columns
site:arxiv.org complex Hadamard matrix lower order submatrices containing real submatrix pair of rows sum equivalent entries combinatorial restriction ER pairs Fourier Tao
complex Hadamard matrices regular rectangles rank-one submatrix subblocks entry multiplicity largest real Hadamard all one block and rows structure
site:arxiv.org complex Hadamard matrices volume rank uncertainty monochromatic rectangle bound communication complexity product submatrix norm restriction
site:arxiv.org combinatorial designs Hadamard array two columns binary pairwise independent strength 2 orthogonal arrays definition
"Trades in complex Hadamard matrices" rectangle arxiv theorem rank size rectangular trades at least n
Hadamard complex "rank one" submatrix "rectangle" trades Best Kharaghani rank one block size n Theorem
site:arxiv.org "orthogonal arrays" "Hadamard matrix" binary strength 2 normalized Hadamard matrix columns OA construction bound orthogonal arrays 4 columns
site:arxiv.org "Equivalent to real" ER pairs Hadamard Goyeneche complex families
"optimal orthogonal arrays" "repeated" Stinson Plackett Burman strength two even k binary 1/(k+2) theorem
site:arxiv.org finite abelian group Fourier uncertainty equality case subgroup support Donoho Stark theorem Tao Meshulam Bonami Gholami complex characters finite discrete uncertainty
site:arxiv.org Fourier matrices finite abelian group subgroups monochromatic submatrix constant subgroup cosets character annihilator uncertainty
site:arxiv.org Hadamard code permutation order timing decoding time optical receiver minimum latency discrete Fourier basis prefix single photon Walsh hadamard waveforms early detection
~~~
