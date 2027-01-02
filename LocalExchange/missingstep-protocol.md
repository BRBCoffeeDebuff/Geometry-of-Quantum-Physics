# 90W · Does controlled loss force an ordered local response?

2 January 2027 UTC · [Source df7a21bb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/df7a21bb19c78379099604f0c4488fb8270006a7) · [Plan](../RESEARCH_PLAN.md)

## Question

[30N](../Absorption/locality.md) and [66W](watchedtap.md) give a local shared-threshold model for all passive two-counter photon probabilities. [79S](conefill.md) forces that threshold if there is an optimally small reserve for an actual energy payment. Without any payment, threshold premise, monotonicity or conditional detector independence, do a few controlled-loss settings **force** the threshold in a local share-only model? How many settings and how much shared information are needed? What would imperfect records constrain?

## Prior work

* [Puccetti and Wang, Statistical Science 30 (2015), Definition and Theorem 3.1](https://arxiv.org/pdf/1512.03232#page=11) characterize countermonotonicity for two existing scalar variables. The minimum copula and the common uniform construction are established. Here there is initially a family of response bits with no scalar ordering assumed.
* Counting out-of-order pairs is standard in [Guttman and Mokken scaling, package manual, check.errors](https://cran.csiro.au/web/packages/mokken/refman/mokken.html) and [monotonicity testing](https://www.wisdom.weizmann.ac.il/~oded/X/fnt-tcs-pt-techniques.pdf#page=102). There is no access here to multiple counterfactual settings on one trial. The premise allowing the inference must be stated separately.
* [Kumar, Li and El Gamal, Exact Common Information, manuscript §I](https://arxiv.org/pdf/1402.0062) minimize the entropy of a shared variable making two observed variables conditionally independent. A perfectly shared discrete label requires at least its entropy. Our issue is whether one is forced for **unobserved instructions** by the observable photon probability table. The search was limited to accessible manuscripts, public indexing and repository sources. No priority claim for the order or entropy facts.

## Fixed before the calculation

Use one input excitation at a single carrier and a passive network with a dump. Provide identical local pulses for each repeated fraction independent of the other fraction, randomize settings after commitment, and keep all trials. The local alternative allows arbitrary binary functions of that fraction and prior shared randomness. In a grid of $n+1$ splits require ideal full-split statistics and then remove one step of energy in separate gate settings. Test necessity of each loss comparison by deleting it, including endpoint checks. Use independent enumerations on small grids and a linear program over arbitrary binary instructions, tolerance $10^{-8}$. Hold out seven intervals and a nonuniform partition. Seed 90023.

For a feasible finite illustration take eight intervals, 10000 independent attempts per setting, simultaneous one-sided confidence bounds with family risk .005, and ideal and degraded single-photon regimes with vacuum, extra photons and detector background. Seek to bound the fraction of instructions that must follow a threshold, not to reject the obvious threshold construction. A predeclared certification target is at least .90 under the local assumptions, including a .005 total systematic allowance. A null result concerns the strength of the inference only.

## Search log

~~~text
site:arxiv.org monotonicity testing Boolean function line distance to monotone number inversions probability random pair tester
monotonicity property testing sorted sequence binary inversions bound Hamming distance matching graph violation sortedness Ergun Fischer
site:arxiv.org shared randomness simulation photon Born rule splitter thresholds uniqueness detector local response losses anticorrelation single photon hidden variables one particle
site:arxiv.org self testing classical correlations shared randomness threshold monotone response single photon loss probability detector efficiencies
positive quadrant dependence extremal coupling countermonotonicity uniform Fréchet lower bound unique random variables citation theorem quantile monotone rearrangement
site:arxiv.org Vallender Wasserstein distance cdfs quantile absolute difference monotone rearrangement coupling theorem
Guttman scalogram errors number item inversions nonparametric item response theory monotone Loevinger Guttman errors deterministic threshold cumulative scale Mokken
site:arxiv.org Vallender 1974 Wasserstein CDF integral absolute values theorem 1d
site:arxiv.org Extremal dependence concepts Puccetti Wang Theorem 3.1 countermonotonicity
site:arxiv.org exact shared randomness cost perfect classical correlations entropy conditional independence common exact information Gács Körner
~~~
