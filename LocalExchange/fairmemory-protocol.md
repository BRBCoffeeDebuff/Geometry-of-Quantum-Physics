# 74Z · Can a reader keep guessing every turn while the whole visible stream stays fair?

1 January 2027 UTC · [Source 75f042e1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/75f042e194681876f94d1cc738370ad64268c3c7) · [Plan](../RESEARCH_PLAN.md)

## What is being tested

Use the fresh-window process from [74Y](newturn.md). Give the reader one binary early flag per full turn. Demand a public binary guess immediately after every window, with identical fair independent reports at every fixed remote angle. First allow a growing count. Then ask for the best steady accuracy of an autonomous device with $S$ hidden memory states. The input bias is unknown. Include the costs and visibility of entering the operating regime.

* [Vovk et al., Eq. (1) and Prop. 1](https://proceedings.mlr.press/v152/vovk21b/vovk21b.pdf#page=3), PMLR 152 (2021), referring to the 2005 Thm. 8.2, already give independent uniform sequential randomized ranks for exchangeable inputs. Using a count and a fresh uniform draw in a tie is prior work. [74Y](newturn-protocol.md) credits the fixed-count optimum, including the noiseless classification result. The question here is the cost of a finite internal memory when reporting every turn.
* [Owen & Horowitz, Eqs. (29)–(30)](https://arxiv.org/pdf/2112.07777#page=12), [Nature Communications](https://doi.org/10.1038/s41467-023-36705-8), use positive tree polynomials in a parameter to bound kinetic sensitivity. [Mossel & Peres, Thm. 1.1](https://arxiv.org/pdf/math/0304143), [Combinatorica](https://doi.org/10.1007/s00493-005-0043-1), characterize coin simulation with a finite automaton. [Morina et al., §2.1](https://arxiv.org/pdf/1912.09229#page=5), preprint consulted, construct probability ladders and exact samplers. [Berg et al.](https://proceedings.mlr.press/v134/berg21a.html), PMLR 134 (2021), study bias estimation with deterministic finite memory. These objectives differ from maximizing agreement with the current input under a prescribed complete output process.
* Checked later rank and privacy work, finite queues, reversible sampling, geometric stationary laws and conditioned random walks. Prior exact identification limited by available articles, preprints and index records. No claim to new random-number generation, a new Markov tree formula or an experimental discovery.

## Predeclare

1. Each scheduled window supplies an independent flag with unknown common probability $p$ ranging over a nontrivial interval. Randomized causal electronics may also draw independent private randomness. Compare with a quantum receiver that emits one independent fair coin per window. For a state-count claim restrict to an irreducible stationary time-homogeneous finite Markov device with no additional clock, memory or feedback from a stored output. Specify whether a matched initialization, separate preparation, clock or fresh noise is required. Seek a sharp steady disagreement bound even for marginal fairness, try to attain it with independent reports. Check fixed and changing settings separately.
2. Test small registers and states through 16 at the balanced input, example angular probabilities, .1 and .93, and analytically at zero and one. Check arbitrary short output strings by explicit matrices or enumeration to $10^{-9}$, compare with independent linear optimization, growing memory and direct simulation. Include a wrong initialization, tied inputs and correlated histories. At least 100,000 independent trajectories per main rate to .007, seed 74026. Separate steady memory, startup resources and convergence time.
3. Sole prospective comparison in a programmable emulator with a separate hidden audit channel. At $p=.5$ compare a four-state steady reader to a larger reader by the frequency of wrong answers on one turn from each of 16,384 independent preparations. Use .002 absolute rate bias and a one-sided .001 Hoeffding test, 20,000 synthetic experiments. Public data alone cannot score the guesses. Combined output and audit data are a different readout. Include all launches.

## Search log

~~~text
sequential ranks independent uniform iid ranks Renyi Theorem randomized tie breaking exchangeable conformal calibration theorem proof
online conformal p-values randomized ties independent uniformly distributed exchangeability Vovk Theorem 2025 citations
online exchangeability martingales sequential rank independent exact with binary conformal predictor smoothed p value
online rank statistical parity classifiers sequential independent ranks prediction under demographic parity online fairness optimal labels
sequential perfect privacy iid Bernoulli ancillary independent output stream optimal utility prediction labels sequential disclosure exchangeable
online universal random number generation unknown source bias streaming Elias Peres Von Neumann finite memory optimal unbiased random bits variable time
low latency privacy preserving disclosure binary stream memoryless observations sequential privacy time series privacy utility iid hidden attribute
sequential generation random samples binomial statistic rank test random tie history max coupling guess universal one sample randomized pit
ordered sampling ranks distribution free measurements quantum trajectories time readout conditional privacy ancilla phase switch delayed
optimal causal privacy filter Markov leakage process nonanticipatory disclosure ranks statistical parity online guessing i.i.d. samples 2026
Bell trajectories hidden temporal observation non signalling operation memory consecutive windows detector inaccessible pointers no disturbance
streaming conformal pvalues independent ties exchangeability exact counts conformal martingales Vovk Shafer Theorem 1 p values
site:arxiv.org conformal p-values independent random uniforms smoothed sequential scores rank theorem exchangeability Vovk randomized p-values formula
"p-values" "independent" "uniform" "smoothed" exchangeability Vovk section proof pdf Proposition online conformal
finite state coin Bernoulli factory rational probabilities theorem Keane O'Brien Mossel Peres finite automaton
finite memory statistics coin bias estimation rational functions stationary distribution Hellman Cover bounds finite states Bernoulli positive coefficients
finite state stochastic machines derivative bound output polynomial sharp threshold Markov chain tree stationary sensitivity number states Owen Horowitz
finite memory time homogeneous decision systems Bayesian coin hypothesis testing maximum stationary total variation probabilities positive input finite-state estimation 2026
universal Bernoulli factory approximation absolute value function finite state sharp rational positive coefficient approach cusp approximations
"optimal" sequential "privacy" randomized ranks conformity maximize classification accuracy leakage parameter zero independent output universal unknown probability
multi time no signalling quantum dynamics equal marginals trajectory instruments no signalling temporal correlated ranks hidden states privacy
finite memory Bernoulli source randomized fair classifier stationary Bernoulli factory Markov chain tree exact fair output with minimal Hamming distortion unknown parameter
stationary coupling iid Bernoulli shift fair coins minimum Hamming cost finite state transducer universal coupling maximal matching finite randomness output
information theory finite state Bernoulli estimation orders stationary distribution tree theorem exact lower bound Bernoulli bias memory Hellman Cover 1970
site:arxiv.org finite state sensitivity bound Owen Horowitz kinetic proofreading Markovian networks number binding sites spanning tree
site:arxiv.org Mossel Peres "New coins from old" finite Bernoulli factory rational
stationary finite buffer Burke reversibility Bernoulli arrivals independent departures emission fair unbiased bits finite queue Hamming cost
finite-state Bernoulli iid biased input produce random fair coin Hamming distance distortion universal perfect steganography conditional uniform type
finite memory classification statistical parity bias minimization online uniform binary privacy hidden Markov transducer Bernoulli coin state unknown
finite state Markov randomized transducer stochastic bitstream unbiased bit output equilibria detailed balance reversible Markov unknown Bernoulli
"finite" "bounded memory" Bernoulli factory exact coupling Bernoulli maximal coupling unknown bias probability fair coins coupling disagreement
weighted discrete L1 Poincare inequality geometric distribution path Cheeger Dirichlet constant level sets total variation
site:arxiv.org exact sampling finite truncated geometric distribution biased Bernoulli random walk perfect sampling coupling from the past stationary monotone
"size limits sensitivity" kinetic schemes publication DOI Owen 2023 Markov chains
site:arxiv.org sequential prediction randomized ranks p-values independence vovk 2025 2026 theorem exchangeable random ties
"new coins from old" Mossel Peres DOI combinatorica 2005
site:arxiv.org exact transfer coupling Bernoulli entropy iid one sided finitary coding stochastic process likelihood
finite memory "estimating a probability" Cover finite-state question theorem Hellman journal DOI
"conditioned" Bernoulli random walk truncated geometric Doob h transform adding coins sample unknown p exact state stationary Bernoulli factory dice
"sampling" "truncated geometric" Bernoulli factory stationary perfect coupling unknown odds coin ladder dice enterprise Morina 2022
"birth-death" "Bernoulli factory" rational function perfect sampling ladder distribution expected number flips
"causal" "Bernoulli" universal coupling preserving output independence unbiased information "rank" ancillary approximate classification
finite-state fair outputs copy independent Bernoulli samples minimum mismatch memory fairness perfect privacy correlation state cost 2026
Pitman transform Bernoulli random walk biased geometric conditional distribution given 2M-X property q stochastic RSK Markov kernel Pitman
Robinson Schensted correspondence biased binary random word conditional distribution uniform crystal geometric independent Bernoulli signs maximum random walk
Morina Bernoulli dice enterprise pdf perfect sampling ladder random coins arxiv
Rogers Pitman 2M-X discrete random walk conditioned to stay positive transition geometric conditional maximum arxiv theorem
~~~
