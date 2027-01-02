# 64X · How many dates can a detector tell apart while reporting energy?

31 December 2026 UTC · [Source ef78946b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ef78946bdee6abd5ce04c7d9f1aab358e8a48cf8) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest results

Dispense with the [64W](paymentclock.md) demand that a time marginal translate on the whole real line. Choose one of $n$ known delays uniformly. A common quadratic apparatus reports a diagonal energy label and a date guess. Test if $k$ possible frequencies per label restrict the success probability to $k/n$, and how a calibrated frequency error weakens this. Allow the final decision to use the label. No postselection.

* [Yang, Chiribella and Hayashi, proof of Eq. (2)](https://arxiv.org/pdf/1703.05876#page=2), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2017.0773), use exactly the $D/n$ success ceiling for a clock on a $D$ dimensional space. [Coles et al., Fig. 1](https://arxiv.org/pdf/1805.07772#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.122.100401), and [Bertoni et al., Theorems II.2 and II.4](https://arxiv.org/pdf/2001.00799#page=3), [NJP](https://doi.org/10.1088/1367-2630/ab9ee5), formulate entropic energy and time games. We require a fixed joint record on one pulse and use its calibrated conditional spectrum.
* The comparison uses the usual dilation of jointly measurable observables, compare [continuous examples in §5](https://arxiv.org/pdf/2208.13588), [J. Phys. A](https://doi.org/10.1088/1751-8121/acc21c). Angular probability bounds by projection and the triangle inequality are established, compare [pp. 5–6](https://arxiv.org/pdf/1406.3537#page=6), [PRA](https://doi.org/10.1103/PhysRevA.90.052114). [Eldar and Forney, Theorem 3](https://arxiv.org/pdf/quant-ph/0005132#page=25), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/18.915636), give the square-root measurement. No optimality of that decoder is assumed.
* The application is to dimension **conditional on a receiver reading** on a continuum, including approximation by a list of possible frequencies. Search included communication, clocks, conditioning, later discrimination work and [61U](capacity.md). No claim of priority from partial access.

## Comparison

Use one excitation with flat action spectrum on $[1,2]$ in angular units and delays $2\pi j$ for $j=0,\ldots,7$. Without the energy readout these waves are orthogonal and a mode analyzer guesses perfectly. Require a 64-bin uniform energy label corresponding to frequency in calibrated units. Use a square-root measurement after the bin filter, with analytic conditional overlaps and independent propagation on successively refined spectra. Require agreement in success within $10^{-5}$. Compare an independent date draw from an ideal matched analyzer and a separately sampled spectrum. Include other bin counts and a multiple-action control. For a single registered comparison, 20,000 independent launches, seed 64024, charge invalid trials as failures, reject for success more than .05 above the derived ceiling with total adverse bias .01.

## Search log

~~~text
site:arxiv.org discrimination uniformly spaced delays dimension bound guessing probabilities finite clock bandwidth Holevo time encoding symmetric phase shift quantum states time of arrival
site:arxiv.org "dimension" "guessing probability" quantum message encode d/m success optimal clock time estimation memory bound
site:arxiv.org "clock" one-shot timing accuracy dimension success probability quantum stopwatch time translations lower bound confidence intervals Chiribella
site:arxiv.org states with energy side information sample time guesses distinguishing time states energy reference measurement covariance min entropy energy time uncertainty
site:arxiv.org energy time uncertainty entropic discrete times energy measurement quantum memory Coles time ensemble arbitrary delays "guessing" quantum Fisher
site:arxiv.org finite dimensional clock distinguishability t delay discrimination marginal bandwidth concentration Landau Pollak guessing probability 2026
site:arxiv.org optimal discrimination given compatible observable "joint measurability" discrimination post measurement information Naimark dilation least disturbing channel conditional states energy
site:arxiv.org quantum measurements least disturbing channel maximal POVM compatible measurement Naimark Heinosaari implementation universal measurement
site:arxiv.org "quantum guessing" state discrimination dimensions success trace d/N uniformly probabilities subspace 2026
site:arxiv.org guessing clock time discrimination energy statistics conditioning posterior uncertainty clock "min-entropy" complementarity measures 2026
site:arxiv.org finite memory clock "inaccuracy" time states success dimension Yang Chiribella lower bounds average
site:arxiv.org success probability distinguish orbit states unitary operator quantum time measurement discrete uniform index quantum clock Schur projector cyclic covariant
site:arxiv.org geometric uncertainty bounds fidelity triangle inequality quantum speed limit Landau Pollak generalized POVM sine probabilities triangle upper bounds
site:arxiv.org measurement state discrimination timing coarse-grained energy entropy approximate subspace dimension bound guess probability strong converse
site:arxiv.org square root measurement pure state ensembles gram optimal minimum error discrimination pure states bounds trace norm Barnum Knill Montanaro 2026
"On quantum detection and the square-root measurement" IEEE DOI
~~~
