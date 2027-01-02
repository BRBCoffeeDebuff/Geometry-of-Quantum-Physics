# 89Y · Do overlapping checks and a complete frequency total control a whole run on many lines?

2 January 2027 UTC · [Source cf893c72](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cf893c72d4e48b22628f7ae989ce5d6490304208) · [Plan](../RESEARCH_PLAN.md)

## Prior and target

Use any $N\ge3$ labeled systems with $d\ge2$ consecutive frequency modes. No independent or exchangeable source premise. A test omitting coordinate $i$ projects the other coordinates onto the span of their coherent uniform directions at each fixed sum. Measure the whole sum separately. Try to bound any common-clock invariant event using two fixed omissions, random omission, or a uniformly random pair instead. This is a multi-line stability problem prompted by [89W](randompair.md) and [89X](oneomitted.md). Retain the full histogram. Do not extrapolate the binary erasure inverse.

* [Saumard and Wellner, §6.1, Theorem 6.1 and Remark 6.2](https://arxiv.org/pdf/1404.5886#page=28) credit Efron (1965) for monotonicity given a sum, including integer log-concave variables. The fixed-total uniform strings here supply that classical law. With monotone coupling the mean fixes the transport cost. Compare [Ollivier, public manuscript pp. 25–26](https://arxiv.org/pdf/math/0701886#page=26) on contraction and spectral bounds.
* [Carlen, Geronimo and Loss, §5, Lemma 5.1](https://arxiv.org/pdf/0705.3729#page=16) already reduce an averaged one-coordinate projection to the correlation operator for a velocity model with both momentum and energy conserved. The eigenvalue reduction and the induction from fewer coordinates are prior methods. See also [Caputo, Quattropani and Sau, 2026 preprint §§1–2](https://arxiv.org/abs/2609.10450) on KMP exchange models. Check the finite **upper** wall, uniform split and coherent amplitudes here before transferring a rate. [89X protocol](oneomitted-protocol.md) records the Hamiltonian gap and state verification precedents.
* Public versions, cross-references and indexed later work only. This is an application of established techniques. No priority or optimality assertion for an all-pairs gap.

## Predeclared checks

On a nontrivial fixed total, predict maximum absolute nonconstant correlation $1/(N-1)$. Seek an average omitted-coordinate projector bound $2/N$ on the complement and a two-omission constant independent of the number of lines. Check if the binary $1/(N-1)$ for the average projector survives. Also test a sufficient pair-only failure multiplier $\binom N2$. Use literal matrices on all manageable sectors, a separate counting recurrence on larger bands, and an independent monotone transport check. Include the middle and endpoint totals, the three-line case, loss of coherence while retaining all frequencies, a missed omission, and a broken band with a hole. Reserve $d=7,N=5$ with a manageable total and $N=17,d=13$ by recursion. Absolute residual tolerance $10^{-9}$. NumPy seed 89025.

Proposed $d=3,N=7$ design. Compare one common total histogram and two alternative checks, a random six-arm test and a random pair. Allocate total error 0.01 across the three probability limits, equally. Use 100,000 independent blocks per measurement, ideal rounded totals, zero flags, bias at most 0.0002 per observable. Compare whether each excludes full time-averaged trace distance 0.10. Count all trials and state calibration burdens. Other comparisons are deterministic diagnostics.

## Search log

~~~text
site:arxiv.org Caputo Kac Markov spectral gap pair correlation operator conditioned fixed total sum maximal eigenvalue exchangeable spins conservative model
site:arxiv.org conditional expectation operator correlation conditioned sum exchangeable random variables conservative spin model convex potential spectral gap Markov transition eigenvalue -1/(N-1)
site:arxiv.org "correlation operator" Kac finite n fixed sum energy conservative convex spin eigenvalues uniform microcanonical
site:arxiv.org "Kac" spectral gap conditioned sum "exchangeable" correlation kernel Lipschitz eigenvalues log concavity zero range
site:arxiv.org "Efron's theorem" monotonicity "discrete" conditioning log concavity sums conditional distribution order Saumard Wellner
site:arxiv.org Efron log-concave discrete conditional monotonicity fixed sum random variables stochastic ordering coupling monotonicity integer-valued
site:arxiv.org "spectral gap" "Wasserstein" Lipschitz eigenfunctions monotone contraction Markov chains Ollivier reversibility
site:arxiv.org "Kac model" "spectral gap" induction single coordinate conditional expectation kernel Caputo Carlen Lu Loss correlation upper bound
site:arxiv.org finitely exchangeable negatively associated "maximal correlation" fixed sum eigenvalue hypergeometric Hahn polynomials
site:arxiv.org Caputo "Spectral gap" "KMP" symmetric Dirichlet exchange spectral gap conditional averaging local operator eigenvalues complete graph
site:arxiv.org frustration free Hamiltonian projector overlapping sum fixed spin global total coherent local gap Friedrichs angle verification projection quantum marginal
site:arxiv.org "uniform redistribution" KMP discrete bounded sites spectral gap correlation operator finite geometric N point Caputo
site:arxiv.org "spectral gap" Gibbs sampler canonical conserved log concave energy conditioning exchange "monotone" coupling N uniform spins
site:arxiv.org simultaneous conditional iid random variable sum uniform log concavity maximal correlation Efron angle subspaces coarse Ricci curvature contraction 2026
"spectral gap" "Efron" conditional expectation conservative spin systems log concave distributions sum "1/(N-1)" Caputo correlation coefficient conditioned
"exchange" "spectral gap" conditioning "log-concave" uniform distribution maximal correlation inequality fixed sum integer spins
site:arxiv.org "log-concave" single conserving dynamics spectral gap "discrete" bulk Gibbs sampler random split "Kac" conditional expectation eigenvalue
site:arxiv.org "correlation operator" Caputo spectral gap Kac model conditioned single conservation law noninteracting conditioned product measure
site:arxiv.org conditional distribution fixed sum log concave mass exchange coupling optimal spectral gap KMP energy exchange Caputo 2026 block resampling
site:arxiv.org spectral gap conditional correlation fixed sum uniform convex exchange dynamics energy conserved simplex zero range Wong bound degree
site:arxiv.org Aldous spectral gap complete graph restricted energy exchange heat bath log-concave bounded uniform discrete kinetic exchange 2026
site:arxiv.org "spectral gap" mean field constrained exchangeable Kac collision Caputo one component conditional expectation restricted sum integer energy redistribution uniform split rate
site:arxiv.org frustration free quantum parent Hamiltonian angle local projections gap coarse graining Martingale method projector overlap error noncommuting
site:arxiv.org "Efron" "discrete" logconcave conditioned probabilities increasing random variables stochastic ordering sums 2025
~~~
