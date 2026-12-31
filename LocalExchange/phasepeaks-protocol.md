# 67T · Can random quarter-turns replace a uniformly random mixer in the repeat test?

31 December 2026 UTC · [Source 6fccf61c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6fccf61c5378b2f0fb71a47c0b004a7a080145d5) · [Plan](../RESEARCH_PLAN.md)

## What has already been done

Use the block event in [67S](repeatheat.md). Replace the fresh choice of any unitary by a fixed equal-modulus unitary and a fresh choice of quarter cycles in each input arm. Seek an optical tail estimate for every fixed finite reserve and absorption above zero. Investigate whether the four-wise independence in [67R](quartermix.md) suffices for this new use.

* [Tropp, Lemma 3.3](https://arxiv.org/pdf/1011.1595#page=5), Adv. Adapt. Data Anal. 3 (2011), 115–126, bounds row norms after random signs and a fixed Hadamard transformation. [Hsu, Kakade and Zhang, Theorem 1 and Remark 2](https://arxiv.org/pdf/1110.2842#page=3), preprint version, upper bound quadratic forms by comparison with Gaussian moments. [Pass and Spektor, introduction and Theorem 3.1](https://arxiv.org/pdf/1708.08775), preprint, address sign moments with limited independence. Treat moment matching and the even real sign estimate as prior. The relevant constant here is for the complex intensity with nonuniform incident amplitudes.
* [67R and references](quartermix-protocol.md) include experiments with high-order phase correlations and the failure of three-wise independence. [67S](repeatheat-protocol.md) covers multiple occupancy. Look for a counterexample using a mixture of a mask which focuses in one output and one which spreads uniformly, on an optical Walsh array. Check every moment required for independence. Search by optical peaks, telecommunications, probability, orthogonal arrays and measurement design found related estimates but did not settle this specific heat comparison. No priority claim.

## Before derivation and tests

Keep $d=2048$, $n=96$, $K=1$, $t=.009$, 10 out of 64, local credit at least .96 on a single absorption, photon audit up to 100 and .50 absorption as in [67S](repeatheat-protocol.md). Use an equal-modulus unitary with independently applied quarter-turns, matched for all unresolved modes. Verify that the distribution of locations of independent single photons is still uniform. Try phase moments through order 36, and a holdout with largest squared matrix element 1.01 times ideal. Require false rejection below .001 and primary miss risk below .05. Distinguish a failure of the proof at lower independence from a counterexample. Try four-wise independence on a 64-arm subarray of a 2,048-arm mixer. Keep adaptive changes of brightness. Require the counterexample to use actual post-commitment phases independent of the input on each launch.

Test small-system moments by enumeration and a separate expansion to $10^{-9}$ relative to the natural scale. Check random mixed fields, the worst intensity calibration, pure waves and the concentrated control with physical propagation. Simulate independent signal shots and compare repeat probability with the occupancy sum within five standard errors. Record optical control errors and the calibration requirements for each version. Seed 67020.

## Search log

~~~text
site:arxiv.org random phase Hadamard transform maximum entry subgaussian vector flattening infinity norm Rademacher signs random diagonal matrix limit
site:arxiv.org random sign Hadamard transform 2k-wise independence bounded moments dimension reduction maximum entry flattening k-wise randomness
site:arxiv.org complex Rademacher variables exact sharp Khinchine constant 4th roots unity Steinhaus subgaussian moment generating function complex
site:arxiv.org randomized Fourier phases maximum peak power PAPR QPSK OFDM probability subgaussian symbols independent exponential tail bound
site:arxiv.org tail inequality quadratic forms subgaussian random vectors gaussian integration Hsu Kakade Zhang bound positive semidefinite matrix
site:arxiv.org 4-wise independent Hadamard transform limited independence tail optimal counterexample random polynomial degree signs bent functions large peak random phase
site:arxiv.org "bent functions" "4-wise" independent random signs Hadamard row fourth moments constructions
site:arxiv.org real mutually unbiased bases Hadamard 4-wise independent orthogonal arrays Kerdock bent functions binary strength 5
site:arxiv.org mutually unbiased bases projective designs real bent functions maximal sets unions orthogonal arrays strength four phases Walsh specific
site:arxiv.org construction 4-wise independent signs Hadamard transform real almost uniform maximal k-wise independent moments counterexample
site:arxiv.org "four-wise independent" moment lower bound largest value random signs Walsh fourth moment Walsh spectrum bent functions probability distributions
site:arxiv.org optical random sign masks Walsh spectral energy uniform plus sharply focused spot correlated fourth order structured speckle non Rayleigh intensity distribution 2025
site:arxiv.org finite limited independence Khintchine inequalities sign moments even optimal moment constant real Rademacher variables double factorial
site:arxiv.org "Khintchine" "fourth roots" even moments optimal constants unit complex random phase sums gaussian domination
site:arxiv.org k-wise independence limiting moments uniform even k-wise independent signs optimal higher moments stochastic
~~~
