# 50C · Can an early three-symbol measurement attain the rotational limit?

30 December 2026 UTC · [Source 61901e1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/61901e1ea4771ae9e70fa2994f6480620b885a1a) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Use the [50B independent settings and unknown input](allcuts-proof.md). On exactly one launch in sixteen perform the same three-outcome planar qubit measurement before the time cut. On the rest keep one qubit. Allow arbitrary central decoding after the three angles arrive. Can this attain the exact full-circle memory lower bound despite the failure of blind discarding?

## Prior results

[Compatible radius, Proposition 3](https://arxiv.org/pdf/2302.09060#page=7), [published in Quantum](https://doi.org/10.22331/q-2025-10-31-1902), establishes the planar three-outcome radius. A trine realizes contrast one half by classical processing. [Zhang and Zhang](https://doi.org/10.1209/0295-5075/127/20007) study local hidden states with finite shared randomness. [50B](allcuts-protocol.md) documents the minimum-eigenvalue noise content result and phase-estimation literature. [50A](qubitshare-protocol.md) gives the compression and weight comparisons. The remaining question is uniform domination of a postprocessing of the same trine by this specific family of three-output input effects. Searches included subsequent indexed work. No claim to priority.

## Frozen checks

Try the determinant divided by trace as a uniform lower estimate of the smaller eigenvalue. Target total intrinsic noise at least $1/32$. Use the planar Gram determinant, and if necessary a rigorous interpolation bound. Verify the residual POVM over repeated, perpendicular, hexagon and held-out settings at seed 5003. Check actual response probabilities, matrix positivity, normalization, direct Kraus effects and independent optimization of the classical fraction at fixed settings. Use absolute tolerance $10^{-10}$ for explicit constructions. Check an uninformative trine as a broken control. A failure of a sufficient lower estimate does not refute feasibility. No separate-reader locality assumed.

## Queries

~~~text
1 compatible component weight extraction amplitude unbiased qubit POVMs postprocess trine universal joint measurement hexagon measure simulate classical qubit threshold disk radius planar measurement
2 site:arxiv.org compatibility of all planar qubit projective observables trine POVM simulates noisy equatorial qubit measurements finite outcomes mother measurement 1/2 joint measurement threshold
3 site:arxiv.org minimum shared randomness planar Werner state simulation compatible qubit measurements finite models regular polygon trine shrinking factors 2025
4 site:arxiv.org incompatibility weight simultaneous simulation classical parent residual submeasurement trine qubit observable noise fraction support 2026
5 site:arxiv.org local cloning 3 qubits optimal output phase estimation trine tangent plane measurement trine POVM compatibility compression unknown state weight
6 site:arxiv.org sum of smallest eigenvalues qubits POVM intrinsic noise cloning phase geometry Gram matrix lower bounds antiphase symmetry spherical trine compatibility
7 site:arxiv.org average purity of a planar qubit POVM phase estimation optimal noise content measurement classical qubit fraction input independent
8 site:arxiv.org phase covariant cloning three qubits separable measurements effective observable trine simulator equatorial phase sharpness fidelity
~~~
