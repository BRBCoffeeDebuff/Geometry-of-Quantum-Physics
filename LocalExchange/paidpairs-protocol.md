# 67D · When an inefficient local reader can imitate the counts, can it pay for the whole record?

31 December 2026 UTC · [Source dcafdcad](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dcafdcad57cdbc1b9381792895cb863349bec7e0) · [Plan](../RESEARCH_PLAN.md)

## Question, closest results and limits

Use exactly the [three equal pairs](watchedtap.md). Compare the ordinary one-photon count law and an alternative in which **each** active path receives a spendable half unit every trial. The active pair is chosen independently and uniformly. Each lamp has its own store, initially full, capacity $K$ in units of the required payment. A real mark spends one. Each lamp may spill excess, apply the incoming energy directly and use arbitrary shared prior randomness. Forbid later loans, reset power and exchange between lamps. Ask for the smallest total variation distance from the *whole* independent record of choices and three flags, for efficiency $\eta\le 2/3$ where the raw one-gate count law is locally attainable. How much extra energy per launch would instead suffice to maintain exact independent records? Mark energy and incoming energy are separate hypotheses in this test.

* [27G, “For a probability law”](../WaveHistory/wheel-proof.md) already identifies infeasible mass with optimal total variation when a single reader can sample a complete list of allowed thresholds. That conditioning need not be possible here. Neither the future pair nor the other lamps' stores are known. [30Q](../Absorption/balance-proof.md) gives optimal traffic with a shared conserved reserve and one payment each launch. [30R](../Absorption/histories-proof.md) counts zero-traffic strings. They do not cover independent fills with losses and randomly selected pairs. The single-gate instructions are prior [30N](../Absorption/locality-proof.md) and [66X](tapefficiency.md).
* [Ozel and Ulukus, §V, Theorem 2](https://arxiv.org/pdf/1009.5975#page=4), [IEEE workshop](https://doi.org/10.1109/PIMRCW.2010.5670389), substitute silence when a symbol would overdraw an energy budget. [Shemuel, Sabag and Permuter](https://arxiv.org/abs/2502.07566), 2025 preprint, abstract and binary energy harvesting channel model, consider coding capacity with a unit battery. See also the greedy policy and reflection references [in 30Q](../Absorption/balance-protocol.md). The rule and finite-state accounting are familiar.
* [Khrennikov, Nilsson and Nordebo, §2.2](https://arxiv.org/pdf/1112.5591#page=6), [JPCS](https://doi.org/10.1088/1742-6596/361/1/012030), use a detection threshold. Crossing a threshold does not by itself remove a unit of energy. The specific issue here is whether separate causal readers can jointly attain the history bound when the choice is fresh on each gate. Searches include later work on battery channels, local detection and random waves. Public texts and indexes cannot certify originality.

## Comparison fixed before simulation

For each trial the target is no report with probability $1-\eta$ and one report at either tested site with probability $\eta/2$ each. All other patterns remain in the record. The benchmark is one prepared photon at one angular frequency, independent passive routing, recovered detectors, a full transfer on a successful absorption and no false reports. The same statistics follow from a randomly routed whole energy unit. Compare with independent draws of the local instructions before each fresh setting, both with and without the payment constraint. Test a freely powered mark, zero capacity and low efficiency as controls. Vary $\eta=0,1/4,1/2,2/3$ and $K=0,1/2,1,2$, holding out $\eta=.6$ and $K=1.5$. Check the edge of local feasibility above the permitted range. No fractional gate timing within a launch is assumed.

Compare finite-state propagation with exhaustive enumeration through four gates and a distinct direct test on intervals of the observed record. Require deterministic agreement within $10^{-9}$. Compare a finite expected extra payment with its long-run limit and independently verify the minimum for selected records. Keep any discrepancy between affordable pair frequencies and affordable histories.

Primary design uses 1,000 independent blocks of 64 launches, seed 67004, $\eta=.5,K=1$. Count a block if any lamp in any contiguous gate range reports more units than its capacity plus its full allowed inputs. Include blank and inactive gates. Reject the split-payment model above a .15 fraction, allowing at most .04 probability of an adverse error per block, including uncertainty in energy input, costs, store size and false reports. Spell out the calibration margin and power before proposing hardware. This is the only confirmatory design.

## Search log

~~~text
site:arxiv.org "finite" "energy" "photodetection" classical waves threshold accumulation energy detector memory efficiency shared randomness single photon model
site:arxiv.org detector classical energy accumulation threshold single photon splitter coincidences efficiency reservoir history local detector model
site:arxiv.org photon counting detector local hidden variables finite reservoir battery single photon energy conservation losses avalanche threshold detectors
finite storage Bernoulli input demand inventory discrete queue lost sales minimum emergency replenishment battery harvesting saturated random walk energy shortage Bernoulli outage Markov chain
site:arxiv.org energy harvesting finite battery Bernoulli random walk power outage probability energy buffer birth death constant supply demand Bernoulli
site:arxiv.org minimal regulator reflected random walk interval Bernoulli stationary geometric doubly reflected Skorokhod map finite buffer expected rate losses
site:arxiv.org finite battery energy harvesting channel "total variation" output distribution clipping binary sequences causal constraint impossible outage
site:arxiv.org k constrained sequences noiseless energy harvesting binary battery admissible finite state channel capacity finite-battery input sequence feasible
site:arxiv.org energy harvesting "best-effort" transmit zero if energy insufficient outage coupling infeasible probability save transmit finite battery
site:arxiv.org "threshold signal detection" photons Khrennikov energy Brownian motion detector anticorrelation threshold 2026
site:arxiv.org beam splitter event based model detector simulation output correlations memory interference photons challenge 2025 2026
~~~
