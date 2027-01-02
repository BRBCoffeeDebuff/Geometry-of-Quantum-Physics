# 72J · Can a reversible noisy meter turn the bracket test into a count contrast?

1 January 2027 UTC · [Source 2a73f556](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2a73f55688bf1e10af76f674f0575acd82bfad51) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Use the fixed four choices of [72I](onedial.md). A new physical premise gives coherent forward and inverse access to a single binary meter including every environmental register and its random choice of setting. Seek a contrast of complete trial frequencies for the normalized form difference, with coherent access to three selected scale states but without measuring V. Compare with the full space, an extra projection and loss of the control phase. Count the necessary precision. Screen before deriving the circuit and simulating.

## Closest results and searches

* [Marriott and Watrous, proof of Theorem 3.3, steps 2a–b](https://arxiv.org/pdf/cs/0506068#page=9), [Computational Complexity 14, 122–152](https://doi.org/10.1007/s00037-005-0194-x), already run a verifier and its inverse and check the clean auxiliary inputs. [Gilyén et al., projected unitaries p. 4 and Lemmas 52–53](https://arxiv.org/pdf/1806.01838#page=46), [STOC 2019](https://doi.org/10.1145/3313276.3316366), cover linear combinations and products of matrix blocks. The circuit identities are prior art.
* [Arvidsson-Shukur et al., Fig. 7](https://arxiv.org/pdf/2403.18899#page=21), [New J. Phys. review](https://doi.org/10.1088/1367-2630/ada05d), describe an interferometric measurement of ordered products. [Araújo et al., pp. 1–2](https://arxiv.org/pdf/1309.7976), [New J. Phys.](https://doi.org/10.1088/1367-2630/16/9/093026), explain limits on controlling an unknown operation. We assume known preparations and a reversible meter and seek to avoid controlling an unknown unitary.
* [72G](compressedcos-protocol.md) and [72I](onedial-protocol.md) cover induced observables, locality and products. A causal implementation of a global projection is not assumed. [Maurer and Pontil, Theorem 4](https://arxiv.org/pdf/0907.3740#page=2), arXiv version, give a sample-variance confidence bound. Compare a simpler count cap and ordinary Bernstein. Searches also covered measurement tomography, quantum algorithms and probe control. Inspected the listed locations, with incomplete access to later citations. No claim of priority for a special combination.

## Declare the comparison

At log variance four use the vacuum monomials of degree 0, 1, 2 normalized individually, the two orthogonal packets and the upper-tail detector of unit noise at ±1. At random choose one of the four settings with equal probability and record a bit signed as in D. Keep the purification of this randomizer. Use a phase reversal of one bit value, run the meter backward and check **all** auxiliary registers. Compare a balanced coherent pair of inputs 0 and 2 with input 1. Score a failed return as zero. The unprojected theory must give a vanishing normalized identity, even at fixed finite positive gains with the correct moment normalization. Test complete dephasing and an inverse with no phase reversal as broken controls.

Compute the restricted finite meter by a fresh quadrature or explicit integration of the packet amplitudes and finite Gram coordinates. Derive return rates by a unitary dilation, then compare the normalized expression against the 72I value .07085983295 within $10^{-8}$. Vary occupation, degree and numerical integration separately. Check unitarity and all probabilities to $10^{-9}$. The programmed finite meter may use only the exchange-symmetric vacuum and antisymmetric output sector relevant to the contrast. Keep truncation distinct from sampling.

For a signed return Y in the balanced arm, and ordinary binary return Z in the other, predeclare the raw difference of sample means $\bar Y-e^{-8}\bar Z$. Choose phase so the target is positive. At two billion independent shots per arm reject a zero true difference above $2.9\times10^{-6}$ provided the fraction of nonzero Y outcomes is at most .0005. Otherwise report inconclusive. Require both error risks below .001 for the finite programmed alternative and the stated null allowing at most $5\times10^{-7}$ total systematic bias in this contrast. Budget out the case with underlying nonzero probability above .0006. Also simulate two million per arm for scale, without testing at that size. Sample aggregate multinomial counts, seed 72010. Require agreement to five standard errors plus two counts. Calibrate fringe phase, auxiliary return, loss, randomizer signs, state amplitudes and the overlap normalization separately. No inference from a failed calibration.

## Search log

~~~text
coherently implement quantum POVM effect amplitude uncompute meter block encoding U dagger projection U Naimark effect operator Hadamard test
Hadamard test measuring expectation product two POVM effects coherent instrument inverse Naimark dilation block encoding quantum measurement
Gilyén Su Low Wiebe 2019 block encoding POVM measurement inverse projector projected unitary encoding linear combinations Lemma product
coherent measurements of products POVM sequential weak values interferometry Kraus operators Naimark effect Kirkwood Dirac quasiprobabilities Hadamard tests
quantum state discrimination black box POVM incoherent outcome repeated measurements product of effects measure without coherent access classical shadow tomography
measurement effects as Kraus operators U inverse coherent access amplified QMA Marriott Watrous alternating measurements acceptance probabilities
quantum measurement instrument quantum field theory control coherent measurement interference vacuum Naimark dilations local operations probe
standard measurement protocol quantum singular value transformation algorithms projecting onto good subspace and uncomputing amplitude estimation QMA in place amplification
statistical sample complexity direct measuring difference of probabilities small relative error weak signal variance empirical Bernstein exact binomial test no postselection
product operator measurement Lüders versus effects squared conditional probabilities Naimark quantum test energy limitations
Marriott Watrous quantum arthur merlin games strong error reduction QMA 2005 DOI
"block encoding" "POVM elements" coherent access Naimark dilations measurement quantum algorithm uncompute effect access instrument inverse
"block encoding" "POVM" PGM circuit uncomputing pretty good measurement optimal tomography approximation 2025 2026
no control of unknown operation quantum black box coherent controlled U Araújo quantum control unknown operations quantum experiments
"domain" quantum field measurement local detector coherent probe product POVM effect compression time reversal probe inverse Fewster
concentration Bernstein inequality independent bounded sample variance empirical Bernstein theorem Maurer Pontil arxiv
~~~
