# 54D · What must a quantum simulation remember about a hidden turn?

30 December 2026 UTC · [Source d6b524f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d6b524fa1eb51c177abf47ee9ec4a48d1e5096a1) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Keep the [54B](tworeadings.md) table. Test only four preparations, along either sign of the $p$ or $q$ axis, and two suffixes reading $p+q$ and $p-q$ up to the closest available projection factor. Recast these as two independent signs with the reader choosing one after transmission. Distinguish three questions. What is the best signed correlation for a quantum message of dimensions two and three? Does dimension four suffice to simulate the **entire** chain? For arbitrary quantum dimension, how distinguishable must the two equal-looking parity mixtures actually be? No direct feedback, input-dependent side information or entanglement assistance in the dimension comparison. A shared classical coin independent of the settings is allowed, but include it when accounting for distinguishability at the receiver.

## Overlap

* [Spekkens et al., pp. 2–3](https://arxiv.org/pdf/0805.1463#page=2), [published experiment](https://doi.org/10.1103/PhysRevLett.102.010401), [optimal bounds, Theorem 2 and subsequent corollaries](https://arxiv.org/pdf/1404.5153#page=4), [published](https://doi.org/10.1088/1367-2630/18/4/045003), and [two-bit CHSH comparison](https://arxiv.org/pdf/1506.05174#page=2), [published](https://doi.org/10.1103/PhysRevA.92.030103), establish the parity-oblivious comparison. The $1/\sqrt2$ bias at zero quantum leakage is known.
* [Approximate parity constraints, Lemma 8 and Theorem 8](https://arxiv.org/pdf/2311.13474#page=11), [published](https://doi.org/10.1103/PhysRevA.109.032212), give the classical and parity-preserving success bound $3/4+\epsilon/4$. Check the different quantum comparison directly with trace distance of the receiver's two mixtures. [Distinguishability consequences of contextuality](https://arxiv.org/abs/2607.26145), manuscript, addresses limitations on state discrimination.
* [Generalizing noncontextuality, Fig. 3](https://arxiv.org/pdf/2112.09719#page=6), [published](https://doi.org/10.1103/PhysRevX.13.041001), already illustrates the failure to identify different preparations of the same square center when simulated by a four-level system. [Biased random access codes](https://arxiv.org/abs/2302.08494), [published](https://doi.org/10.1103/PhysRevA.108.042608), and [broader codes](https://arxiv.org/abs/1607.02667), [published](https://doi.org/10.1103/PhysRevA.95.052315), cover the general coding theme. A targeted search did not settle the exact overlap for three levels or the full leakage curve. These are elementary enough to expect independent antecedents. No priority claim.

## Before computation

Choose the four prefix ticks $(0,0),(6,0),(11,1),(5,1)$ and suffixes $(0,0),(1,11)$, other interior stations at zero. Check a binary signed correlation with equal setting weights, no discarded launches. Compare ordinary wave, 54B alternative, quantum simulations with and without an extra tag, and parity-preserving and leaking cases. Use one prespecified statistic, one-sided 1% size, 4,096 independent launches and 0.005 absolute bias. Test transmission 0.98, 0.95 and 0.90. Check a proof using two projections against direct optimization over state choices in random measurement bases, a separate angular scan to $10^{-6}$ and explicit density matrices to $10^{-10}$. Include nonprojective readers, failed equivalence and an independent all-setting implementation with held-out combinations.

## Queries

~~~text
1 parity oblivious multiplexing partially parity oblivious trace distance leakage 2 to 1 random access code tradeoff quantum dimension 3 shared randomness qubit
2 quantum random access codes 2 bits into qutrit binary measurements maximal success dimension witness two questions QRAC partially distinguishability
3 site:arxiv.org parity oblivious multiplexing approximate parity leakage noisy bounds quantum 2-bit trace distance preparation contextuality 2026
4 site:arxiv.org 2 to 1 random access code classical bits into qutrit 2 bits dimension 3 qubit upper bound Jordan lemma 2 binary observables quantum
5 site:arxiv.org preparation equivalence simulation square bit generalized probabilistic theory cannot embed quantum gbit parity oblivious two questions trace distance hidden degree of freedom
6 site:arxiv.org partial parity leakage quantum maximum random access code tradeoff parity oblivious multiplexing approximate operational equivalence 2026
7 site:arxiv.org 2-bit 3-dimensional qudit random access code qutrit binary input 2 1 3 dimension 1+sqrt 5 optimal success probability biased Jordan lemma
8 site:arxiv.org random access code parity distinguishability trade-off quantum parity guessing success bias mixture states trace norm POM preparation equivalence partially oblivious
9 site:arxiv.org 2026 parity oblivious multiplexing leakage trace distance preparation noncontextuality robust noise bound distinguishability of mixtures imperfect contextuality parity bounded information
10 site:arxiv.org 'parity' 'distinguishability' random access code cosine sum complementary bits general dimension pareto trade off CHSH context information dimension witness
11 site:arxiv.org experimental preparation contextuality operational equivalences noise approximate parity leakage robust noncontextuality parity oblivious multiplexing 2025 quantum advantage relaxed information
12 quantum random access RAC encoding two classical bits into qutrit 0.904508 dimension 3 2 1 Jordan lemma biased quantum communication tasks random access bounds
13 two bits into one qutrit 2 3 2 random access code dichotomic measurements qutrit prepare measure dimension witness 0.9045
14 parity guessing bias random access codes trace distance nonoblivious parity information imperfect leakage multiplicative inequality quantum biased parity oblivious tradeoff
15 generalized probabilistic theories embedding square bit quantum preparation contextuality gbit no simulation hypercube quantum theory Muller Garner
16 site:arxiv.org 'parity' 'oblivious' multiplexing relaxed constraint revealing parity operational distance quantum information advantage leakage quantitative bound random access code contextuality
17 site:arxiv.org partial oblivious transfer quantum communication complexity success probability parity oblivious communication game approximate constraints maximum parity 2 bit trace norm bias random access code
18 site:arxiv.org 'random access' 'qutrit' 2 bits one qutrit success probability dimension witness three dimensional upper bound jordan lemma
~~~
