# 31U · A test of the time probability law after a silent first half

28 December 2026 UTC · [Source d7e924d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d7e924dc1faaa2af33913f2b24766f90b243c74e) · [31T](reject.md) · [20](../TemporalPaths/weights.md)

## Prior work and remaining question

One normalized incident waveform, one ideal report somewhere in time. Its measured mode weights are squared lengths. Give them no interpretation as probabilities initially. Ask whether the probability of a report by a cut is fixed by causal independence of the unseen tail, exchange of two ordered blocks, and the response to the normalized remainder after silence through a half-weight block. Allow arbitrary shapes and phases. Look for counterexamples and quantitative versions.

* [Saunders, Proc. R. Soc. A](https://doi.org/10.1098/rspa.2003.1230), [Theorem 7](https://arxiv.org/pdf/quant-ph/0211138), derives squared weights with operational consistency and norm continuity. [Zhang, Phys. Rev. A 114, 042208 (2026)](https://doi.org/10.1103/mqy7-s2db), [preprint, abstract and Appendix D](https://arxiv.org/pdf/2603.06211), distinguishes additivity from other assumptions. Here ordinary additivity of exclusive times on a given record is a premise. Equivalence across preparations is separate. [20](../TemporalPaths/weights.md) already treated unchanged individual ports in at least three spatial channels. A temporal cut can depend on its entire past. We do not assume that the middle pulse keeps its probability when two neighbors are rearranged.
* [Gough, James, Nurdin and Combes, Phys. Rev. A 86, 043819](https://doi.org/10.1103/PhysRevA.86.043819), [source construction Eqs. (23)–(25), subsection F on the photon-counting filter](https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/3c385107-4943-44d0-863c-56dfa7821504/content#page=6). The residual norm integral and no-count filter are ordinary single-photon mechanics. They assume quantum probability. [Tumulka's absorbing boundary](https://arxiv.org/pdf/1601.03715), Eqs. (3)–(4), is a different physical model of an arrival record. [Khrennikov, Physica A](https://doi.org/10.1016/j.physa.2013.09.009), [Eqs. (3)–(4)](https://arxiv.org/pdf/1212.0756), studies stochastic field hitting times. Our control uses thresholds on accumulated deterministic incident weight.
* [Kawamura, Proc. Japan Acad.](https://doi.org/10.3792/pjaa.87.162), [Eq. (1), after de Rham](https://arxiv.org/pdf/1012.5535), and [Okamura, §1](https://arxiv.org/pdf/1205.3632), on self-similar distribution functions. Binary functional recursions and contraction uniqueness are prior. [Lack of memory characterization, 2003](https://www.journals.vu.lt/LMR/en/article/view/32566), abstract, concerns stability for lifetime laws using two incommensurate shifts. A single half restart is a more limited test. The geometric question here is what physical comparisons imply the needed recursion, what is lost without each comparison and how much error one can tolerate.
* Searches cover operational and symmetry arguments, time-resolved detection, multiplicative probabilities, classical thresholds, stability and later work on additivity and binary distributions. Some journal versions and older papers were available by abstracts or partial text. Use author numbering where possible. No priority claim for the probability law, recursion or state update.

## Frozen comparison

1. Standard ideal prediction for nonoverlapping bins with calibrated squared lengths is the length in each bin by the Born rule. Compare to one hidden threshold on cumulative weight with cumulative distribution $3x^2-2x^3$, a law that only obeys a half restart, and a law allowed to consult the future packet. Remove one condition at a time. Check if any assumptions are stronger than necessary. Attempt a uniform stability bound and a finite test for one target that avoids assuming a full continuum of ideal calibrations.
2. Primary comparison on ordered blocks of weights $A=1/3,H=1/2,Y=1/6$ and cyclic orders $AHY, HYA$. Use the same shapes and phases when exchanging blocks. The normalized Y matches the first A after silence on H. Record **all** bins with every launch. Compare the early A probability in the first order to twice the middle Y probability in the second. Test uniform common thinning at .90, a timing-dependent efficiency control and a miss interpreted incorrectly as silence. Hold out split .70, .25, .61 and complex waveforms. Include extremely narrow pulses and empty temporal gaps. Use $10^{-9}$ identity and $10^{-6}$ refined numerical tolerance. Compare independent integration or sampling, exact finite linear constraints and shape-changing controls. Keep feasible ranges on a finite grid even if the continuum result is unique.
3. One confirmatory contrast only, absolute observed A minus twice Y. Allow .010 aggregate adverse bias including intensity, relative efficiency, source impurity, timing errors and background. Reject the nominal zero if the absolute contrast exceeds .040. Require false rejection below .01 and miss below .05 for the specified smooth threshold at .90 common efficiency. Use 65,536 independent launches per order, a smaller 8,192 sample as exploratory, seeds 3121001–2 with 99% simultaneous count bands. No response fitting, division by the number of detections or exclusion of missing launches. This tests a marginal timing law. It cannot establish a physical collapse or a universal action scale.

## Search ledger

~~~text
n6435  Born rule derivation composition sequential measurement probability functional equation multiplicative binary splitting no click measurement single photon time bins
n6436  quantum arrival time distribution no detection past no click conditional remaining photon wave packet normalize detection probability temporal mode single photon filtering
n6437  Born rule from time consistency sequential measurements additivity multiplicative axioms survival functional equation derivation quantum probability Deutsch Wallace
n6438  deriving Born rule temporal probability no clicks negative result multiplicative disjoint time bins symmetric equiprobability coarse graining qubit binary
n6439  first passage detector threshold cumulative intensity time photon detection Born rule integrated amplitude stochastic threshold waveform competing risks detection
n6440  recursive branch weighting multiplicativity Born rule power law branching indifference frequency functional equation exponent Everett Gleason
n6441  sequential quantum decision trees branch probabilities probability Born rule functional equations complement product no signaling consistency
n6442  finite robust Born rule additive probabilities stability Gleason restricted measurements finite precision qubit axioms upper error bounds rational
n6443  Born rule derivation functional equation f(xy) f(x) f(y) sequential beam splitters multiplicativity equal amplitudes probability measurement
n6444  Born rule multiplicative function product probability amplitudes derivation cacuhy quantum binary branching no signaling f(xy) coarse graining Born Rule
n6445  single photon temporal mode no click conditional state future field normalized no count photon probability wavepacket Gough single photon filtering photon counting derivation
n6446  cumulative integral intensity random threshold single photon click model detection threshold accumulative process Born rule time first arrival photons
n6447  discrete choice sequential compound binary lotteries probability weighting multiplicative step function time consistency survival Luce rank dependent expected utility conditional law power
n6448  additive lifetime cumulative hazard lack memory quantitative stability characterization exponential distribution approximate memoryless property Cauchy
n6449  single photon absorption time distribution photon arrival time causal axioms ideal detector quantum survival conditional wave function normalization previous silence time of detection
n6450  branching probabilities Everett multiplicative Born rule symmetry equiprobability product proof quantum mechanics power law 2026
n6451  'Born rule' measurement 'multiplicativity' quantum probability functional equation composition symmetry Born derivation power exponent multiplication
n6452  'Born rule' probability 'f(xy)' beam splitter conditional probability multiplicativity equiprobability qubits
n6453  Gough James Nurdin single photon filtering probability counting normalized temporal field photon w(t) arxiv modulating filter
n6454  stability memoryless property lack of memory exponential approximate characterization probability function uniform bound Yanushkevichiene Azlarov Richards doubling
n6455  Born's rule 'dyadic' splitting two equiprobability splitting branch probability rational binary repeated measurement consistency Deutsch Born rule Everett
n6456  Bernoulli tent map de Rham functional equation dyadic conjugacy binary CDF functional equation stability contraction bounded probability error bound
n6457  single photon arrival time quantum counting probabilities temporal modes photon wave packet photodetection 'no click' normalized wavefunction truncation temporal time filter photodetection direct detection
n6458  photon no click conditional measurement time bin 'no click' normalized photon state after photodetection partial collapse null result quantum jump
n6459  de Rham equation lebesgue singular function binary distribution function functional equation 1/2 biased Bernoulli Kawamura derivative arxiv
n6460  Fractal interpolation stability de Rham functional equation approximate contraction uniform Ulam stability dyadic self similar maps fixed point
n6461  Gough James non Markovian embedding single photon wavepacket w(t) arxiv temporal mode photon counting 043819 emission (t)
n6462  Simon Saunders Derivation of the Born Rule from Operational Assumptions Theorem 7 publication DOI
n6463  temporal self similarity Born rule using one beam splitter repeated binary branching probability equal split 50/50 derive squared probabilities photon temporal bins 'Born' functional equation
n6464  Born rule temporal probabilities exchanging blocks causality swapping packets temporal modes invariance equal norm conditional restart first detector qubit beam splitter
n6465  derive Born rule from no signaling envariance sequential measurement conditional probability 'swapping' operational quantum optical proof state probability 2026
n6466  de Rham Lebesgue singular function Kawamura DOI derivative zero 2011 biased binary distribution quantum probability
n6467  Born rule derivation using causality swapping measurement time ordered independence equal superposition noncontextual probabilities temporal measurement paths 2025 2026
n6468  single photon generator temporal shape Gough James Nurdin Combes w(t) Eq 24 25 arxiv 1202 043819
n6469  Born rule quantum optics random threshold classical single photon temporal interference detection cumulative integrated random threshold detector efficiency first click
n6470  site:arxiv.org Zhang summing to uncertainty additivity deriving Born rule noncontextuality 2026 minimal assumptions probability
n6471  de Rham functional equation Lebesgue singular function distribution unequal splitting binary expansion subsequent paper Okamura 2016
n6472  "Born's formula" threshold detection Khrennikov 2013 DOI Born's statistical mechanics fields detection hitting times 1212.0756
n6473  single-photon packet Gough James Combes 2012 filtering 1203. photon counting (25) lambda w(t) 043819
~~~
