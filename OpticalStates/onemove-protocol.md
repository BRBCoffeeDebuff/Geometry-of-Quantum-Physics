# 48J · Can a different initial split make exactly one transfer nearly certain?

30 December 2026 UTC · [Source d9ebe16](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d9ebe16b260d0dad10032b9e9bb8391e81cd4f5f) · [Plan](../RESEARCH_PLAN.md)

## Claim to break

Use the two counts of [48I](twopay.md), resolved before and after **one** passive mixer with fixed total $N$. Its intensity transfer is $1/N$, calibrated to give a mean of one from a full store. Test whether any other split can beat the filled store's probability $(1-1/N)^{N-1}$ of one **net** gain at the receiver. Optimize over all input density operators including sequences depending on $N$. Include all starts and no conditional selection. Try a finite bound first, and failing that determine the limiting optimum. Do not infer a bound on the probability from the earlier second-moment bound.

## Prior work

* [Two-port spin calculation, §II](https://doi.org/10.1103/PhysRevA.89.063819), [imbalanced number inputs, §§II–III](https://doi.org/10.1103/PhysRevA.93.023845), [Koornwinder, Kostenko and Teschl, Theorem 4.2 and Eq. (4.10)](https://doi.org/10.1016/j.aim.2018.05.038) give exact rotation matrix elements, Jacobi structure and bounds. [Haagerup and Schlichtkrull, Theorem 1.1](https://arxiv.org/abs/1201.0495) controls weighted matrix elements. The angle here shrinks with $N$ and the magnetic index is also optimized.
* [Displacement matrix after Eq. (11)](https://doi.org/10.1103/PhysRevE.105.034125) gives the near-end Laguerre comparator. [Saigo and Sako, Theorem 5.3](https://arxiv.org/abs/1407.0792), preprint consulted, explains arcsine limits from slowly varying recurrence coefficients. [48H](latitude-proof.md) gives an oscillator contraction for fixed distance from an end. Credit all these steps. The comparison asks for a uniform maximizing split on the first off-diagonal. Selected primary passages and citation searches did not establish priority.

## Tests

Compute every split by exact polynomial expansion with integer arithmetic for $N=1,\ldots,80$ and selected larger sizes including $127,256,513$. Check small systems independently by matrix exponentiation to $10^{-8}$. Include the opposite edge, zero mixing, changing transmissivity and full swap. Check any recurrence before using it. At $N=32$ compare the best model with a .90 exact-step device, allowance .005, both risks below .01. This is an alternative design to the filled-store test and must not be counted as independent evidence.

## Queries

~~~text
1 maximum single photon transition probability Fock n to n+1 by displacement operator bound 1/e Laguerre associated coherent state witness
2 site:arxiv.org maximum displacement operator matrix elements adjacent Fock states Laguerre n n+1 supremum fidelity generating single photons classically
3 site:arxiv.org Wigner small d matrix entries maximum n n+1 uniform bounds Jacobi polynomial Bernstein inequality beam splitter asymptotic Muckenhoupt
4 site:arxiv.org Krawtchouk matrix maximum transition probability one photon transfer beamsplitter two port n to n+1 Fock particles interferometer exchange catalysis
5 site:arxiv.org Laguerre functions uniform upper bound alpha 1 turning point Laguerre polynomials Krasikov Muckenhoupt sharp upper asymptotics
6 site:arxiv.org two mode linear optics beam splitter photon transfer one photon phase optimal Fock state transition probabilities exactly one photon subtraction addition photon catalysis upper bound
7 site:arxiv.org displacement witness transition coherent single photon adjacent Fock levels population transfer classical pulses Laguerre polynomial maximum population 1/e
8 site:arxiv.org maximum transition probabilities spin J Wigner d uniform asymptotic small angle Jacobi large degree large parameters sharp bound Haagerup Schlichtkrull
9 site:arxiv.org Laguerre functions L_k^1 bounds integral representation Bessel functions characteristic Weyl displacement uniform bounds
10 site:arxiv.org SU(2) Wigner matrices sharp uniform bounds Jacobi Haagerup transition small angle beta Wigner asymptotic weighted Jacobi functions matrix coefficients harmonic
11 site:arxiv.org Jacobi matrix eigenvector delocalization weak limits orthogonal polynomials local arcsine measure recurrence oscillating Wigner distribution quantum probability Saigo Sako
12 site:arxiv.org distribution photon number limit arcsine beam splitter Fock state quantum probability Krawtchouk two input Fock interference Mandel semiclassical
13 site:arxiv.org Sonin function recurrence difference equation Laguerre orthogonal polynomials bound three term recurrence Sonine envelope sturm
14 site:arxiv.org Jacobi Laguerre inequality 1 associated Laguerre polynomials normalized L_n^1 x=1 bounds maximum displacement matrix element n n+1
15 site:arxiv.org Wigner rotation matrix recurrence diagonal matrix elements n n+1 same m fixed difference three term recurrence Givens representation SU(2) boost
16 site:arxiv.org uniform bounds maxima Wigner d matrix diagonal off diagonal entanglement optical multiport beam splitter SU(2) Fock catalysis photons maximum probability
17 site:arxiv.org transition probability one emitted photon stimulated absorption quantum optics discharge driven oscillator Poisson 1/e displaced number states Laguerre step
~~~
