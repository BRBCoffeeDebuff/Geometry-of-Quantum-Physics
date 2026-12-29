# 36Z · Can a finite multimode device replace the isolated drive?

29 December 2026 UTC · [Source 246983c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/246983c7467f3ad00da2c6d1c5a3ea4c7cf319ce) · [Clock sequence](isolate.md) · [Single-mode echo](echo.md)

## Question before calculation

Assume a finite set of calibrated modes and an active device carrying displacements by a known nonpassive symplectic matrix. Include arbitrary passive rotations, repeated independent uses, scan substitution and mixture randomization as in 36U, now for entire measured joint distributions. In passive coordinates that diagonalize the action, give every mode a common quarter turn between two passes. Require perfect all-quiet return on blank. Does this suffice to obtain an isolated drive, and must the effective transmission be the same in every active direction? Compare whole-scan covariance with merely getting the amplitudes right. Separate actual spectators from unobserved memory. No Gaussian dynamics postulated on unknown inputs.

## Prior results

* [Braunstein, quant-ph/9904002, Bloch–Messiah theorem and corollary after Eq. 5](https://arxiv.org/pdf/quant-ph/9904002#page=2) already reduces any finite linear bosonic transformation to two passive networks around independent stretches. [Universal interference-based construction, 2112.08208, p. 4, steps i and ii](https://arxiv.org/pdf/2112.08208#page=4), following [2007.02385](https://arxiv.org/abs/2007.02385), isolates a selected mode by sandwiching multimode transformations with local symplectic controls. The available passive networks here can mix every pair of modes. Credit the waveform reduction and interference principle to prior work.
* [Holevo, 1111.3552, Eq. 11](https://arxiv.org/pdf/1111.3552#page=4) is the standard linear bosonic channel multiplier. [Heinosaari, Holevo and Wolf, 0909.0408, product Eq. 2 and §4](https://arxiv.org/pdf/0909.0408#page=5) give the composition rule and reversibility condition $Y=0$ for Gaussian quantum channels with physical inverses. Those results concern channels on the underlying state space. Here only available measured scans are inputs, noise in the scan update can have either sign and an inverse on all quantum states is unavailable. See the [single-mode search](echo-protocol.md) for the normal decomposition and loss ambiguity. Indexed preprint versions cited throughout.
* What remains to check is a common scalar on that restricted domain from **one** blank return. Try composing inverse circuits and repeating a loop whose action on shifts is identity. Compare a single selected marginal to the joint test. Searches by optical extraction, controllability, reversibility and phase-space probability gave no verified identical restricted-domain theorem. Some results are snippets only. Priority unresolved.

## Frozen comparisons

1. Choose calibrated modes with diagonal gains 2 and 1.4 in passive bases, mean zero, effective transmission .5. Add a held-out third mode of gain 1 and a separate test with two equal gains. Use deterministic real symplectic matrices with fixed passive mixing angles. Compare an ordinary quantum state before common attenuation against a calculation on measured scans. Check the finite echo, arbitrary passive changes of basis, stepwise versus net-circuit predictions, removal of auxiliary modes and agreement to $10^{-9}$ absolute. Test any surviving claim of equal transmission with unequal candidate coefficients .25 and .75 or an added cross term. Keep failure cases. Check whether arbitrary small peak error is enough without a resource bound.
2. Deliberately break the full-statistics inference by adding centered displacements after each stretch. Keep the same amplitude map. For a primary physical contrast use the two active gains above, common transmission .5, independent Gaussian jitter of standard deviation .2 **per real measured coordinate** on each pass, then measure joint silence in the two-pass quarter-turn echo. Other diagnostic settings do not enter the decision. Use a one-sided .01 binomial test with baseline nonquiet probability at most .005 independently bounded, allowance .005 absolute on the noisy prediction, and target power .95. Count every trial. Cross-check by quadrature or direct random Gaussian draws, seed 360626 with separate refinement. Compare with the unperturbed conventional quantum prediction. A nonquiet excess checks implementation of the echo, without identifying its cause.

## Search ledger

~~~text
n9001  optical control multimode squeezing interacting bosons isolate single mode echo inverse discrete passive rotations multimode Bloch Messiah extraction double pass
n9002  universal continuous variable quantum optics squeezing arbitrary active symplectic transformation twice euler decomposition linear optics optical elements single mode generation controllability passive
n9003  single mode squeezing extraction optimal single mode squeezing multimode Bloch Messiah double-pass optical parametric amplifier inverse suppress higher order modes
n9004  gaussian unitary interference adaptive control universal quantum interface local phase shifts two applications decoupling symplectic circulator unwanted mode transducer squeezing multipass
n9005  Gaussian reversible quantum channel covariance action of displacements Gaussian operation reversible transform arbitrary input unknown shift channels inverse vacuum reference
n9006  site:arxiv.org 'Interference-based universal decoupling' passive squeezing Gaussian bosonic decoupling universal interactions arbitrary fixed gate
n9007  site:arxiv.org passive linear optics fixed active Gaussian transformation universal synthesis Bloch Messiah squeezing arbitrary interferometers arbitrary symplectic matrix given single entangling gate decoupling spectator
n9008  site:arxiv.org mode selective unwanted suppression amplifiers squeezing phase rotations double pass quadrature amplification parametric downconversion temporal mode interferometry
n9009  site:arxiv.org nonclassical optical transformations squeezing recovery universally single mode from arbitrary symplectic gate repeat two passes geometric unitary squeezing cost
n9010  site:arxiv.org informationally complete Q function coherent probes Gaussian reversing optical channels displacement covariance first moments pre loss squeezed thermal Q function beam splitter characterization
n9011  site:arxiv.org Holevo linear bosonic channel displacement covariance characteristic function Weyl channels marginal no signalling output double application Gaussian reversible
n9012  site:arxiv.org "no-signalling" Gaussian quantum channels semicausal symplectic matrix marginals signalling nonsignalling product gaussian dilation bosonic characteristic functions
n9013  site:arxiv.org factorization Kiet conjugate Cramer Gaussian statistics input-output optical coherent shift arbitrary Husimi convolution channel phase space covariance
n9014  site:arxiv.org multimode Bloch Messiah supermodes measured single mode squeezing independent homodyne squeezed frequency comb measurement generated quantum pulse
n9015  site:arxiv.org cocycle symplectic group bosonic Gaussian representation displacement covariance noise multiplier affine covariance matrix reversible Gaussian identity semigroup reversible Gaussian channels
n9016  site:arxiv.org assuming vacuum preserving inverse bosonic quantum channel Gaussian channel reversible symplectic Gaussian channel group continuous variable Gaussian channel inverse unitary Wolf
n9017  site:arxiv.org Gaussian channels group cocycle displacement covariance Gaussian reversible quantum state representation quantum foundations Gaussian quadrature subtheory operational axioms Epistemic
~~~
