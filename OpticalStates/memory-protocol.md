# 38F · A gate in the field or a gate in the history?

29 December 2026 UTC · [Source 3cc1235](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3cc1235d2164f692d5deb78b778955d89fece406) · [Energy comparison](budget.md) · [Action coordinates](../ActionScale/overlap-proof.md)

## Claim

An exact reading of a nonzero real template supported on $[0,1]$ in the causal action coordinate generally uses the physical signed field before zero. Can any finite gate on the raw field reproduce the same signed comparisons or the same binary law on every coherent input? Measure the best worst-case error for a signed match with unit action budget, as a function of how far back the recorder starts. Use that result to bound consequences for the binary comparison. Keep noiseless classical recovery, operator locality and detector sampling distinct.

## Prior work

* [33K, optimal local comparator and voltage weights](../ActionScale/overlap-proof.md) already gives a right half integral with a remote tail, density on the entire past and the finite hat-function Galerkin scheme. [26G](../Fields/quiet-proof.md) uses compact field smears. [38D](filters-proof.md) and [38E](budget-proof.md) instead use compact real **labels**. [Regional quantum information, preprint Eq. 19](https://arxiv.org/pdf/2612.10065#page=16) uses the real orthogonal projection to a region. Treat linear projection, the dual norm, and optimal recovery on symmetric balls as standard.
* [Cauchy process, §11, p. 28](https://arxiv.org/pdf/0906.3113#page=28) gives the logarithmic interval Green kernel explicitly. [Dipierro and Grunau, published](https://doi.org/10.1007/s10231-016-0618-z), [Theorem 1](https://arxiv.org/pdf/1606.03110#page=3) gives the Boggio formula, including the earlier fractional case. [Dyda, Kuznetsov and Kwaśnicki, published](https://doi.org/10.1007/s00365-016-9336-4), [Theorem 3, Eq. 42](https://arxiv.org/pdf/1509.08529#page=12) gives the equivalent weighted polynomial decomposition. These solve the **exterior zero** problem. Sine-series fractional powers of a local Dirichlet Laplacian in the physical clock would implement different conditions.
* Searched truncated fractional filters, fractional noise prediction, local coherent discrimination, real subspace methods, Green operators, polynomial bases and later work. The stochastic prediction problem has a different error criterion. The remaining comparison is the difference between two accessible projections for our templates, its dependence on moments and the direct possibility of an earlier-field control. Indexed papers and abstracts give incomplete citation coverage. No priority claim.

## Frozen comparison

1. For exact classical raw data on $(1-L,1)$ with $L\ge1$, test the minimax error in estimating a signed template overlap over the full unit action ball. Allow nonlinear processing. Look for a sharp large-$L$ expansion. Use both shapes from the last study, the unit arch and its normalized product with time from the center. Try moment cancellation. Check the pair and the restriction to actual finite-energy examples. A statement about the optimum signed meter alone does not imply the optimum binary error.
2. Use two independent representations, including a Galerkin expansion in physical field weights. Vary memory and discretization separately. Test $L=1,2,4,8$ and longer histories, no angular-frequency cutoff assumed. Aim for $10^{-7}$ absolute agreement on resolved squared errors, preserve endpoint and cancellation failures. No statistical interpretation of grids.
3. Physical control for [the sine pair](filters-check.md) at unit sensitivity. On randomized separate launches compare vacuum with a completed bipolar signed field on $(-2,0)$, constant +1 on its first half and −1 on its second, rescaled to total mean occupation **four**. Test the difference of blank rates, vacuum minus pulse. In the observation window $(0,1)$ the signed mean is zero on both. Compare a detector with only that window, fixed fresh state and no other information, against 38D with access to history. Use midpoint, .003 adverse contrast error per model, one-sided risk .005 each. Keep all launches. Vary the earlier separation as a control. Check tails, clock leakage, residual memory from other launches, false alarms and recovery. The classical comparator can store the incoming field. No retroactive influence is proposed.

## Query ledger

~~~text
n9539  Dirichlet fractional Laplacian order 1/2 interval explicit Green kernel asinh Boggio functions square root mixed exterior Poisson kernel Chebyshev polynomials proof
n9540  site:arxiv.org orthogonal projection of real standard subspace interval chiral free massless U(1) current one particle fidelity coherent states projection real Hilbert local test
n9541  site:arxiv.org localized Hilbert space coherent state comparison fidelity local algebra interval chiral free current norm orthogonal projection Hellinger relation Cauchy data
n9542  half derivative causal inverse whitening finite interval Wiener filter quantum current Gaussian boundary effects prehistory efficiency dark pulses Cauchy restricted inverse Green function
n9543  Boggio formula fractional Laplacian ball one dimensional s 1/2 Green function arcsinh Martin kernel interval explicitly Dipierro Grunau Dyda Bogdan 2016
n9544  Green operator half Laplacian unit interval weighted Chebyshev polynomial second kind explicit solution generalized eigenvalues fractional inverse Dyda Kwaśnicki
n9545  chiral boson current relative entropy coherent states local interval projection fidelity real subspace CCR massless trace distance modular kernel chiral vacuum
n9546  Cauchy process Green function half-line interval arcsinh logarithm fractional Laplace harmonic extension cross ratio 1D fractional transfer fractional capacity moment expansion
n9547  "Boggio's formula for fractional polyharmonic Dirichlet problems" DOI Grunau 2017 theorem
n9548  "Fractional Laplace operator and Meijer G-function" DOI 2017 Dyda Kuznetsov Kwaśnicki
n9549  finite history prediction for fractional noise Wiener past half integrals finite observation interval optimal extrapolation moments Dirichlet Green function Cauchy process
n9550  site:arxiv.org fidelity coherent local states real projection Hilbert space Gaussian CCR region Rindler modular quantum Fisher information projection of modes 2026
n9551  site:arxiv.org inverse fractional Laplacian interval x compact shift limit Cauchy process half line green function expansion conformal Poisson moment cancellation powers
~~~
