# 66K · What residual energy is certified by a finite number of delays?

31 December 2026 UTC · [Source 6554ad94](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6554ad94c5543aa151c6604e49b0679d2e986401) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use the [66J residual](turncost.md) and a fixed mark gap. Assume only the first $N-1$ Fourier moments of the incident action vanish, or are bounded in magnitude, with phase in cycles above the gap. Look for a test based on those moments and activation that avoids resolving the full spectrum. At $N=5,p=.60$, a five-tooth clock with zero width costs .12 in the limit. Check whether uneven bands do better. Do not assume sharpness.

* [58G](../OpticalStates/sixdelays-proof.md) uses trigonometric interpolation to price a whole clock, corresponding to $p=1$. [Margolus and Levitin, Eqs. (14)–(17)](https://arxiv.org/pdf/quant-ph/9710043#page=6), [Carneiro, Thm. 1](https://arxiv.org/pdf/0809.4049#page=3), [JAT](https://doi.org/10.1016/j.jat.2008.03.007), and [66J's screen](turncost-protocol.md) supply the initial clock, sawtooth and speed-limit references. For two moments compare the [arbitrary-fidelity bound](https://doi.org/10.1103/PhysRevResearch.5.043234). The successful law has only a fraction of the input mass.
* [Carneiro and Littmann, Theorem 2 and §3.4](https://arxiv.org/pdf/1309.1527#page=13), [published](https://doi.org/10.1007/s00041-013-9273-6), concern one-sided approximations for truncated exponentials on the line. [Lerma, discussion following Fig. 3](https://mlerma54.github.io/papers/appl_of_ef.pdf#page=5) discusses Selberg majorants. The remaining function here is a **periodic capped ramp**, with cap variable in the dual problem. Check pointwise inequalities between samples. No priority inference from the searches, which include adjacent harmonic-analysis and truncated-moment literature.

## Design

Compare trigonometric lower certificates with a separate discretized linear program on actual success and failure measures. Vary grid, $N$ and activation separately. Include the nonintegral case $N=5,p=.50$ and preserve any failure of evenly spaced teeth. Primary case $N=5,p=.60$. Require a pointwise proof or a continuum error allowance, with gap below .0001 in the primary case if possible. Test a calibration envelope of .002 in magnitude for each of the four lags and .002 in absolute activation.

Use residual energy per trigger capped at one unit for the readout, with failures scored zero. To allow tests of the premises, score an unclassified event one when testing for too little residual. In 20,000 independent launches reject the five-delay premises for mean below .09 if certified after calibration and a further .004 adverse mean meter error. Use seed 66011. Compare a deliberately nonorthogonal single low band with residual mean .06, checking separately that it violates the input premises.

## Search log

~~~text
Sharp finite Fourier moment bound trigonometric minorants truncated ramp sawtooth function discrepancy positive part circle Hermite polynomial Beurling Selberg optimal minorant
site:arxiv.org Margolus Levitin bound quantum orthogonal clock multiple shifts partial success probability Toeplitz energy constraint
site:arxiv.org extremal majorant circle arcs periodic minorant segment function Hermite interpolation Vaaler Selberg sharp inequality distribution modulo 1 discrepancy
site:arxiv.org truncated moment problem unit circle quadrature uniform measures fixed Fourier coefficients maximal concentration arc Selberg discrepancy Fejer
site:arxiv.org maximum possible Fourier mass in arc uniform first moments zero unitary Toeplitz positive contraction consecutive trigonometric moments
site:arxiv.org "truncated" "extremal" ramp functions best one sided approximation piecewise linear Vaaler quadrature entire functions interval indicator minorant
"extremal trigonometric" polynomials sawtooth "Vaaler" extremal problem Hermite interpolation discrepancy optimal periodic triangle function
"Vaaler" "Erdős–Turán" trigonometric polynomials discrepancy Selberg polynomials unit circle measure arcs discrepancy explicit constants
site:arxiv.org "trigonometric" "best one-sided" approximation "periodic" linear Bernoulli sawtooth 2026
site:arxiv.org Fourier interpolation "truncated powers" extremal periodic B-splines Bernoulli Nachbin best one sided periodic function
~~~
