# 62O · Which missing record hides the phase of a superposition?

31 December 2026 UTC · [Source 77719d0c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/77719d0caae379ed58b36b1fabeeaecf733f02e2) · [Plan](../RESEARCH_PLAN.md)

## Screen and observable

Prepare a coherent binary label, transported with the wave. Only label one triggers the flips of [62N](prefix.md). Compare the final state with the corresponding incoherent input mixture. How large a probability difference can any single test see if the observer controls the moving wave and only the first $M$ bits? What changes if the position is also lost? Test whether every fixed prefix can lose all distinguishing power while a global reversal retains it. Allow energetic and free records.

* [Allahverdyan, Balian and Nieuwenhuizen, §2.3, pp. 25–26](https://arxiv.org/pdf/1107.2138#page=25) follow Hepp and Bell on the infinite spin apparatus and detecting the difference with a nonlocal observable. See also [Sewell, introduction](https://arxiv.org/pdf/math-ph/0505032#page=2). Local disappearance of interference without a selected outcome is established prior work.
* [Miatto et al., PRA 92, 062331](https://doi.org/10.1103/PhysRevA.92.062331), [Eqs. 4–6](https://arxiv.org/pdf/1502.07030#page=2), as well as [29R](../LoopPhase/patch-protocol.md), [35F](../OutcomeGeometry/slice-protocol.md) and [26N](../Fields/choice-protocol.md), give the trace-norm method for accessible coherence. Use it and the standard binary state discrimination formula as prior. The comparison here is between two preparations using one final binary effect. Seek the exact reduction to a position probability, the energetic threshold for losing access and a smaller-observer counterexample. Selected full texts and preprint versions only. No priority claim.

## Design

Use equal positive label amplitudes, $M=7$, time 60 in [62N](prefix.md) units and coefficients $0,1/4,1/2,1$. Compute the best contrast for coherent versus mixed labels and for opposite phases. Compare no bits, a prefix and complete access. Hold out loss of position. Check direct partial traces with explicit spin and position spaces in short systems with nonuniform gaps, unequal amplitudes and complex phases. Include a missing early bit despite access to later bits, and test global inversion before measurement. Require absolute error below $10^{-9}$, refine the far wall separately.

Use 10,000 fresh trials on each preparation in four pairs of settings for an opposite-phase comparison, with 0.005 systematic bias per sample mean. Reject finite predictions for a prespecified optimal test at a difference error above 0.060. Compare an artificial phase randomization control. Do not infer irreversibility from losing access.

## Search log

~~~text
site:arxiv.org Coleman Hepp model Bell 1975 measurement local observables infinite spin chain decoherence superposition interference disappearance reversibility algebra quantum measurement
site:arxiv.org operational distinguishability superposition mixture environment fragments quantum eraser trace norm which path accessible spins redundancy decoherence recovery visibility fidelity
site:arxiv.org "Coleman-Hepp" "Bell" "local" spin system infinite chain observables disjoint states measurement decoherence
site:arxiv.org Englert complementarity fidelity quantum erasure environment access interference unobserved part visibility trace norm distinguish coherent superpositions improper mixture
site:arxiv.org quantum Darwinism coherence access subset of spins partial trace measurement coherence recovery environment records trace distance 2026
~~~
