# 56W · What does it cost to write the right count on an unrestricted sheet?

31 December 2026 UTC · [Source fb4f831](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fb4f8313b806fc5d81d929cd11daa82394d5b95f) · [Plan](../RESEARCH_PLAN.md)

## Narrow question

Permit any countable family of orthogonal recording coordinates, standard Gaussian background, and any independent random translation chosen according to the pulse. The blank has no translation. The average squared translation divided by two is the writing cost in units of $a$. A single classical reader with no input label must recover a Poisson count of mean $\lambda=b+\eta u$ for every calibrated input $u\ge0$, given fixed positive $b,\eta$. Determine the best growth of that cost. Does changing the number of modes allow a fixed cost per input action? Can a distributed system of thresholds achieve the leading bound simultaneously for this continuum, with exact laws before taking any limit? Account for the cost of information built into the source.

## Search and overlap

* [Verdú, Theorem 3, IEEE TIT 1990](https://web.mit.edu/6.441/www/reading/verdu_unitcost.pdf#page=4) via indexed text uses normalized relative entropy to a free symbol for capacity per unit cost. [Orthogonal codes](https://arxiv.org/pdf/cs/0702108#page=3) discuss orthogonal signaling and robust communication. See also [the quantum generalization, introduction](https://arxiv.org/pdf/1705.08878#page=2) ([published](https://doi.org/10.1109/TIT.2018.2854747)). These motivate the lower bound and coding strategy. [Leskelä, Theorem 5.2, Eq. 5.2](https://arxiv.org/pdf/2404.00294#page=12) ([published](https://doi.org/10.1109/TIT.2024.3472448)) gives the Poisson divergence. Neither the formula nor relative entropy contraction is new.
* [Nasser §III](https://arxiv.org/pdf/1702.00727#page=4) covers pre-processing of discrete channels. [Exact channel synthesis, introduction](https://arxiv.org/pdf/1810.13246#page=2) studies message rates and shared randomness. Here a single noisy observation must give the desired output distribution exactly at each input. The asymptotic variable is pulse brightness. No requirement to infer an arbitrary message with low error.
* A cumulative distribution ratio increasing with count is familiar as reversed hazard order, e.g. [definition on p. 10](https://arxiv.org/pdf/1606.05097#page=10). Factorization by independent maxima is elementary. Use it to look for a stochastic choice of a single occupied coordinate with a fixed bank of thresholds. The remaining comparison concerns exact synthesis with nonzero false alarms, unbounded count support and Gaussian displacement cost. Public search and selected citation checks only. References without publication links were consulted as preprint texts or indexed excerpts. No priority inference.

## Failure conditions and checks

Compare the two-mode [56V](radialnoise-proof.md) and the usual direct Poisson rate first. Seek an independent proof even for a weakened mean requirement. Give a construction or state the gap. Test blank, weak pulses, other backgrounds, saturation and vanishing efficiency. Check finite distributions directly by summation with absolute tolerance $10^{-8}$ and by Gaussian records at two sample sizes. Remove a correction as a negative control. Track truncation separately from sampling error and show what an attainable finite rejection rule would constrain.

## Queries

~~~text
1 Gaussian shift channel cost exact simulation Poisson count family Blackwell experiment minimum energy Kullback Leibler divergence per unit cost
2 Verdú capacity per unit cost Gaussian channel normalized divergence pulse position modulation Theorem 3 IEEE 1990
3 Gaussian additive noise simulate Poisson counts signal encoder minimum energy photon counting relative entropy divergence high intensity
4 site:arxiv.org channel simulation with input cost exact simulation Gaussian output Poisson channel Blackwell deficiencies
5 site:arxiv.org channel simulation relative entropy divergence Gaussian noise additive random shift Kullback cost energy AWGN
6 Gaussian optical random field fixed signal energy Poisson count tail divergence classical hidden variables Wigner detection cost
7 site:arxiv.org data processing inequality relative entropy Poisson distribution Poisson point process divergence explicit formula Leskela
8 site:arxiv.org Verdú capacity per unit cost additive Gaussian channel energy hypothesis testing relative entropy zero cost symbol
9 site:arxiv.org simulation channel at scale independent ratio stochastic encoder statistical deficiency channel Blackwell input constraints
10 site:arxiv.org exact Borel Markov kernel Poisson from Gaussian shift normal statistical experiment Blackwell count rates convex order
11 Gaussian random field channel information finite energy signals mutual information Gaussian white noise relative entropy Duncan identity Girsanov shift
12 site:arxiv.org energy per bit pulse position modulation white Gaussian channel zero cost symbol Verdú relative entropy later
13 site:arxiv.org Kullback Leibler variational formula Donsker Varadhan poisson expectation KL mean exponential family minimum
14 exact channel synthesis on noisy Gaussian channel remote generation probability distribution without common randomness single use distribution matching channel simulation Blackwell
15 "On Channel Capacity per Unit Cost" "Theorem 3" zero-cost Verdú doi divergence relative entropy
16 independent Bernoulli reverse hazard representation maximum of flags Poisson distribution CDF ratios reversed failure rates discrete max-infinite divisibility
17 probability orders reversed hazard rate independent maximum max convolution deconvolution representation distribution auxiliary Y reliability theorem
18 orthogonal pulse position modulation exact Poisson random output Gaussian threshold receiver maximum index rare false alarms simulate distribution
19 exact channel simulation via noisy pulse position modulation noisy index stochastic encoder output distribution maximum flag Poisson Gaussian shift cost
20 site:arxiv.org 'reversed hazard' stochastic ordering maximum independent distribution reversed failure rate discrete variables CDF ratio
21 site:arxiv.org cost gaussian hypotheses indexed orthogonal codeword unequal error per message communication energy zero cost symbol orthogonal
22 "reversed hazard rate order" "if and only if" cumulative function ratio stochastic orders likelihood ratio implies discrete F reversed Hazard Shaked 1.B.41
23 site:arxiv.org "reversed hazard rate order" distribution functions ratio stochastic orders definition
24 site:arxiv.org Gaussian channel exact resolvability exact distribution simulation one shot relative entropy bound common randomness simulation channel approximate
25 "Orthogonal Codes for Robust Low-Cost Communication" doi "Exact Channel Synthesis" 1810.13246 IEEE
~~~
