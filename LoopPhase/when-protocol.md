# 29T · How soon can the surface produce a definite arrival label?

28 December 2026 UTC · [Source ba28d62](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba28d62365e2fec6a0b982329f94c2e45ebf9472) · [Binary precursor](../Fields/deadline-proof.md) · [Surviving family](distance-proof.md)

## Claim and prior work

Use n uniform arrivals with pure marks $u_j=(|0\rangle+e^{2\pi i j/n}|1\rangle)/\sqrt2$. Hold at fixed [29S](distance.md) chord rate $\lambda$. The returned channel from launch has $K_{ij}(t)=\exp[-\lambda t\sin^2(\pi(i-j)/n)]$. Bound the probability of an exact error-free time report already made by t, allowing an explicit inconclusive branch. Can a single sequential observer reach the curve at multiple times while leaving this same unread channel? What could a wave-only test bound if labels occasionally err?

* [Chefles and Barnett, Phys. Lett. A 1998](https://doi.org/10.1016/S0375-9601%2898%2900827-5), [Eq. (3.15)](https://arxiv.org/abs/quant-ph/9807023), give the symmetric unambiguous discrimination optimum. [Dunjko and Andersson, J. Phys. A 2012](https://doi.org/10.1088/1751-8113/45/36/365304), [Gram transform lemma and smallest-eigenvalue discussion on pp. 3–4](https://arxiv.org/abs/1206.5093), cover the transformation and convolution ingredients. [Bera et al., PRA 2015](https://doi.org/10.1103/PhysRevA.92.012118), [§§II–III of the manuscript](https://arxiv.org/abs/1503.02990), already relate unambiguous path discrimination to multi-path interference via coherence. The single-time optimal eigenvalue is established prior work.
* [Sentís, Martínez-Vargas and Muñoz-Tapia, Quantum 2022](https://doi.org/10.22331/q-2022-02-21-658), [Eqs. (20)–(21) and §§4–5](https://arxiv.org/abs/2107.02127), study optimal online tests using local measurements and classical memory, including constant overlap ensembles. [Blume-Kohout, Croke and Zwolak, manuscript](https://arxiv.org/abs/1201.6625), pp. 1–2, compress a pure-state decision to a coherent register. [Pérez-Guijarro et al., Quantum 2025](https://doi.org/10.22331/q-2025-11-20-1919), [Theorems 1 and 2](https://arxiv.org/abs/2504.21704), bound expected sample counts. Allowing coherent memory changes the resources compared to local tests on a time slice.
* [Zhou and Leditzky, 2026 preprint](https://arxiv.org/abs/2609.40182), Theorem 6, Eqs. (15)–(17), already connect discrimination of phase states with a random walk on the dual group. Their metric is total variation for a minimum-error problem. Look for separation in the zero-error problem. [Fill, Theorem 5.3 and §5.1](https://arxiv.org/abs/0707.4042) give a sharp stationary dual and independent exponential waiting times for a continuous-time birth and death chain. Use this classical result as a check, with a direct derivation for this cycle. No shortest physical walk follows.
* [26O](../Fields/watch.md) and [26P §1](../Fields/deadline-proof.md) distinguish confidence, exact certainty and unread attenuation, including the sharp binary curve. [29R](patch-proof.md) and [29S](distance-proof.md) exhibit coherent causes of identical reduced statistics.

Searched unambiguous discrimination, cyclic coherent states, sequential optimality, clocks, mixing and separation, strong stationary times, measurement trajectories, optical complementarity, uncertain labels and error margins. Checked cited precursors, later bounds and related preprints where accessible. Some searches provided abstracts or indexed excerpts only. No claim to priority for the following specialization or test.

## Before computing

1. Test $n=2,3,4,5,8,16,32,64$ including parity, short and long holds. Compare the Gram eigenvalue, direct walk evolution, a waiting-time sum, and probabilities from repeated instrument updates. Require $10^{-9}$ absolute agreement. The unit of duration is $1/\lambda$. State how the mean scales holding either the rate or neighboring attenuation fixed. Keep the unknown initial clock law separate from the wait to read it.
2. Check a coherent register carried through a sequence of inconclusive probes against just resetting and trying again. Include nonuniform interrogation grids, refinement, a pure phase control, absorbing outputs and a deliberately false detector. Specify whether the optimum needs a clock, access to unobserved states or infinite strength. Distinguish unattained continuous monitoring from arbitrarily fine finite inspections.
3. Primary instrument uses eight modes and duration $4/\lambda$. Prepare an equal coherent wave with all phases secretly randomized among four quarter turns independently, remove these phases after the recorder and measure the Fourier output halfway around the clock. Query whether a report made before this test is correct on at least 40% of uniform named launches and wrong on at most .001 of all such launches, allowing the rest to be inconclusive. Bound that hypothesis using the single monitored output even with misrouting. Complete every miss by a uniform random output. Allow .001 residual systematic bias on the completed output probability, one-sided size .01 and power .95 against the chord channel. Check phase leakage, missing modes, and errors. Count only this one primary test. Explain which conditional model it can reject.
4. If an exact label is compatible with the same channel as no label, preserve that non-identifiability. Record any resource requirement or new physical premise needed to turn a possible timing law into an actual prediction.

## Search ledger

~~~text
m4929  unambiguous discrimination symmetric pure states Gram matrix minimum eigenvalue optimal success Chefles Barnett cyclic qudit geometrically uniform coherent states optimum USD quantum filtering
m4930  continuous sequential unambiguous state discrimination optimal quantum memory copies adaptive measurements online identification state known group symmetric cyclic unambiguous conclusive optimal each prefix
m4931  online unambiguous discrimination symmetric states success at every stopping time quantum memory coherent failure preserving partial result sequential state separation pure states minimum eigenvalue symmetric
m4932  sequential unambiguous quantum state discrimination collective optimum every number of copies online adaptive measurement unlimited copies conclusive time expected sample size 2026
m4933  phase shift keyed coherent state unambiguous discrimination Fourier photon number modulo order symmetric group Poisson probability smallest optimal continuous monitoring receiver
m4934  quantum trajectories dephasing Schur channel probability unambiguous measurement conclusive early decision coherent interference environment dephasing largest uniform weight completely dephasing minimum eigenvalue Gram
m4935  strong stationary time quantum states unambiguous discrimination symmetric Gram matrix quantum information random walk on group minimum eigenvalue Fourier probabilistic transformation
m4936  classical strong stationary times quantum unambiguous pure-state discrimination Gram matrix separation distance quantum coupon collector identification group symmetric states
m4937  strong stationary time cycle random walk separation distance distribution eigenvalues product Diaconis Fill dual birth death chain hitting time fastest continuous time
m4938  continuous time simple random walk on cycle fastest strong stationary time cosine eigenvalues separation exact cycle antipodal random walk scaling
m4939  unambiguous discrimination phase alphabet finite qubit states multiple copies dephased environment minimum eigenvalue symmetric states finite clock cyclic coherent phase references asymptotic 2026
m4940  quantum record apparatus exact state discrimination coherent measurements probability readable event stochastic collapse Poisson waiting time environment non orthogonal records unambiguous decoherence
m4941  finite quantum memory optimal discrimination pure product states quantum sequential coherent multiple copies quantum data compression Gram matrices ancilla streaming Helstrom
m4942  symmetric state unambiguous discrimination optimal conclusive probabilities clock states infinite number of copies sequential optimal stopping Gram subtract diagonal quantum memory access
m4943  quantum information first detection environment monitored jumps dephasing cyclic unambiguous signals waiting time collective continuous quantum measurements stochastic master equation state reduction timing
m4944  generalized dephasing channels mixture maximal probability complete dephasing entanglement breaking fraction Schmidt number quantum channel weight Schur correlation matrix minimum eigenvalue USD
m4945  "strong stationary time" cycle random walk separation Fourier birth death Diaconis Fill fastest strong stationary dual sum of exponentials cycle separation lazy continuous time antipodal
m4946  Fill fastest strong stationary dual monotone birth and death chain separation independent exponentials spectral theorem infinite continuous time eigenvalue product 2009 arxiv
m4947  unambiguous quantum state discrimination "random walk" symmetric states group representation Fourier coefficients strong stationary probability state conversion quantum information
m4948  "separation distance" unambiguous identification states Gram matrix state discrimination random walks covariant hidden subgroup group symmetric USD exact sample complexity
m4949  sequential unambiguous discrimination symmetric pure states "quantum memory" optimum expected hitting time online coherent residual memory inconclusive state 2026
m4950  online optimal discrimination coherent quantum memory inconclusive answers unambiguous USD optimal prefix state discrimination failure Gram matrix every step 2026
m4951  expected number copies multiple symmetric pure states unambiguous discrimination 2026 no error optimum memory Gram matrix clock sequential quantum hypothesis
m4952  dephasing quantum time of conclusive measurement uniform phase states multiple copies online identification psk discrimination Chefles Barnett 2026 symmetric equidistant clock state
m4953  phase shift keyed coherent state conclusive sequential optimal time-resolved receiver unambiguous state discrimination qubit trine multiple outputs average time success probability clock memory
m4954  online identification symmetric pure states 2026 references Sentis sequential unambiguous copies expected cost collective with finite quantum memory
m4955  time optimal continuous measurement exact collapse distribution clock quantum jumps projective measurement finite time repeated ancillas unambiguous discrimination minimum eigenvalue diagonal Schur dynamics
m4956  strong stationary times cycle fastest mean n squared over 12 continuous simple random walk circle pure birth explicit law antipodal heat kernel separation random walk
m4957  Zhou Leditzky discrimination mixing time separation unambiguous sample complexity optimal success geometrically uniform pure states min eigenvalue Gram 2026 follow up
m4958  quantum discrimination unambiguous sample complexity symmetric states separation mixing time pure states covariant Fourier success probability unambiguous dual random walk 2026
m4959  wave particle duality multi path unambiguous state discrimination fringe visibility minimum port probability dark fringe n paths duality Bera Qureshi coherence inequality
m4960  minimum interference intensity symmetric slit unambiguous path discrimination success multi path interferometer optimal darkness minimum output fidelity upper bound
m4961  uncertainty relation mutually unbiased bases guessing with inconclusive outcome exclusion uncertainty dark output guessing probability complementarity path coherence partial ignorance min max entropies
m4962  unambiguous measurement conclusive fraction finite errors robust probability bound joint measurability noisy mutually unbiased observable single dark output hidden Fourier input exclusion
m4963  unambiguous discrimination erroneous outputs quantitative success tradeoff error rate multiple symmetric pure states margin fixed failure sequential time states Bagán Herzog maximum confidence minimum error
m4964  sequential identification of symmetric states coherent online flag optimal at every copy probabilistic transformation Gram slack memory theorem 2026
m4965  fastest strong stationary time continuous birth and death chain eigenvalue independent exponential distribution Fill theorem separation continuous 2009
m4966  unambiguous path distinguishability fringe multipath phase randomized test probability conclusive tag detector quantum eraser no postselection visibility upper bound finite errors
~~~

## Extension after the finite-grid check

The [frozen first test](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ec89a1ca1cb372994da3368af78b1a12a0fe6fb) remains primary. After the successful finite-grid comparison, ask whether the waiting law has an ideal **continuous** realization with a finite number of interactions. Permit the time signal itself to remain accessible for controlled operations. Require agreement with the complete channel at every time from launch. This is weaker than agreement for all possible intervening operations. Compare all the original n, verify positivity and channel agreement by direct spectral products and stochastic matrices to $10^{-9}$. Do not infer finite gate strength from finite jump rates.

The key precedent is [Fill, Eq. (5.1), Lemma 5.2 and Theorem 5.3](https://arxiv.org/abs/0707.4042), giving the stochastic spectral products for the folded walk. Check the specialization to a coherent register of arrival marks. [Melo et al., 2025 preprint, abstract](https://arxiv.org/abs/2511.02163) recycle inconclusive states for minimum-error discrimination. [Wang, 2026 preprint, abstract](https://arxiv.org/abs/2612.24026) concerns how multitime interventions expose memory. The [earlier restart control](../Fields/deadline-proof.md) is a concrete warning about equality from launch alone.

~~~text
m4967  Fill Miclo nonnegative spectral polynomials birth death pure birth chain nonnegative kernel Markov generator sorted eigenvalues strong stationary time link spectral decomposition cycle random walk
m4968  quantum measurement conclusive timing sequential stages phase states coherent partial marks random clock Erlang hit time exponential wait finite dimension dephasing reduction fastest stationary dual quantum trajectories
m4969  Markovian embedding sequence of correlated collision models dephasing reused ancilla multi-time interventions exponential phase coherent probability readout state independent rates
m4970  sequential unambiguous discrimination clock phase symmetric states continuous monitoring each stage physical probability unambiguous identification covariant ancilla pure birth process
m4971  spectral polynomials nonnegative circulant cycle kernel Diaconis Miclo Fill theorem positive eigenvalue product nonnegative semigroup reversible chains probability loop
m4972  strong stationary dual quantum channels continuous time Lindblad quantum hitting times stationary exact absorption chain measurements finite ancilla nonorthogonal recorder dephasing
m4973  quantum jumps Poisson waiting times random rate piecewise unitaries projective measurement conclusive label optimal dephasing non-Markovian memory hidden time instrument 2026
~~~
