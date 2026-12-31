# 61V · Does one boundary link limit the number of states behind a detector mark?

31 December 2026 UTC · [Source ad17a529](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad17a529466cbfdbec3d3f96947d83cc918c0bcb) · [Plan](../RESEARCH_PLAN.md)

## Screen

Define a fixed orthogonal split into source side and receiver side in a finite state space. The incoming mode and independent ready preparation begin entirely on the source side in this description. Require that an accepted reading end in a specified part of the receiver side. Identify the rank and trace norm of the instantaneous crossing block of the angular-frequency generator. Distinguish this rank, the rank of the transfer after a finite time, and the dimension in [61U](capacity.md). A narrow channel reused over time is the control. Does the least integrated crossing strength force one payment when the receiver is allowed extra residual states?

* [Christandl et al., PRL 92 (2004), Eqs. 14–15](https://arxiv.org/pdf/quant-ph/0309131#page=3), [DOI](https://doi.org/10.1103/PhysRevLett.92.187902), and [Karbach and Stolze, PRA 72 (2005), Eqs. 8–9](https://arxiv.org/pdf/quant-ph/0501007#page=2), [DOI](https://doi.org/10.1103/PhysRevA.72.030301), already give the mirror chain. [Yung, PRA 74 (2006), Eq. 8](https://arxiv.org/pdf/quant-ph/0603179#page=2), [DOI](https://doi.org/10.1103/PhysRevA.74.030303), and [Kay et al., p. 1](https://arxiv.org/pdf/1609.01854#page=1), manuscript version, study the largest link times duration for end transfer in a chain. Treat the mirror and this speed scale as prior.
* [Neretin, Geom. Dedicata 86 (2001), Theorem A](https://arxiv.org/pdf/math/0005059#page=3), [DOI](https://doi.org/10.1023/A:1011974705094), gives the triangle inequality for any symmetric norm on principal angles. [Miller, Adv. Opt. Photon. 11 (2019), §3.8](https://arxiv.org/pdf/1904.05427#page=15), [DOI](https://doi.org/10.1364/AOP.11.000679), describes a sum of squared optical singular values. [Fung and Chau, PRA 89 (2014), Theorems 1–4](https://arxiv.org/pdf/1402.5025#page=4), [DOI](https://doi.org/10.1103/PhysRevA.89.052306), optimize a measurement implementation with a different cost on the unitary.
* [Freedman and Headrick, CMP 352 (2017), §2.1](https://arxiv.org/pdf/1604.00354#page=5), [DOI](https://doi.org/10.1007/s00220-016-2796-3), discuss a geometric flux in holographic entanglement. We have a finite direct sum of configurations with specified dynamics. No bulk metric, area-entropy law, local tensor factorization or gravitational interpretation is assumed.
* The question left after screening is whether a mixed apparatus can reduce the integrated crossing cost of a uniform probability guarantee, and which equality statements constrain the residual payment. Angle metrics, singular-value majorization and perfect transmission are prior. Searched communication, optics, quantum control and geometry with selected papers and later citations. No priority inference.

## Before computing

Check the sum of the principal angles against the integral of the trace norm of the crossing block. Compare this to the angles inferred from input acceptance probabilities with a mixed ready state. Try a mirror with $2N$ sites for $N=2,4,8$ and hold out 3 and 7. Compare direct diagonalization with a differential solver, a missing central link, imperfect timing and changed internal links. For random piecewise constant controls test the mixed and pure inequalities and their equality limits. Use stable subspace angles near perfect transfer. Algebraic tolerance $10^{-8}$. Test fixed and variable payment models with identical costs, input behavior and conservation.

One illustrative experiment uses the four-input chain with full final transfer. Keep all 1,000 launches, uniformly random input labels, and read the receiver energy on individual trials. Distinguish a fixed payment of 2 from payments of 1 and 3 by counting accepted readings outside $(1.5,2.5)$, midpoint rule with at most 0.05 absolute bias. Check a wave-return comparison separately. Direct receipts distinguish these models under quantum mechanics. A linear wave array tests transfer amplitudes alone.

## Search log

~~~text
site:arxiv.org number transmitted modes bound singular values rank coupling finite time communication through boundary transfer matrix time dependent interaction integrated speed spatial degrees of freedom Miller
site:arxiv.org quantum speed limit unitary subspace sum principal angles leakage off diagonal coupling unitarily invariant norm Grassmann geodesic trace norm
site:arxiv.org Grassmannian unitarily invariant norms principal angles minimal geodesic distance weak majorization Neretin angular metrics
site:arxiv.org perfect quantum state transfer spin chain rank one cut many orthogonal states mirror inversion Krawtchouk chain qudit channel capacity boundary speed bound
site:arxiv.org single site quantum communication many qubits time flow rate quantum spin chains perfect mirror inversion multiple messages parallel
site:arxiv.org quantum energy fluctuation charging exactly identical coupling power dynamics output energy hidden modes unitary clock one link
site:arxiv.org holography information capacity boundary dynamics entanglement rate small incremental entangling fast information flow area law 2025 2026
site:arxiv.org time dependent bosonic channel information communication speed limit boundary singular values quantum state transfer rank communication bottleneck 2026
site:arxiv.org perfect mirror inversion spin chains eigenvalue spacing speed limit coupling Yung bound Kay 2026 information transfer speed
site:arxiv.org optimal speed for transferring quantum states multiple qubits path spin chain sum principal angles time optimal state reversal bandwidth locality 2026
site:arxiv.org quantum state transfer off diagonal blocks energy coupling Hamiltonian angle bound Jordan angles unitary sum action Davis Kahan subspaces
site:arxiv.org transfer singular values ancilla mixed contractions Ky Fan unitarily invariant norms interpolation trace norm operator norm linear map singular majorization
site:arxiv.org cost of unitary time energy singular values arcsin quantum channel Fung Chau dilation measurement POVM channels physical cost
site:arxiv.org 2026 speed limit subspace Grassmannian Schatten 1 norm geodesic graph transport network edge rate optical fields angle
site:arxiv.org geometries isometries unitarily invariant norms proof Ky Fan k norms K functional interpolation matrix min operator norm trace norm decomposition Eckart Young
site:arxiv.org Grassmann complex principal angles unitarily invariant metric geodesic length norm theorem sum angles Qiu Zhang Alvarez
~~~
