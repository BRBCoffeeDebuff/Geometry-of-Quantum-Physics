# 41R · Does a fourth pair change the shortest route?

29 December 2026 UTC · [Source dccd2d8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dccd2d85cb356e954216cc29638d8dfbbe43bac7) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Test the angle rule of [41Q](oneangle-proof.md) on four or more active pairs. Consider one large promotion amplitude $\cos\theta$ and equal remaining amplitudes $\sin\theta/\sqrt{r-1}$. Keep all controls one- or two-body on the whole fixed-number sector. Allow a free initial determinant, time dependence, auxiliary modes and local readout as in [41P](helpers-proof.md).

* The [W generation paper, §V C, Fig. 5 and discussion](https://arxiv.org/pdf/2303.09238#page=7) studies larger systems with fixed all-zero initial spins and permutation-symmetric couplings. [The star and branching literature](oneangle-protocol.md) covers single-excitation distribution. Earlier [central spin work, Dicke basis after Eq. (2)](https://arxiv.org/pdf/1403.4900#page=2) motivates the standard angular momentum enhancement at intermediate polarization. Treat the uniform exchange spectrum as prior work. Compare [token-graph spectra](https://www.sciencedirect.com/science/article/pii/S0024379524000429) and [the Laplacian study](https://arxiv.org/abs/2012.00808). Adjacency generates a pure exchange.
* [Slater–Condon rules, §6.6, two mismatches](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Advanced_Theoretical_Chemistry_%28Simons%29/06%3A_Electronic_Structure/6.06%3A_The_Slater-Condon_Rules) imply that a double substitution has the same two-body integral for different spectator configurations up to determinant signs. [The weighted W overlap screen](oneangle-protocol.md) and [41K §4](whichwave-proof.md) fix the free ceiling for a dominant component.
* The remaining issue is whether an arbitrary driver can evade the higher-excitation cost while following a path almost as short, possibly by changing the initial determinant. Screen included speed limits, one-excitation spin chains, angular momentum coupling, token graphs, electronic matrix elements and later protocols. Access via public manuscripts, abstracts, books and journal excerpts. No priority inference.

## Fixed comparison

1. Price a star exchange twice, in a single-promotion subspace and on the whole sector. For arbitrary time-dependent controls seek a quantitative obstruction at $r=4$. If a gap survives, derive its leading behavior as $\theta$ tends to zero at fixed $r$. Check arbitrary initial determinants and hidden modes. Distinguish a conjectured optimal driver from an asymptotic statement.
2. Verify fermionic matrix elements directly, including arbitrary one- and two-body terms, with independently constructed spin sectors and unequal phases. Include a generator restricted by hand to a single promotion as a broken control. Compare matrix exponentials with the predicted rotation and a numerical stepper. Algebra tolerance $10^{-9}$ and refined state tolerance $10^{-8}$, seeds 4123 and 4124. Hold out five and six pairs. Keep failed extensions.
3. Select $\theta=.20$ radians for a worked example from the exploratory scalar scan of .05 to .45. At cost .20 test the original certainty claim against any proven pairwise ceiling on local target fidelity. Use one prospective comparison, midpoint, one tenth of the gap for bias and .01 one-sided risk. Examine feasibility and compare conventional fermions and an ordinary amplitude network. Other examples are explanatory only.

## Queries

~~~text
1 four qubit W state fastest two-body Hamiltonian minimum time arbitrary product initial single excitation XY star graph spectral radius three leaf central spin
2 W4 state generation optimal control time cost two-body Hamiltonian speed limit using single excitation multi excitation Dicke symmetric spin sector energy range
3 XY Hamiltonian star spectrum Dicke Tavis Cummings central spin eigenvalues multi-excitation blocks K1,3 symmetric power graph free fermions hard core bosons graph
4 minimum spectral range operator extension number preserving two-body Hamiltonians one excitation sector four particles two body fermionic terms spectral diameter XY spin exchange invariant subspace
5 spectra symmetric squares star graph adjacency eigenvalues token graph complete bipartite star doubled odd graph Johnson incidence matrix
6 N-qubit W state speed limit spectral bandwidth two-local Hamiltonian initial state single site star spin network lower bound symmetric product states GHZ
7 XX central spin model homogeneous spin bath exact solution eigenvalues sqrt(n (N+1-n)) angular momentum spin star dynamics Dicke state flip flop coupling
8 site:arxiv.org central spin homogeneous XX star model homogeneous exact dynamics spin bath collective angular momentum coupling Dicke states matrix elements
9 time optimal W state preparation 4 qubits k-local amplitude constraint one excitation spectral normalization globally speed fixed product input state W4 GHZ states Cieslinski
10 token graph star K1,n 2 token graph cycle length 6 star K1,3 spectra adjacency hard core bosons pair hopping
11 minimum time arbitrary product initial states W speed limit two-body star matrix elements saturation constrained brachistochrone subspace geometry 2026
12 Slater Condon transition matrix elements two orbital substitutions independent of spectator occupations double excitations matrix elements Slater determinants two-body Hamiltonian
~~~
