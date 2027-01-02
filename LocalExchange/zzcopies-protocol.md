# 88C · How many identical photons does a reliable decision need?

2 January 2027 UTC · [Source 2e382bd2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2e382bd28344ecd76db6b80e697552cebe736710) · [Plan](../RESEARCH_PLAN.md)

## Forced decisions with a fixed number of copies

Use the programmed binary input, $0<p<1$, uniform first share $x$, $0<T\le4$. Program **one** unknown $x$ for a block of $n$ independently prepared photons. Preserve phase coherence among the modes within each photon. All else inaccessible. Every block must name a winner. Seek matching rates for the unrestricted joint quantum receiver and a per-photon array. Try to identify leading coefficients via the geometry of the state curve at $x=p$. Try to disprove exponential accuracy after averaging, even if a fixed separated pair permits it. Allow a sign measurement tailored to the tangent near the tie. Do not assume it is globally valid.

## Closest comparisons

* [Sasaki, Carlini and Jozsa, Eqs. (3)–(5)](https://arxiv.org/pdf/quant-ph/0102020#page=2), [PRA 64, 022317](https://doi.org/10.1103/PhysRevA.64.022317), give the general score-operator reduction. Use an indicator of the correct half interval as score, with the full repeated state inside the integral. [87Y](onecopy-protocol.md) covers the exact known-pair decision. [Butucea, Guță and Nussbaum, Theorem 4.1](https://arxiv.org/pdf/1705.03445#page=22), [Annals of Statistics](https://doi.org/10.1214/17-AOS1672), establish local equivalence to coherent states. The cost of a wrong sign and the integration across the boundary need separate treatment.
* [Atsidakou et al., Theorems 1 and 6](https://arxiv.org/pdf/2211.08572#page=7), preprint, and [Huang, Hou and Tan, Theorem 3.3](https://arxiv.org/pdf/2606.29203#page=8), preprint, give inverse square root behavior up to logs and a sharper forced-decision lower bound for classical Gaussian best-arm problems. [Russo and Pacchiano, Theorems 2–4](https://arxiv.org/pdf/2612.24843), preprint, analyze a variable budget. Here each observation can involve **all** branches and joint quantum tests. The generic rate and the small-gap principle are prior. Seek pulse-dependent constants and a physically explicit receiver.
* Public preprints, citations and follow-on work, including abstention, pattern recognition, sign estimation and optical communication. No exhaustive coverage of decision theory. No claim to the general rate or the quantum decision method.

## Registered comparison

Primary $p=.7,T=4$, secondary equal gains and $(.25,2)$. Use odd sizes 1 through at least 4,095. Compare the exact integrated joint decision by Gram matrices for small blocks with the paired-information lower bound, the [88B array](zerotrace.md) majority and a local tangent analysis. Preserve a far-from-tie control and test multiplying an averaged one-body state instead of averaging a repeated state. Separate quadrature refinement, solver errors and asymptotic bias, no random draws needed. Compare two quadratures to $10^{-6}$ for small sizes, adaptive and fixed evolution to $10^{-7}$, derivative checks to $10^{-6}$. Evaluate whether the largest-size array error times $\sqrt n$ agrees to 5% with the local limit. Flag failures. Compare to the same optical experiment in conventional quantum mechanics.

## Search log

~~~text
quantum hypothesis testing composite hypotheses boundary risk n^-1/2 sign parameter pure states qubit threshold quantum classification minimum Bayes error
site:arxiv.org quantum local asymptotic normality testing sign parameter decision boundary classifier excess risk qubits nearby states
site:arxiv.org quantum classification learning qubits threshold sign parameter pure states photon copies nonregular functional local asymptotic decision
best arm identification Bayes simple regret prior fixed budget probability error frequentist limit sqrt n lower bound Komiyama Kato
site:arxiv.org "Bayesian" fixed budget best arm identification probability error lower bound prior gaps Bayes optimal 2026
site:arxiv.org Bayesian ranking selection indifference probability correct sample size n minus half sign estimation local prior
site:arxiv.org discriminating quantum states from two ensembles composite mixtures touching intervals threshold local estimation classification collective measurements
coherent state discrimination sign of quadrature random magnitude Gaussian distribution half plane Helstrom homodyne receiver unknown amplitude
site:arxiv.org minimum error sign displacement half gaussian coherent states homodyne receiver BPSK unknown amplitude mixture
site:arxiv.org quantum pattern matching classifier continuous parameter template matching Sasaki Carlini qubit thresholds sign 1 sqrt N
site:arxiv.org quantum state matching angle qubits classification decision boundary Helstrom optimal parameter region discrimination
site:arxiv.org multiple copies unknown purity threshold estimation sign fidelity estimation localization quantum inference asymptotic rate
"Bayesian Fixed-Budget Best-Arm Identification" Theorem lower bound ICML Openreview 2023
site:arxiv.org quantum threshold classification risk parameter region pure states decision unknown parameter quantum 0-1 loss
site:arxiv.org "quantum template matching" Sasaki fidelity score step function Bayes cost error hemisphere qubits classification
site:arxiv.org "The Shape of Sample Complexity" Bayesian best arm lower bound 2026 small gaps prior probability error fixed budget
site:arxiv.org "Bayesian" probability of misidentification asymptotic optimal 2026 best arm fixed-budget Kato Komiyama small gap
site:arxiv.org quantum decision 0-1 loss sign estimate unknown unitary pure qubit state class membership multiple copies minimum-error category classification
site:proceedings.mlr.press "Bayesian Fixed-Budget Best-Arm Identification" Atsidakou conference
"Bayesian Fixed-Budget Best-Arm Identification" Atsidakou ICML 2023 AISTATS 2024 proceedings published
site:arxiv.org quantum estimation local asymptotic normality pure states coherent limit parameter quantum decision minimax risk Gaussian shift coherent states
~~~
