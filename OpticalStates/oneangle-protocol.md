# 41Q · Can the wave shape set the least preparation cost?

29 December 2026 UTC · [Source 1fc31ba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1fc31ba4574c2ea82310a2e8340ce0fa24f7b2ec) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

After [41O](detour-proof.md) and [41P](helpers-proof.md), change the three equal amplitudes to any normalized complex vector in matched upper and lower orbital bases. Equivalently allow an arbitrary normalized one-promotion matrix on three-by-three orbitals. Seek the sharp pairwise cost from any free preparation with finitely many auxiliary modes and the local target fixed.

* [Analytic expressions for geometric measure of three qubit states, Eqs. (31), (33)–(35)](https://arxiv.org/pdf/0710.0571#page=4) gives the product-state overlap of the weighted W state. For acute triangles of the three amplitudes the answer is four times circumradius squared. The other regime gives the largest squared amplitude. [Duality and the geometric measure, Theorems 1–3](https://arxiv.org/pdf/1002.3049#page=3) and [the generalized W-state study, pp. 13–14](https://arxiv.org/pdf/0806.1314#page=14) discuss the transition. [41K, §§3–4](whichwave-proof.md) reduces unrestricted determinant overlap to the product problem. Therefore, at largest squared amplitude at least half, the usual ray angle already bounds the cost.
* A central site with two outgoing exchange links is familiar in state transfer, e.g. [spin chains, Eq. (4) and Figs. 3–4](https://arxiv.org/pdf/quant-ph/0702269#page=3). Treat preparation by normalized exchange as standard. [The W speed comparison](https://arxiv.org/pdf/2303.09238#page=2) fixes the input after Eq. (6), and [the XY control paper](https://doi.org/10.1209/0295-5075/ae5c32) addresses specific qubit hardware. Compare the [earlier screen](detour-protocol.md) on spectral width, intermediate states and state-dependent angles.
* The remaining regime has three nonzero coefficients, each of squared magnitude below half. Can the extra overlap of an optimized determinant lower the pairwise cost? The equal-amplitude argument uses a sum of principal minors. The weighted sum that occurs in the complementary determinant is **different** from the second elementary symmetric function of a weighted orbital matrix. A literal substitution requires checking.
* Search covered product overlaps, determinant approximation, weighted state transfer, later XY control and arbitrary start times. Public manuscript texts, excerpts, abstracts and prior project screens used. No priority claim.

## Comparison

1. Test the conjecture $T_{\min}=\arccos \sigma_{\max}$ for the normalized single-promotion amplitude matrix. Charge the integrated spectral half-width divided by $\hbar$ over the whole finite fixed-number sector. Allow delocalization across auxiliaries, arbitrary final auxiliary states, arbitrary time-dependent one- and two-body controls. Count initial orbital choice as free. Explicitly try to break the complementary overlap step with nonuniform weights and complex phases.
2. Compare the weighted exchange in every occupation sector to the known unrestricted overlap and to exterior calculations in rotated bases. Include zeros, degeneracies, the one-half transition, the acute regime and the wrong sign or allocation of exchange links. Hold out complex spectra, bases and auxiliary states. Seeds 4121 and 4122, algebra and exact evolution tolerance $10^{-9}$. Retain the literal substitution even if it fails.
3. Apply to the [41K](whichwave-proof.md) shape family with $g=\sqrt{1-x}\,g_1+e^{i\phi}\sqrt x\,g_3$. Compare direct time/frequency orbital integration with the finite matrix, including width, phase and independent grid refinement. Use $10^{-7}$ for the converged quadrature. For $x=3/4$ predeclare a local target test after cost $\pi/6$, probability bias at most .01 in each hypothesis and one-sided risk .01 for a midpoint between the ideal unrestricted free-input pairwise ceiling and free preparation alone. Treat the source wave choice, clock, readout and energy budget as separate assumptions. Compare a classical amplitude network and ordinary quantum mechanics.

## Queries

~~~text
1 generalized W state unequal amplitudes fastest generation arbitrary product state geometric measure overlap maximum Slater determinant two body Hamiltonian speed limit
2 generalized W three-qubit optimal product overlap Tamaryan geometric measure entanglement weighted W states triangle circumradius closest product maximal entanglement injective norm
3 time optimal state synthesis weighted W states transfer arbitrary amplitudes one excitation speed limit constrained XY coupling star interactions two body
4 optimal Slater approximation general W type states three fermions six orbitals arbitrary coefficients largest overlap singular value generalized W Zhang Mauser
5 preparing generalized W states one particle time optimal XY couplings qubits spin networks Dicke amplitude engineered dynamics energy bandwidth spectral range protocol
6 unequal amplitudes W class optimal state preparation free initial product states two body terms arbitrary k-local speed limit geodesic
7 geometric entanglement arbitrary W states injective tensor norm maximal product overlap n qubit largest coefficient 1/sqrt2 shared states Tamaryan analytic expressions
8 geometric measure W states closest product overlap largest Schmidt coefficient geometric entanglement W type arbitrary 3 qubit weights
9 W-class complements Slater spectral bound largest overlap optimal Hartree Fock single excitation three orbital pairs inequality exterior algebra Borland Dennis complementary configurations
10 time optimal W general amplitude star spin excitation preparation quantum speed limit optimal control irregular generalized W state Ref. optimal preparation W state qubits XY coupling
11 weighted W Schmidt measure optimal generation Dicke star graph XY one excitation state arbitrary quantum network Hamiltonian optimal time geometric distance qubit
12 arXiv Tamaryan W states generalized largest overlap 1/2 theorem highly entangled product geometric measure entanglement shared states triangle circumradius
13 generalized W states three qubit product overlap W type geometric entanglement analytical expression triangle 4R 1/2 arxiv
14 generalized W state generation in spin star networks XY exchange arbitrary superposition coupling strength weighted W state Hamiltonian quantum state transfer
15 weighted W determinantal state preparation minimum time largest singular amplitude body constraints quantum dynamics Hamiltonian W3 speed limit geometry
~~~
