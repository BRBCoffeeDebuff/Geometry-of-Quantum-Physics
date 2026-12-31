# 65W · How much extra cost follows from a thermal memory running continuously?

31 December 2026 UTC · [Source 2cf170eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2cf170eb85538a0bb399b220cc169d0221a11ffa) · [Plan](../RESEARCH_PLAN.md)

## Prior results

Keep the central zero probability $q$, the two resting summaries $\mu,b$ and written change rate $m$ of [65V](restingbit.md). Restrict storage to finite continuous-time Markov chains with detailed balance and unknown number of states and rates. Allow disjoint thermal components in the null. Test a strictly larger **infimum** of hidden free energy for the same readings, including the possibility that the data themselves are impossible.

* [Jia, Theorem 2](https://arxiv.org/pdf/1605.03502#page=5), [Statistics & Probability Letters](https://doi.org/10.1016/j.spl.2016.04.020), and [Baake, Baake and Sumner, §2 including Lemma 2.9](https://arxiv.org/pdf/2511.22800#page=5), 2025 preprint, address the full reversible embedding problem. Positivity of all eigenvalues is necessary. Here only a few entries of a coarse observation law are available.
* [Leinster and Meckes, Proposition 10.3 and Theorem 7.1](https://arxiv.org/pdf/1512.06314#page=22), [Entropy](https://doi.org/10.3390/e18030088), already give a bound on the order-zero diversity of a nonnegative symmetric positive semidefinite similarity matrix with a nonnegative weighting. Test the equilibrium kernel divided by the destination probability. Take the resulting reciprocal inequality as prior, and check sufficiency for realizing an entire conditional change distribution at a fixed delay.
* [Gaussian quadrature error via Hermite interpolation, p. 16](https://www.colorado.edu/amath/sites/default/files/attached-files/quadrature.pdf#page=16), lecture notes, and [Pinelis, §2](https://arxiv.org/pdf/1107.3493#page=3), survey on moment bounds, supply the extremal method. The entropy comparison is [prior](restingbit-protocol.md). Check the sign of the interpolation remainder before using it. No general sharpness by extrapolation. Searches cover later embedding results, moment bounds, Markov kernels and diversity. Incomplete indexing rules out any priority inference.

## Test plan before derivation

Seek a criterion for an equilibrium distribution of hidden changes at one delay, allowing arbitrarily rapid transitions. For the fixed design $q=.5,\mu=.25,b=5/32,m=9/16$, compute the strongest justified continuous-time cost, or construct a sequence reaching the discrete bound. Keep the four measurements exact while changing rates. Include slow, zero and arbitrarily fast contacts. Test the result using matrix exponentials, independent optimization on increasingly fine sets of change probabilities and a reversible discrete control. Use $10^{-10}$ moment checks and investigate any optimization discrepancy greater than $10^{-4}$ on the finest mesh.

If the gap exceeds .01, put the primary null budget halfway between the two limits. Design a linear test on independent resting triples and written pairs as in 65V with fixed weights before simulation. Permit .001 combined bias and report the sample size for sampling risk below .001 on each side. Use seed 65023. A rejection challenges the budget and calibrated classical rate model together. No thermal energy scale is derived.

## Fixed scoring rule after proof, before sampling

Use the [65V](restingbit.md) index convention. Take $u,v=(7\mp\sqrt{33})/16$, $r=(1/4-u)/(v-u)$, $s=(9/16-u)/(v-u)$, $\lambda=\log(s(1-r)/(r(1-s)))/(v-u)$, $M=(1-r)e^{\lambda u}+re^{\lambda v}$. Take budget $B=(\tfrac12\log(49/24)+9\lambda/16-\log M)/2$. Let $A+(1-x)(c_0+c_1x+c_2x^2)$ be the cubic matching $(1-x)e^{\lambda x}$ and its first derivative at both $u,v$.

Use 3 million independent indices. Score
$$
 I[\lambda Y-\log M+1-B-(c_0+c_1(L+R)/2+c_2 LR)/M]-A/M .
$$
Reject for sample mean above .008. Use the minimum score for unresolved events and include all other errors and false-negative effects of invalids in the combined .001. No additional thresholds will count as primary tests. Include a finite connected model, a zero-contact control, a discrete equality case from 65V and a preparation at equilibrium conditional on zero.

## Search log

~~~text
site:arxiv.org Markov chain embedding reversible monotone probability return subsets transition probability positive semidefinite detailed balance continuous time hidden state triple bound
site:arxiv.org equilibrium reversible Markov process three time correlation probabilities hidden state convex hull mixture iid conditional distribution completely positive matrices positivity detailed balance sampled dynamics
site:arxiv.org reversible transition matrix embeddability positive semidefinite Markov coarse graining continuous time necessary sufficient detailed balance Jia
site:arxiv.org lower bound relative entropy from bounded moment equilibrium transition probability positive semidefinite reversible Markov process coarse graining hidden states free energy
site:arxiv.org reversible Markov chains heat kernel one step exit probability distribution conductance profile variance hidden states PSD Jensen mixture distributions
site:arxiv.org reversible markov kernel "return" reciprocal transition probability expectation subset inverse heat kernel "positive semidefinite" independent set Caro Wei
site:arxiv.org "positive semidefinite" stochastic matrix harmonic mean row sums principal submatrix Markov chain subset probability degree Caro-Wei inverse diagonal
site:arxiv.org "reversible" "reciprocal" transition probability subset Markov law "positive" Jensen inverse exit probability bound detailed balance hitting
site:arxiv.org extremal moment problem rational moment (1-x) denominator exponential Chebyshev system four point support upper principal representation generalized moments Laplace transform
site:arxiv.org sharp upper bound moment generating function given negative moments arithmetic harmonic means exponential variance extremal distribution generalized moment problem
site:arxiv.org maximum entropy relative entropy constrained moments given harmonic mean fractional moment functions convex optimization entropy response binary projection
site:arxiv.org Leinster maximum diversity positive semidefinite matrix order zero magnitude similarity Z weighting diversity D0 theorem
site:arxiv.org "Diversity" "Markov" Leinster positive semidefinite similarity magnitude stochastic kernel entropy order 0
site:arxiv.org Markov chains conditional iid Khinchin hidden mixture of independent observations finite exchangeability positive semidefinite k-step reversible representation
site:arxiv.org Gaussian quadrature error sign fourth derivative two points s convex order extreme distributions given three moments upper bound moment generating 4 convex
site:arxiv.org moment problem extremal discrete distribution Pinelis Chebyshev T system moments bounded functions quadrature
"Maximizing diversity in biology and beyond" theorem Leinster Meckes positive semidefinite matrix maximal diversity weighting arxiv
"A solution to the reversible embedding problem for finite Markov chains" Jia doi published
"Embedding of reversible Markov matrices" 2026 DOI Baake Sumner
"Gaussian quadrature" "Hermite interpolation" error formula two nodes derivative sign theorem site:edu
~~~
