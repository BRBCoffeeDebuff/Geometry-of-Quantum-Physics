# 72G · Can one weakly local cosine fail locality when squared?

1 January 2027 UTC · [Source 002b30be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/002b30bee726cd85e2c09de51cedd91b129fef1e) · [Plan](../RESEARCH_PLAN.md)

## Proposed comparison with prior work

Take the full conditional Gaussian realization in [70X](samepowers.md). Use an even bounded function of a unit-scale field in each positive fiber, with the reference vacuum mean on any absent fiber. Compress the cosine into the field-polynomial space. Test the form relation with a remote bracket for its **ordinary operator square**. Compare with compressing the full squared cosine once. Check whether the weaker condition for this single square already selects the weighted determinacy criterion of [70Z](sharpcriterion.md). The normalization is an explicit physical assumption about the controller.

* [Fewster and Verch, Theorem 3.2, (3.13) and following](https://arxiv.org/pdf/1810.06512#page=11), [CMP](https://doi.org/10.1007/s00220-020-03800-6), and [the later review, p. 8, Unsharpness](https://arxiv.org/pdf/2304.13356#page=8), explain the Schwarz inequality and failure of induced observables to respect products. Their setting couples system and probe. Here the loss of norm comes from projecting onto a possibly incomplete field polynomial orbit.
* Later work on [factorisation](https://arxiv.org/abs/2511.21644) and [causal realizability](https://arxiv.org/abs/2607.12976), preprints as accessed at abstract level, treats the limits of interpreting localizable operations as physical controls. No such implementability is assumed here. A von Neumann algebra membership test alone would not suffice.
* [72F](twopackets-protocol.md) screens polynomial ideals, entire-function methods and indeterminate moments. [72E](spectator-protocol.md) covers compression. The question is whether the **vacuum block of the repeated operation** contains an explicit obstruction to weak locality, as opposed to a generic difference between compressed products. Searches included generalized free fields, later measurement schemes, nonunique gain laws and the lognormal Gram matrix. No claim of priority.

## Registered tests

Use a unit-variance one-packet quadrature $q=a+a^\dagger$ in its free vacuum. For $t=1$ compare applying $\cos(tq)$ before projection with its compression B acting on the polynomial space. Keep both signs of t and a zero coupling. Seek a strict failure of $\langle \Omega,B^2 V^2\Omega\rangle=\langle V\Omega,B^2 V\Omega\rangle$ for log variance four and mean gain one. Check the unrestricted and the recompressed answers on $\Omega$ and $V\Omega/\sqrt{m_2}$. Positive finite gains, high occupation cutoff and near-zero strength are controls. Test normalized Gram projections against orthogonal projection and the oscillator coefficients against matrix exponentials. Increase the polynomial and packet cutoffs independently. Require $10^{-9}$ agreement at refined settings. Give an analytic certificate of any nonzero limiting difference.

One engineered comparison. Prepare the vacuum scale vector. Compare the accepted fraction after a cosine amplitude filter alone against that after adding a separate projection back into a **specified finite** polynomial span. Require agreement with the two calibrated predictions to five theoretical standard errors plus one count at 1,000 and 10,000 trials. Seed 72007. For the 10,000 sample reject equal rates if the first exceeds the second by .08. Aim for both risks below .001 allowing .01 absolute bias per arm with independent preparations. Calibrate gain encoding, filter phase and reference subspace, reset and loss. Count missing acceptances. The filter alone is not a complete readout. Count its complement too. This cannot verify a field-domain assumption by finite data.

## Search log

~~~text
compression of local observables POVM commutativity spacelike separated weak commutant Wightman localization Naimark unsharp relativistic quantum fields cyclic polynomial
quantum field measurements induced observable spacelike commutation compression products system probe Fewster Verch local causal instruments
Klauder generalized free fields indeterminate moment problem Wick powers generalized white noise central commutator self adjoint operator closures locality
"indeterminate" lognormal moment field polynomial closure Weyl operators commutativity bounded functions field compression quantum
orthogonal projection powers lognormal v^n closed subspace explicit formulas distance reproducing kernel Stieltjes Wigert Chihara powers
normalized field central commutator apparatus two local detectors commutation unsharp effects measurement operators Wightman moment problem
local operators relative commutation compressed observables covariance measurement POVMs algebra product Wightman field spectral projection
"Quantum fields and local measurements" Fewster Verch induced observables product not homomorphism Schwarz inequality arXiv 1810.06512
site:arxiv.org "induced observables" "Schwarz" Fewster Verch observable measurement homomorphism product
site:arxiv.org local measurements QFT induced observables homomorphism product analyticity measurement scheme causality follow up 2025 2026
site:arxiv.org weak commutant Wightman fields unital compressions covariance POVM spectral measure GNS determinate polynomial self adjoint theorem
Stieltjes Wigert geometric q gram Hankel monomial lognormal reproducing kernels limits norms powers indeterminate orthogonal
~~~
