# 39Y · Does nearly perfect removal require a useless signal?

29 December 2026 UTC · [Source 5105a83](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5105a8340d522341354fa6ea3edcd34838c8844a) · [Unrestricted success law](undo-proof.md)

## Originality screen

For the same photon $\Psi=X\Omega$ and the same pair of accessible quadratures, put a ceiling on the ratio of the blank signal rate $d$ to the photon signal rate $p$. Ask when the **conditional full-field vacuum probability** can approach one and whether this changes the leading success law.

* [39X prior work](undo-protocol.md) covers exact and approximate measurement reversal, including Ueda's truncated inverse. [Terashima, § on physical reversibility, manuscript p. 7](https://arxiv.org/pdf/1604.04838#page=7) requires recovery of unknown inputs on a measurement branch. [Later weak measurement work, Eqs. (29)–(32)](https://arxiv.org/pdf/2512.00746#page=4) relates reversal probability and information after a null result. Here the excitation is prescribed. A blank is a second independent input to the same yes filter.
* [Stochastic approximate conversion, Theorem 1, Eqs. (19)–(20)](https://arxiv.org/pdf/2111.12646#page=4), accepted in Quantum, bounds probability and fidelity via resource measures. [Local Gaussian discrimination, introduction](https://arxiv.org/pdf/2609.01373) studies preserving the initial state during discrimination. [Optical heralding with dark counts](https://arxiv.org/abs/1704.04002) models imperfections in a herald. The current cost is intrinsic response to a vacuum input, with perfect pointer readout permitted. [Gulla and Skaar, Thm. 16](https://arxiv.org/pdf/2610.30473#page=26) exclude perfect silence for an interval. We ask about a nonzero **relative** floor while also changing a known state.
* [Clason, Theorem 3.5 and discussion](https://arxiv.org/pdf/2001.00617#page=23) cover minimum-norm least squares by orthogonal projection. [Weighted pseudoinverse](https://doi.org/10.1137/24M1686073) is a known method. Do not count solving normal equations as an advance. The comparison left to check is the weighted inverse cost for this infinitely supported oscillator input, including physical boundedness of each approximant and the simultaneous success exponent.
* Followed the bounded reversal work into information tradeoffs and compared newer discrimination results with conditional photon heralding. Used manuscript versions except where indicated. The weighted pseudoinverse journal item was screened by title and metadata. Searches are limited, including noisy results for dark counts. No claim of originality.

## Frozen comparison

Use the domain, output and conventional comparators of 39X. Keep the whole line including the inaccessible partner. Admit arbitrary bounded operations on the one measured mode. Retain the original inverse that failed at 16 levels. Check a second inverse selected to reduce its action on the Gaussian blank and include a simple control fixing the free column to zero. Distinguish a lower bound that follows from just one component from a sharp all-instrument limit. Test the boundary value of any threshold. A ratio below one is necessary for a positive signal to favor the photon, with no priors assumed. Include finite performance and the effect of independent extrinsic dark events. No claim of an implementable pulse coupling solely from a bounded matrix.

Test the cubic and overlaps 0.5 and 0.98, holding out 0.2 and odd cutoffs. Compare direct constrained finite matrices with a second calculation and bound the effect of discarded weights. Check at 2, 4, 8, 16 and 32 levels. Require agreement of ordinary probabilities and limiting cost within $10^{-9}$ where finite arithmetic permits. Track any changes to norm, parity and completeness. Use one primary blank comparison and estimate the precision for testing a ratio. Distinguish the three goals of recognizing, removing and paying for a photon.

## Searches

~~~text
1 site:arxiv.org probability detecting one photon two mode squeezed state local measurement dark counts false positives successful vacuum output absorption optimal heralded fidelity filter
1 site:arxiv.org photon subtraction filter fidelity success probability false positive thermal vacuum conditioning quantum field detection local signal to noise postselection
2 site:arxiv.org inverse weighted Moore Penrose dark counts probabilistic quantum operation discrimination and state transformation fidelity heralded approximate conversion postselected constrained probabilities
2 site:arxiv.org optimal state dependent photon detector local filter postselected fidelity two Gaussian states quantum operation fixed false alarm probabilities fidelity constrained
3 site:arxiv.org local operation inverse squeezing photon operator X reversal success probability discrimination quantum measurement tradeoff reversibility information filter dark count optimality
3 site:arxiv.org optimal reversal quantum measurement uncollapsing constraints information disturbance quantum operation reversibility 2025 2026 signal dark counts
4 site:arxiv.org photon detection vacuum noise finite mode chiral interval optimum discrimination fidelity return field vacuum absorption success probability Skaar 2026 Gulla location
4 site:arxiv.org localized detection displacement photon one particle vacuum heralded local return vacuum post measurement conditional dark counts success state one photon vacuum operator filter
5 site:arxiv.org Gaussian state excitation local reversal bounded inverse state approximation least norm Hilbert Schmidt quantum operations heralded reversal SLOCC error threshold
5 site:arxiv.org "weighted generalized inverse" minimal norm solution Hilbert spaces weighted least squares generalized inverse operator equations Hilbert Schmidt
6 weighted generalized inverse invertible operator weighted least squares theory minimum norm inverse Hilbert spaces Penrose minimum norm theorem linear equations general solution
6 site:arxiv.org "Weighted Least Squares" generalized inverses Hilbert space operator equations weighted inverse solution minimizer
7 site:arxiv.org 2025 2026 "the quantum measurement reversal" information gain reversibility optimal heralded photon subtraction relative probability dark counts recovery fidelity exact inverse operator photon detection
7 site:arxiv.org dark counts conditional fidelity local operation dark counts post-selection tradeoff optimal success probability transform Gaussian mode TMSV restore to vacuum after quadrature excitation
~~~
