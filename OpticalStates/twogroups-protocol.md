# 55R · Can one randomized comparison of two groups test a full wave?

30 December 2026 UTC · [Source 839ac19](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/839ac19de11e54016b95648eddc4ef049dc153bd) · [Plan](../RESEARCH_PLAN.md)

## What to try

Drop even the time composition and individual gate laws of [55Q](randomdial.md). Assume a coherently addressable unit output vector for each complete setting, with fixed relative phases. Try a different observable. Start each arm uniformly on a phase dial. Divide the arms into two groups at random. Shift one group by one angle, the other by another. Compare three whole-wave preparations, the starting values, one shift and twice the shift, using a quadratic filter with the two reference phases as its roots.

Try to infer closeness in mean square to a sum of waves each turning on one arm. On fresh random starting values test the simultaneous half-turn controls, one plus qubit per arm. Count all errors, including no minus and multiple minuses. Try to find the best dependence on the number of arms. Check a binary dial and distinguish a prediction on the dial from an interpolation. A fixed starting value is a separate question. A coherent query to *all* settings can be expensive. Do not treat arm labels as a verified spatial decomposition.

## What is known

* [Atici and Servedio, Definition II.5](https://arxiv.org/pdf/0707.3479#page=5) ([QIP](https://doi.org/10.1007/s11128-007-0061-6)) define Fourier sampling of squared weights, and [Blais, Weinstein and Yoshida, Algorithm 2](https://arxiv.org/pdf/1112.5741#page=8) (arXiv version) use random partitions of coordinates in property testing. Our intended acceptance space allows many active coordinates in different terms. We are testing a phase response of a vector, without identifying a single influential input variable for the whole function.
* [Tan and Goyal after Eq. 26](https://arxiv.org/pdf/0801.0275#page=11) ([IEEE TSP](https://doi.org/10.1109/TSP.2008.928510)) review the annihilating filter for a sum of exponentials. The filter is standard. Here the two roots are programmed and a dark port measures the residual.
* [Schuld, Sweke and Meyer, Eq. 2](https://arxiv.org/pdf/2008.08605#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.103.032430)) expand circuit outputs in phase harmonics. [Horvat and Dakić, Eqs. 64–69](https://arxiv.org/pdf/2003.12114#page=16) ([Quantum](https://doi.org/10.22331/q-2021-03-08-404)) give a Fourier formulation of interference-game constraints. Here the object expanded is the entire coherently compared output, including reference phase. Additional searches cover later work on delocalized information, sparse Fourier methods, subset sums, symmetry testing and earlier signal reconstruction. Publicly indexed versions only. No priority conclusion.

## Comparisons kept fixed

The conventional calculation uses the complete controlled-state amplitude, or classical interference of those same components. Test the proposed implication against every single harmonic on small dials and against independent direct vector evolution of a good wave and interacting or perturbed responses. Vary dial size and number of arms separately. Compare a Fourier implementation to full enumeration for small instances within $10^{-8}$. Break uniform sampling or the assumption of at least three phase levels. Report the apparatus and sample cost and what a failure can exclude.

## Queries

~~~text
1 quantum oracle junta testing Fourier sampling low degree one influential variable quantum Boolean function Bernstein Vazirani
2 site:arxiv.org low degree test dictator function direct sum property testing Fourier linearity BLR dictatorship Boolean function ternary alphabet
3 site:arxiv.org quantum queries Fourier photon counting multiphase estimation Hamming weight quantum input modes phase oracle
4 site:arxiv.org Fourier analysis phase encoding photonic circuits spectral frequency total phase single photon interferometer
5 site:arxiv.org Fourier sampling quantum query algorithms one query phase oracles vector valued testing block sensitivity
6 site:arxiv.org sensitivity Sobol total interaction Fourier pick freeze independent resampling anchored ANOVA decomposition mixed differences
7 site:arxiv.org quantum Fourier sampling Boolean function testing juntas Atici Servedio Montanaro Osborne
8 site:arxiv.org multivariate Fourier series phase encoding photonic quantum neural networks Fock input frequency spectrum time
9 site:arxiv.org Fourier sampling quantum oracle abelian group function testing linear Bernstein Vazirani qudit functions
10 site:arxiv.org nonlocality single particle phase oracles coherence multi slit higher order interference game Fourier Horvat Del Santo
11 site:arxiv.org Fourier transform single particle superpositions phase oracle multi slit fingerprinting XOR game multi path interference communication
12 Fourier sampling vector valued quantum states group testing partition junta random partition queries unitaries
13 site:arxiv.org random partition into buckets testing k-juntas Fourier weight functions influence Blais group testing
14 site:arxiv.org random subset sum anti concentration Erdős Littlewood Offord abelian groups torsion two elements concentration
15 site:arxiv.org 'interference as an information-theoretic game' higher order interference multi particle channels Del Santo quantum computation
16 site:arxiv.org polynomial phase kickback unitary filter linear combination unitaries roots annihilator annihilating filter Fourier signal processing
17 site:arxiv.org signal annihilating filter exponential sum finite rate innovation Vetterli roots Prony annihilator
18 site:arxiv.org sparse Fourier transform random hashing frequency random buckets partition dimensions testing singletons sparse support
~~~
