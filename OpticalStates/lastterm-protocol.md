# 41S · Can a traveling wave require the extra four-pair cost?

29 December 2026 UTC · [Source 6cd8836](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6cd8836001152f2c4748ba0d5edf166c39c78884) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

The [41R](fourlinks-proof.md) example is a vector in a fermionic register. A one-quantum density wave on the open line has a constrained kernel $K(l,u)=g(l+u)/\sqrt{l+u}$. Seek a normalized wave with singular amplitudes $\cos\theta$ and $r-1$ copies of $\sin\theta/\sqrt{r-1}$. Require a finite decomposition into the temporal modes of [41K](whichwave-proof.md) for an explicit example.

* General existence with repeated singular values is established inverse spectral theory. See [Gérard and Grellier, Theorem 2, Eq. (1.19)](https://arxiv.org/pdf/1402.1716#page=9), building on the [Megretskii–Peller–Treil theorem quoted on p. 3](https://arxiv.org/pdf/1402.1716#page=3). For the line see [Gérard and Pushnitski, Theorems 1.3 and 1.4](https://arxiv.org/pdf/2202.03783#page=6). Their additional spectral data matter to uniqueness. Singular amplitudes alone do not fix the temporal wave.
* [Yafaev, §§1 and 3, Eqs. (3.1), (3.9)–(3.10)](https://arxiv.org/pdf/1607.04988#page=10) treats the continuous and discrete Hankel representations via Laguerre transforms. The elementary addition formula used in [41K §5](whichwave-proof.md) suffices for finite combinations.
* The triangular example is closely related to [Maximum of the resolvent over matrices with given spectrum, Theorem II.1, Eq. (5) and its extremal matrix](https://arxiv.org/pdf/1501.07007#page=4). Reverse the columns of our Hankel matrix. The result is a scaled inverse of a one-factor Blaschke transform of a truncated shift, up to transposition and alternating signs. Treat this as a known construction. The remaining question concerns its implication for the full-sector interaction cost of a single wave.
* Screen included repeated singular values, rational and polynomial symbols, compressed shifts, triangular Toeplitz matrices, Laguerre coordinates and fermion density excitations. Public papers, manuscripts and excerpts available. No priority inference.

## Comparison

1. Construct a finite Laguerre sum, normalize using the whole pulse, and compare its matrix via direct anti-diagonals and via the shift. Check limiting cases of a rank-one pulse and complete equality. Test simply truncating a geometric sequence without repairing the last term. Keep the input in one physical stream.
2. Compare the finite singular values against independent quadrature of the continuous kernel and the one-dimensional pulse norm, with cutoff and resolution refined independently. Use $10^{-9}$ finite algebra tolerance and $10^{-7}$ converged quadrature tolerance. Hold out five and six pairs with changed width and time origin. No fitted parameters. Use deterministic grids.
3. At four pairs and $\theta=.20$ apply the earlier local preparation bound only if the spectrum is right. State how a finite waveform error affects the prediction and whether the same test is statistically independent of 41R. Verify in particular whether the construct itself satisfies physical locality of the preparation controls.

## Queries

~~~text
1 finite rank Hankel matrix inverse singular values prescribed singular values Gerard Grellier inverse spectral theory finite rank Hankel operators multiplicity Blaschke products
2 upper triangular Toeplitz matrix singular values multiplicity one Blaschke factor truncated shift defect rank one singular values maximum inverse contraction resolvent polynomial interpolation
3 Kronecker theorem finite rank Hankel functions Laguerre kernel continuous half-line realization singular spectrum inverse Schmidt functions Toeplitz Blaschke Adamyan Arov Krein
4 explicit finite rank Hankel matrix singular values all equal except one triangular Hankel construction Toeplitz rational inner Blaschke compressed shift Kac Murdock Szego resolvent
5 complex symmetric finite rank Hankel matrices inverse eigenvalue problem equal singular values multiplicity triangular Hankel inverse singular values rank one defect
6 creating arbitrary photon wave packet electron-hole excitation singular modes Hankel matrix bosonization chiral fermions quantum electron optics Lorentzian Laguerre pulse
7 Hankel operator one simple singular value multiplicity n−1 rational inner function finite rank inverse spectral problem Pushnitski Gerard prescribed singular values polynomial symbol
8 finite triangular Toeplitz matrix repeated singular values one small Blaschke factor compressed truncated shift defect model operator formula Toeplitz matrix (1-r^2) r^k
9 Davies Simon eigenvalue estimates unitary matrices Blaschke product powers truncated unilateral shift singular values explicit Toeplitz matrix
10 Laguerre transform equivalence discrete continuous finite rank Hankel operators positive half line kernel Yafaev weighted Laplace singular values
11 inverse spectral problem finite rank Hankel operators prescribed singular values multiplicities explicit solution polynomial Hankel matrix singular value sequence Megretskii Peller Treil
12 particle vacancy Hankel operator fermion electron hole non-interacting chiral bosonization Laguerre wave packet Lorentzian singular decomposition coherent density excitations
~~~
