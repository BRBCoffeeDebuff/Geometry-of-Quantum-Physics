# 91N · How many answers must be missed or wrong?

2 January 2027 UTC · [Source 617f4da1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/617f4da104f58b5e0ab5a1016cd5a8811a12a3fa) · [Plan](../RESEARCH_PLAN.md)

## Is an optical return also a bound on the performance of a reader?

Compare two uses of the **same** normalized optical signals. Choose one at random and try to identify it, or compare all of them coherently against a random set of compensating phases. Given just one mean return $R$ and an upper bound $r$ on the largest eigenvalue of the mixture of reference projectors, constrain the unconditional fractions correct, wrong and blank. Include missing and multiple records. Look for equality examples at inverse integer $r$ and failure if preparation labels leak.

* The always-answer comparison at a single constructive port follows from [Bagan et al., Phys. Rev. Lett. 120, 050402 (2018)](https://doi.org/10.1103/PhysRevLett.120.050402), [manuscript (6), Lemma 1 (9)](https://arxiv.org/pdf/1708.03968#page=3) on normalized absolute coherence. [Bagan, Bergou and Hillery, Phys. Rev. A 102, 022224 (2020)](https://doi.org/10.1103/PhysRevA.102.022224), [manuscript (30)–(32)](https://arxiv.org/pdf/2004.13573#page=5) include errors and failures via entropy. The subsequent [uniform symmetric detector study, §III onward](https://arxiv.org/abs/2601.13083) and [published information comparison, (18)](https://doi.org/10.1088/1367-2630/aeac7b) study related strategies. [Fixed inconclusive rate](https://doi.org/10.1103/PhysRevA.86.040303) is an established problem.
* Use the known Landau–Pollak angle constraint. See [Bosyk et al., Proposition, angle case](https://arxiv.org/pdf/1308.4029#page=5) and the [POVM extension trail, §3, refs. 81–82](https://arxiv.org/pdf/1311.5602#page=10). Try it after recording a tentative answer and separating the unanswered trials. The remaining task is an operational specialization to a mixture of probes with calibrated norm, one combined test and the [91M](phaseecho.md) clock. No claim of priority for the inequality or the discrimination methods. Open manuscripts and indexed journal text only.

## Freeze a comparison

For four equiprobable labels use two orthogonal flat reference vectors with equal weights. Target $R=.375$. Test the linear consequence $R-.2 f-1.2e\le.30$ where $f$ and $e$ are the unconditional blank and wrong fractions. If false retain the counterexample. On each independent attempt choose the interference or label arm fairly. Score one for interference return, zero for other interference outcomes or a correct label, $-.2$ for a blank label, $-1.2$ for a wrong label. All ambiguous events go to nonreturn or blank respectively. Before the test independently bound total adverse mean shift by .004. Reject only above $.15+.004+2.2\sqrt{\log(200)/(2N)}$, $N=100000$, risk .005. A separate wire conveying the answer is the broken control. Compare coherent normalized energy fractions with single-excitation probabilities for linear optics, keeping threshold decisions distinct.

Use seed 91014. Compare path amplitudes and matrices to $10^{-8}$, vary the erasure fraction and simulate the rule. Check arbitrary instruments and nonorthogonal reference mixtures. Hold out five and seven labels. Determine whether the small 91M return excess alone gives a practical test without estimating a phase matrix.

## Search log

~~~text
site:arxiv.org multipath duality distinguishability minimum error wave particle Bagan coherence path detector robustness interference maximum visibility guessing probability exact bound
site:arxiv.org visibility operational detection m-way guessing probability coherence max interference port wave particle duality Englert multipath tradeoff
site:arxiv.org multipath wave particle duality inconclusive fixed rate error margin path discrimination coherence visibility unambiguous wrong which path errors
site:arxiv.org tight bound guessing probability quantum discrimination pure states symmetric overlap error inconclusive erasure Bagan discrimination
site:arxiv.org wave particle duality state discrimination 'inconclusive' intermediate coherence multi path which way information minimum-error duality joint failure errors
optimal discrimination equal overlap symmetric states error fixed inconclusive rate FRIO pure quantum states analytical solution equal overlap
site:arxiv.org Bagan exact duality path information coherence saturating inequality "paths" coherence sum square root discrimination 2020 monotones X
site:arxiv.org "duality" "inconclusive" wave path Qureshi discrimination upper bound states arbitrary paths exact
site:arxiv.org wave particle coherence "path information" duality Bagan discrimination exact l1 coherence For arbitrary n-path "tight" envelope Hillery 2018 2023
site:arxiv.org Bagan Hillery duality relations allow 'inconclusive' error rate 'paths' wave particle discrimination
"Wave-particle-duality" Bagan Bergou Hillery 2025 arxiv
"duality relation" "mixed" "l1" Hillery errors inconclusive path information coherence tight multipath wave particle "minimum" error probability sqrt paths
Tight wave particle duality relations l1 coherence tightness symmetric path detector states "tight" Zhang Bagan 2024 2021 bound multipath
optimal discrimination 'inconclusive' 'l1 coherence' error mixed strategy tight multipath interferometry Gram matrix witnesses which path detection
site:arxiv.org unambiguous discrimination Gram matrix success probability dual feasible witness semidefinite measurement Eldar Eq minimum error
site:arxiv.org "Multipath wave" "exact quantification" which path knowledge measurement coherence bound 2026
site:arxiv.org which path guessing probability probability maximum interference port general bound Coles min max entropy duality visibility n paths Eq
site:arxiv.org Landau Pollak POVM entropic uncertainty subspace overlap cosine norm triangle measurement probabilities projector generalized Landau Pollak Miyadera Bosyk relation
quantum wave particle duality path subspace projection rank l intermediate interference probabilities coherence which way min entropy guessing uncertainty erasure Landau Pollak
site:arxiv.org tight multipath distinguishability wave particle duality rank projectors "mutually unbiased" subspace coarse grained groups detector states fixed failure probability wrong paths
site:arxiv.org Bosyk "generalized" "Landau-Pollak" POVMs extensions positive operator valued measures 2014 Zozor
~~~
