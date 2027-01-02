# 89Z · Does the upper frequency limit weaken a random pair test?

2 January 2027 UTC · [Source 672534fe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/672534fed5ab9c71af16307b508e25104eb29ff6) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Improve [89Y](overlapclock.md) for a complete, equally spaced band of $d$ lines in each of $N$ arms. Bound the probability of being outside the coherent uniform directions within totals by a constant times $N$ times the rejection probability of a uniform pair, without a source independence premise. Try the exact coefficient $3N(N-1)/(2(N+1))$ for $d\ge3$ suggested by the uncapped redistribution gap. Test sharpness at low total. For two lines test $N-1$.

## Closest precedents and what is left

* [Caputo, ALEA 4, 205–222 (2008), equations (2.2), (3.1) and Theorem 3.1](https://arxiv.org/pdf/0807.3415#page=9) proves the reduction to the **worst three-site gap**, using $1/N$ times the sum over pairs. Section 2 gives continuous examples. Here a single trial uses the average over pairs. His Theorem 2.1 assumes independence of the three-site gap from the conserved total. That premise fails here. Theorem 3.1 is the applicable prior result.
* [Caputo, Quattropani and Sau, 2026 preprint, equations (1.2)–(1.3) and Theorem 1.2](https://arxiv.org/pdf/2609.10450#page=6) give the complete-graph quadratic mode and the reduction to two particles for discrete KMP. Unit parameters give uniform splitting of an integer sum. It has **no upper cap per site**. Where the total fits in one arm this already gives the candidate sharpness example. Also see [Kim, Quattropani and Sau, 2025 manuscript, §§1.2 and 1.3.2](https://arxiv.org/pdf/2505.02400) on the coupling and particle interpretations. [89Y](overlapclock-protocol.md) records the earlier Kac correlation reduction.
* Write a two-row table with column $i$ equal to $(x_i,d-1-x_i)$. A pair test acts on amplitudes exactly like uniform resampling of a two-column subtable. [Ruiyang Chen, Hexagon preprint 2612.01746v1, 14 December 2026, Theorem 1.2](https://hexagonmath.org/pdf/2612.01746v1#page=2) states the sharp worst-case inverse gap over **arbitrary margins** is the number of pairs. That recovers the scale of 89Y and makes equal column sums a substantive restriction. This is the Hexagon identifier. The arXiv record with the same number is unrelated. Followed the preprint's references back to Dyer and Greenhill and the later heat-bath studies.
* Public texts and indexed citations searched through 2 January 2027. These results already supply the method, uncapped rate and broader table bound. The point to check is whether equal finite caps can slow the worst sector, especially the middle totals where the conditional distribution changes endpoints. No priority claim or full audit of other authors' proofs.

## Test design before running code

Interpret uniform splitting as an operator on **amplitudes** in a fixed-total sector. Its gap is the relevant ratio of failure probabilities by the ordinary quantum measurement rule. Classical redistribution has the same spectrum and no supplied photon readout law. Try bounding the positive nonconstant eigenvalue of the three-site one-coordinate conditional operator by $1/3$ using second differences at the switch of endpoints. Try to break this with an interior total or a boundary mode. The complete-band target is falsified by any projector gap below the proposed lower bound. Also try the stronger equality in every total and preserve counterexamples.

Construct all pair projectors from equal outside strings on small sectors. Independently build the three-site one-coordinate matrix by integer interval lengths. Compare eigenvalues on all nontrivial sectors for selected sizes and keep a larger held-out band $d=73$ for the reduced calculation and $N=9,d=5,s=3$ for a literal matrix. Verify the centered sum of squares mode where allowed and test interior totals. Include a missing line, unequal capacities, one fixed pair, binary lines and an unbalanced pair selection. Check the difference signs and gap with absolute tolerance $10^{-9}$. Deterministic calculations. No fitted parameters.

Use the 89Y seven-arm design for comparison. Also predeclare $N=25,d=3$, 200,000 independently prepared blocks per setting, empirical total counts rounded from ideal, zero pair flags, systematic probability allowance 0.0001 per readout. Split a 1% error budget equally between both observables in both designs. Check whether the resulting distance upper limit excludes 0.10. Use the same observations and uncertainty for both proofs. This is a precision forecast, with no real counts.

## Search log

~~~text
KMP uniform split bounded occupation numbers uniform redistribution spectral gap finite capacity complete graph Caputo collision spectral gap
Caputo spectral gap binary collision reduction three component uniform simplex spectral gap complete graph site:arxiv.org
generalized KMP uniform redistribution process discrete complete graph spectral gap lower bound three site uniform split Caputo Carinci
Caputo spectral gap three component model binary collisions log concave
KMP thermalized process occupancy capacity bounded redistribution model spectral gap
discrete KMP model spectral gap "capacity" thermalized exclusion partial exclusion uniform product truncated geometric distribution conditioned
"spectral gap" KMP "log-concave" energy exchange complete graph redistributions bounded masses site:arxiv.org
Caputo 3-site collision energy gap eigenvalues uniform bounded interval three spins
"bounded" "KMP" finite capacity spectral gap split occupation discrete transfer truncated geometric heat bath wall resampling
"KMP" "truncated" uniform redistribution energy exchange complete graph finite capacity local upper bound
site:arxiv.org complete graph uniform bounded contingency tables two rows switch heat bath spectral gap 2 x n log concave
2 x n contingency tables uniform heat bath spectral gap random block update mixing time
"Poincaré" "truncated geometric" mean field logarithmic Sobolev inequality Kawasaki conservative exchange uniform conditional
spectral gap for sum constrained independent discrete uniforms Kac model log concave exchange conditional spectral independence
"two-row" contingency tables "heat-bath" mixing rates spectral gap Dyer Greenhill narrow tables Diaconis
"heat-bath" "two-rowed" spectral gap dependence number columns contingency tables uniform equal column sums
Kac upper wall bounded redistribution "three" conservative conditional spectral gap log-concave convex conditioning
"uniform" "three" conditional correlation given sum truncated simplex maximal correlation uniform variables negative dependence Hahn log concave spectral gap
quantum state verification Dicke state short range high spin generalised gap two-party projection weighted spin Dicke random pair PVM
spectral gap ferromagnetic spin chain ground state uniform bounded compositions Motzkin frustration free high spin ground state
"two-rowed contingency" "spectral gap" conjecture Dyer Greenhill 2026 optimal equal column
"two-row" "spectral gap" contingency tables 2026 linear heat bath mixing upper bound equal margins resampling KMP arxiv
"KMP" "contingency tables" two row "spectral gap" occupancy uniform Gibbs sampler
upper bound "Dyer-Greenhill" two-row contingency tables spectral gap simple heat-bath chain 2026 optimal
"equal column" "heat bath" spectral gap two rows contingency tables sharp uniform bounded compositions Gibbs sampler complete graph site:hexagonmath.org OR site:arxiv.org
"spectral gap" "bounded compositions" KMP exchange sharp equal capacities Caputo two-row Dyer-Greenhill chain
"equal" "bounded compositions" pair sum resampling gap two-rowed tables equal caps Dyer Greenhill 2026 site:arxiv.org
"spectral gap" "Caputo" bounded interval exchange uniform positive eigenvalue conditional sum correlation three sites one third convexity discrete heat bath energy
KMP energy exchange bounded capacity uniform "cutoff" truncated redistribution process Kac conservative spectral gap supremum conditional mean orthogonal polynomials
Gibbs sampler 2 by n contingency table constant column sums spectral gap complete graph random swap uniform heat bath Dyer Greenhill 2026
"spectral gap" "two-rowed" "heat-bath" tables optimal inverse equal column sums discrete bounded capacities
site:hexagonmath.org "Margin-independent mixing" bounded compositions transfer Chen spectral gap exchange two uniformly bounded coordinates 2026 Jan 2027
"spectral gap" "Caputo" "KMP" uniform discretized simplex degree 2 complete graph energy resampling bounded compositions hard wall 2026
~~~
