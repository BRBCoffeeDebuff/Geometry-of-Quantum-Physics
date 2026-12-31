# 68V · What survives when the splitter keeps a private record?

31 December 2026 UTC · [Source 7896b250](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7896b250f113689f2e5b14bf875bcdec5ebdec9b) · [Plan](../RESEARCH_PLAN.md)

## Claim and observables

Drop access to private degrees of freedom from [68U](readtwice.md). Keep a fixed isometry on each use and a **fresh** private system with a fixed bypass state. Compare the two readings with copying as before, tracing all private outputs. Seek the smallest counterexample to the old projection certificate. Try a repair by measuring the signal output state on uniform input with the label ignored. Can nearly uniform output and a small difference port limit the accuracy of a reader with access to a fresh private output alone? Account for a biased prior.

## Prior work

* [Mohammady, Miyadera and Loveridge, §2.6 and Prop. E.1(ii)–(iv)](https://arxiv.org/pdf/2110.11705#page=22), [Quantum](https://doi.org/10.22331/q-2023-06-05-1033), give the unit-eigenvalue spaces and support structure for repeatable instruments. [Abbott et al., Appendix, pp. 9–10](https://arxiv.org/pdf/1810.09826#page=9), [Quantum](https://doi.org/10.22331/q-2020-09-24-333), derive the transformation matrix for a coherently controlled physical implementation of a channel. Its bypass state matters.
* [Two-path duality, Eq. (1)](https://arxiv.org/pdf/quant-ph/9908072#page=1), [PRA](https://doi.org/10.1103/PhysRevA.60.4285), and [the nondemolition fidelity trade-off, p. 1](https://arxiv.org/pdf/quant-ph/0501031#page=1), [PRA](https://doi.org/10.1103/PhysRevA.72.034307), concern distinguishable paths or unknown input states. Here the private reader guesses the **first route on a single use**, while the interference is between rereading and copying. [Earlier record tests](what-two-records-prove.md) compare access to different memory fragments. Literature searches followed repeatable measurements, coherent control, quantum erasure and accessible and hidden records, including subsequent work. Indexed sources only. No assertion of priority.

## Design before computation

Use uniform full signal illumination. Compare the exact power with the Kraus expression retaining only the bypass component on the second use. Try to bound the mean projection error by replacing the total output matrix with identity, and the guessing score by Cauchy–Schwarz on the two private outcome distributions and the bypass. Seek sharpness for balanced labels and uniform output. Attack by resetting part of the signal, biased labels, an incorrect reference and varying the number of hidden modes. Compare a fresh register with an old record copied after both arms. Refine the meter angle separately. Check against conventional dilation propagation, a classical multimode implementation of the same matrices and explicit binomial simulations. Use one primary test, uniformity and prior tolerances included, .001 risk, set counts before trial simulation. Algebra $10^{-9}$, seed 68022, five standard errors.

## Search log

~~~text
site:arxiv.org repeatable measurements finite dimensional non Lüders reset unital instruments repeatability first kind support effects Ozawa repeatable
site:arxiv.org repeatable instruments unital channels fixed points sharp measurements quantum repeatability Lüders need not ideal
site:arxiv.org "repeatability" "unital" first kind Lüders arbitrary multiplicity eigenvalue one instruments third law thermodynamics Mohammady
site:arxiv.org records of quantum measurement interference channel visibility coherent environmental initial state Kraus vacuum interferometer wave particle duality
site:arxiv.org "visibility" interferometry distinguishability purity path markers environments detector Englert quantum fidelity optimal two pure conditional records bypass
site:arxiv.org repeated quantum nondemolition readout record redundancy visibility decoherence fresh copies fidelity quantum darwinism path distinguishability
site:arxiv.org "unital" "measurement of the first kind" norm-1 repeatability nondisturbing instruments projection verification 2025 2026
site:arxiv.org repeatable quantum measurement arbitrary instruments prepare supports channels ozawa 1984 repeatability hidden environment projective
site:arxiv.org robust projection self-test sequential repeatability general quantum instruments hidden environment coherent controlled use dilation 2026
"repeatable" "unital" quantum measurement instruments projective repeatability sharp first kind fixed point full rank state theorem Mohammady Busch
site:arxiv.org "repeatability" measurements first kind "full-rank" quantum thermodynamics Mohammady
site:arxiv.org "repeatability" "norm-1" observable sharpness Heinosaari first kind instruments state update
"repeatable instruments" "unital" channel repeatability projective measurement support maximal mixed state
site:arxiv.org coherence "vacuum" extension superposition of channels Chiribella Kristjansson message amplitude interference Kraus
site:arxiv.org interferometry coherent control interference of quantum channels vacuum extension transformation matrix Abbott Oi
site:arxiv.org robust certification of repeatability sharpness measurements quantum instrument Lüders tomography coherent purity channel interferometer repeatability 2025 2026
"coherent repeatability" unital "measurement" instrument Stinespring channel ideal test projective disturbance emitter
"Third law of thermodynamics" "repeatability" quantum measurements Mohammady Miyadera
"repeatable" "instruments" "first kind" measurement norm-1 discrete unsharp effects nondisturbance quantum observable theorem Heinosaari Wolf
site:arxiv.org "repeatable" "measurement" "Mohammady" quantum thermodynamics third law 2026
"repeatability" "faithful" quantum instruments sharp projection measurements fixed state unital
two density matrices maximum eigenvalue average upper bound fidelity sum norm Landau Pollak orthogonality mixed states inequality
site:arxiv.org two density matrices maximum eigenvalue mixture quantum state distinguishability fidelity trace distance inequality Fuchs van de Graaf pure state
site:arxiv.org quantum erasure detector fixed reference overlap path predictability Helstrom visibility wave particle duality distinguishability fidelity two mixed states minimum disturbance repeat
site:arxiv.org quantitative complementarity path detector state overlap distinguishability pure states Helstrom Englert phase interferometer symmetric two states record disturbance
site:arxiv.org "purity" "distinguishability" "visibility" interferometer which way detector in mixed states path coherence duality relation record visibility sharp 2025 2026
site:arxiv.org interference between quantum measurement and reference detector distinguishability tradeoff amplitude fidelity coherent copy quantum non-demolition which way
~~~
