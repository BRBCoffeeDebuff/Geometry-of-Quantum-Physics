# 61W · What if the boundary cost is minimized subject to the smallest accepting dimension?

31 December 2026 UTC · [Source 257f73bd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/257f73bdca029ce090349eb80fce8536d723b141) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis after the negative examples

In [61S](smallest.md) and [61U](capacity.md) a minimal sector admitted different payments. In [61V](one-link.md) a minimum crossing cost did too. Impose both objectives **in a specified order**. Require a uniform probability floor $p>0$ on all $N$ incident modes, an independent mixed preparation and a closed unitary with all acceptance on the receiving side. Restrict the entire accepted space to $k\le N$ directions first, then minimize the integrated trace norm of the crossing generator. Minimize over preparations as well as contacts. Does saturation select a usable structure? If so, does a sharp compatible receipt with input-independent conditional mean have a variance? Check the opposite order and the case where $k$ does not divide $N$.

## Prior work

* [61V's screen](one-link-protocol.md) covers the established angular distance and measurement cost literature. The lower estimate by convexity and singular values is an immediate consequence of that geometry. [61Q](mixed-ready.md#uniform-response) already constructs some divisible cases. The target is equality for the **mixed** preparation under the accepted dimension constraint, and what this does to allowed meter statistics. [61T](range.md) and [61U](capacity.md) give independent high-success restrictions without an angle minimum.
* [Guryanova, Friis and Huber, Quantum 4, 222 (2020), §II and Appendix A.III](https://arxiv.org/pdf/1805.11899#page=3), [DOI](https://doi.org/10.22331/q-2020-01-13-222), study physical ideal pointer measurements including faithfulness and preparation. An input-independent herald on a subspace needs none of their complete measurement properties. [Buscemi, PRL 99, 180501 (2007), Eq. 6](https://arxiv.org/pdf/quant-ph/0611111#page=4), [DOI](https://doi.org/10.1103/PhysRevLett.99.180501), treats correction and environmental information. [54J](../OpticalStates/silentletter-proof.md) already analyzes equality for a single accepted vacuum row.
* Standard polar decomposition, Jensen, trace duality and the equality condition in Cauchy–Schwarz are taken as prior. Indexed searches of minimum measurement cost, optimal control, rank and mixed ancillary protocols, including later work, were partial. We make no claim of originality.

## Checks before computing

Compare the $N=4,k=2,p=1/8$ hidden-payment contacts to the best cost under the same success requirement with arbitrary allowed preparation. Include the looser unrestricted angle optimum, exact rotated contacts, changed weights, unequal singular values and the constant-mean failure. Check $k=1,2,3,4$ at several values of $N/k$, with nondivisible controls at $N=3,5$. Independently compare joint exponentiation, normalized conditional probabilities and subspace angles to $10^{-8}$. Retain the old mixed preparation as a fixed-input constraint to expose any relocated assumption.

Compare angle costs at a specified coupling budget and the ability to choose inputs giving extreme means. If a minimum forces a single payment, distinguish this from fixing its value. Include an observational control using a second output energy and a predeclared count of 1,000 attempts at a midpoint of ideal joint rates, with adverse bias 0.01. Treat a finite-precision exclusion of all near-minimizers as a distinct task.

## Search log

~~~text
site:arxiv.org rank constrained measurement resource unitary dilation angle convex Ky Fan Schmidt singular value equality recovery uniform success probability quantum instrument
site:arxiv.org optimal control quantum measurement resources minimal integrated transformation angles hyperspace quantum channel postselection ancilla environment compression cost
site:arxiv.org matrix trace norm dual equality unitary optimal Stinespring trace norm polar decomposition saturation effective measurement reversible quantum action speed limits
site:arxiv.org equality case Holder inequality Schatten classes Cauchy Schwartz trace norm Hilbert Schmidt quantum information
site:arxiv.org trade off apparatus dimension and time quantum measurement cost postselected map projective measurement mixed ancillary state 2026
site:arxiv.org rank constrained generalized measurement POVM implementation Hartley entropy minimal support postselection success instrument projection mixed apparatus general non-divisible dimensions
site:arxiv.org quantum measurement effect matrix decomposition maximally entangled subspace minimal size Kraus rank mixed ancilla quantum marginal admissible dimensions
site:arxiv.org Grassmann distance singular value list evolution Hamiltonian minimal norm direct rotation principal angles geodesic 2025 2026 unitary
site:arxiv.org dimension and entropy of measurement premeasurement instrument extremal contractive maps purity channels hidden state preparation ancilla 2025 2026
~~~
