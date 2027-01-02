# 88P · Can an exactly calibrated count follow the hidden comparison?

2 January 2027 UTC · [Source 20527b97](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/20527b97d45cc6b8e9f9846e6560c949bcb7c62d) · [Plan](../RESEARCH_PLAN.md)

## Comparison before proof or computation

Keep the [source copies](phasecopies.md) with unknown gain $p$ and arbitrary common relative phase. Draw $x$ independently uniformly. Demand the first-answer rate $p$ for every gain and phase, with all trials kept. Among those measurements seek the least possible disagreement with $1\{x<p\}$ at each fixed gain in the worst case over phases. Compare a reader given $x$ numerically with one getting the same number of copies of an independent share qubit with intensity $x$ and separate unknown phase. Include one copy. Ordinary quantum probabilities, no hidden numerical gain and no inverse source. The direct analyzer has disagreement $2p(1-p)$ and exact rates. A classical receiver supplied both numbers can implement the comparison directly.

## Prior results

* [Haapasalo, Heinosaari and Pellonpää](https://doi.org/10.1007/s11128-011-0330-2), [p. 7, paragraph preceding Proposition 4](https://arxiv.org/pdf/1104.4886#page=7), recall that every projection-valued measurement is extreme. Thus a sharp one-copy measurement cannot be a nontrivial average over an independent auxiliary variable. Treat this obstruction as known. [Probability-based comparison](https://doi.org/10.1103/PhysRevA.85.062301) concerns distinguishing identical from different states.
* [Experimental Quantum Bernoulli Factories via Bell-Basis Measurements](https://doi.org/10.1063/5.0335817), [§II](https://arxiv.org/pdf/2602.06193#page=1), studies a different target function and supplied coherent coin. Here the target rate is the input probability itself. The objective is also to match a specified event on that very launch. Use the [88O screen](phasecopies-protocol.md) for independent count measurements under phase averaging.
* The [bathtub principle, Lieb and Loss, Theorem 1.14](https://www.math.toronto.edu/almut/MAT1000/LL-1.pdf#page=28) allocates bounded mass first to the most favorable locations. [Acar et al., p. 975, Eq. (1) and the next displayed formula](https://files.ele-math.com/articles/jmi-12-74.pdf#page=1), [JMI 12 (2018)](https://doi.org/10.7153/jmi-2018-12-74), give the ordinary and genuine Bernstein–Durrmeyer operators. Check for equivalent kernels before claiming any formula as new. The binomial mean absolute deviation is classical. A linked full text of the 2013 sharp estimate redirected to an author page.
* Searched exact simulation, comparison, common randomness, sharp observables, binomial completeness and approximation kernels. Public results and selected cited texts, incomplete access and no priority inference.

## Checks and decision

Compare analytic disagreement with a separate constrained linear optimization over all phase-averaged rules on small copy counts. Require $10^{-8}$ agreement on optimal risk and hold out 0.7 and an extreme gain from calibration. Test ties, endpoints, one copy, phase dependence and a deliberately miscalibrated majority control. Verify a separate integral and the asymptotic scaling if possible. Record the gate counts needed for a fresh test. Explicitly distinguish labels known to a calibration referee from the information available to the receiver.

## Search log

~~~text
site:arxiv.org quantum optimal calibrated Bernoulli factory exact simulation binomial estimate decision p>x unknown random threshold coupling two coins
site:arxiv.org "Bernoulli factory" simulation exact p coins identity number of heads Bernstein polynomial conditional coupling same uniform sample threshold calibration
site:arxiv.org unbiased output Bernoulli binomial complete sufficient statistic random variable threshold maximal coupling threshold disagreement binary probability absolute error
site:arxiv.org pure states qubit compare unknown populations mixed states higher probability compare samples quantum hypothesis testing bins independent phases threshold abstain
site:arxiv.org ranking and selection probability compare two binomial proportions conditional most powerful test sign calibrated sample average common random number
site:arxiv.org "Bernoulli factory" "quantum" quantum-to-classical unbiased probability qubits unknown phase exact number of queries matched outcome
site:arxiv.org maximal common randomness coupling uniform threshold disagreement two Bernoulli distributions calibration monotone signal binary Neyman Pearson
site:arxiv.org uniform threshold realized label exact response function separate common randomness correlated sampling unbiased quantization Bernoulli decentralized p and q
binomial two samples probability tie exact identity expected absolute difference independent binomial order statistics Bernstein Durrmeyer operator expected mean absolute deviation binomial Beta
"binomial" "complete sufficient" UMVU Lehmann Scheffe probability estimator binomial proportion order statistics Rao Blackwell lecture notes
site:arxiv.org optimal common randomness unbiased correlated quantization Bernoulli sampling same randomness binary mean known probability threshold 2026
site:arxiv.org "quantum Bernoulli factory" unknown phase "classical" quantum coherence random coin copies exact Bernoulli factory unknown relative phase
site:arxiv.org "extremal" "sharp" observable joint measurability sharp marginal deterministic postprocessing projection valued measurement POVM quantum compatibility theorem
site:arxiv.org optimal binary calibrated measurement approximation noncontextual outcome programmable instruments POVM rank one sharp measurement convex extremal hidden random variable
"Bernstein" "genuine" "Durrmeyer" first absolute central moment beta linear functions end points asymptotic  operator
"genuine Bernstein-Durrmeyer operators" "absolute" central moments Gonska approximation probability beta variables Markov kernel
"mean absolute deviation" binomial distribution exact formula Diaconis de Moivre expected error probability k/n Bernstein polynomials
"bathtub principle" theorem 1.14 Lieb Loss constrained maximization probability monotone evidence
site:arxiv.org "pvm" "extremal" convex measurements rank one extremal projection POVM Haapasalo Heinosaari Pellonpaa
site:arxiv.org quantum Bernoulli factories unknown qubit "phase" measurement probabilities Jiang Zhang Dale Rudolph
~~~
