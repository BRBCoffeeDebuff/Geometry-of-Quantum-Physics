# 36F · Can one binary match do better than a coherent wave?

29 December 2026 UTC · [Source 14603c1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/14603c16e229f370e5da04bb0fbf790f919956b9)

Keep [36E](phase-proof.md). With the apparatus and probe chosen before an unknown stationary spectral phase shift, make one binary test that passes the unchanged probe with certainty. Use the unconditional failure probability $f$ as the observable. Seek the best common constant in $D_E\le C\sqrt E\,f^{\theta/2}$ for all energy bounds $E>0$ and all phase lists. Compare coherent probes, mixtures and arbitrary preparations including entangled spectators. Cost only the mean energy entering the device in the criterion, and audit reference costs separately. This is an ideal one-sided test of identity, not a task of estimating every frequency.

## Nearest results

* [Nair et al., PRA 86, 022306 (2012)](https://doi.org/10.1103/PhysRevA.86.022306), [Corollary 1, Eqs. 37–38](https://arxiv.org/pdf/1206.0673#page=7), already identify the vacuum and single-excitation superposition for binary phase discrimination, including its advantage over coherent states. [36E sources](phase-protocol.md) cover energy-limited unitary discrimination and inverse distance control. The open comparison requires one probe and **one identity match** to cover all phase lists with a frequency-weighted resource budget.
* [Proctor, Knott and Dunningham, PRL 120, 080501 (2018)](https://doi.org/10.1103/PhysRevLett.120.080501), [preprint Theorem 1](https://arxiv.org/pdf/1707.06252#page=2), gives separable alternatives in simultaneous parameter estimation with commuting generators. Estimation precision differs from the proposed global inequality. [Certification of quantum channels, preprint Theorem 1](https://arxiv.org/pdf/2106.02375#page=7), examines support conditions under asymmetric error constraints. Treat support projections, pure overlaps and parity bounds as prior.
* Screened known binary phase sensing, quantum reading, distributed estimation, channel certification, coherent states and entangled ancillary probes, as well as later work citing earlier sources. Some indexed text limited to abstracts. No claim of originality.

## Fixed comparisons

1. Use single-harmonic reversals to bound the occupations required of every input. Test a product of vacuum and single-excitation pairs and a coherent wave optimized specifically for failure rates. Check phase patterns that cancel on correlated states. Include zero cost, saturation, no absolute phase reference, noisy match, hidden outputs and a bound on total frequency. Compare the optimized constants with a direct energy allocation using [36E's distance](phase.md). Identify what lower bound also holds for a frequency chosen only after preparation.
2. Fix $\theta=.4$, $B=.5$ per sent arm and compare at $B=.1,1,2$ and held-out $\theta=.31$. Compute the infinite sums and finite cutoffs independently. Use occupation probabilities and a direct finite tensor comparison at several phases, including a held-out pair $(.37,-.81)$. Test a classical correlated mixture and a number-correlated pure control. Check converged analytic cases to $10^{-9}$. Retain failures of any proposed extension.
3. Primary comparison applies a known fundamental sign reversal to the two globally optimized designs at $B=.5$, $\theta=.4$. Compare their failure rates with independent launches per design. Use half the predicted difference versus equal rates, .002 absolute adverse bias per design and .01 directional risk. Also give a finite implementation at cutoff 12 and the independent phase-reference cost. Reject only the specified comparison. No laboratory observations.

## Search ledger

~~~text
n8618  optimum single shot discrimination phase shift identity parity vacuum single photon states energy constraint quantum reading unitary optical devices coherent probes
n8619  quantum reading phase shift keying energy optimal photon number distributions coherent probe Nair optical sensing parity one photon source orthogonal single-shot phase
n8620  multiple phase estimation simultaneous interferometers optimal energy distribution quantum metrology multi-parameter sensing coherent light separable single photon superposition
n8621  unambiguous filtering unitary identity quantum channel asymmetric hypothesis testing zero false positives overlap fidelity optimal test ancillas
n8622  optimum binary phase shift discrimination energy constrained vacuum one photon superposition identity pi shift orthogonalization coherent states Nair Yen symmetric states minimum error
n8623  quantum sensing multiple frequency phases one probe minimax energy constraint simultaneous phase shifts interferometry coherent light optimal input energy action one sided detector verification
n8624  one sided testing quantum gate with no false alarms overlap fidelity pure acceptance unambiguous discrimination unknown unitary identity theorem
n8625  "channel discrimination power" unitary channels restricted to phases energy constraints minimum identifiable measurements
n8626  "Symmetric M-ary phase discrimination" Nair optical probes DOI 2012 Photon discrimination
n8627  "Multi-parameter estimation in networked quantum sensors" doi Proctor 2018
~~~
