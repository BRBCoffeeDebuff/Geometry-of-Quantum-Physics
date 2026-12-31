# 37O · Can a time profile test the amount and the destination?

29 December 2026 UTC · [Source d29afc5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d29afc50b9ac88e68e2e706158433c07d1b20c6d) · [Single amount](symbol.md)

## Narrow claim to check

Consider an ordinary wave, split into independent, phase-matched copies of lower amplitude. Require equality in distribution between the direct nonnegative vector of reported actions and the sum of the vectors. No initial assumption of independence between ports of one device. Do measured blank probabilities for individual ports and the whole apparatus together with a pair of bounded total scores give both amounts and destinations? Can the test be stable with **one finite subdivision** instead of infinitely many? Compare with the one-step reference and the full optical assumptions.

## Originality check

* [37N §§1–2](symbol-proof.md) and [37M Eq. 3](harmonics-proof.md) give the compound law and the total score separately. 37M fixes a total on all optical inputs by using the optical representation and two split laws on an open set. 37N needs an exact symbol for its ruler argument. [Earlier spectral work](../ActionScale/spectrum-proof.md) already uses a compound law for frequency marks. The intended addition is an operational **joint** inference for ordinary waves with no premise of a particular quantum instrument, and a finite subdivision error budget.
* [Lindskog and McNeil, Common Poisson Shock Models, ASTIN Bulletin 33 (2003), Proposition 1, Corollaries 2 and 5, pp. 214–220](https://doi.org/10.1017/S0515036100013441) and [the full article, p. 12 of PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D777406B7DB0E450183F4F8476C00DB3/S0515036100013441a.pdf/div-class-title-common-poisson-shock-models-applications-to-insurance-and-credit-risk-modelling-div.pdf#page=12) already characterize independence by no shared hits. [Kallsen and Tankov, Eq. 4.1 and proof, J. Multivariate Analysis (2006)](https://doi.org/10.1016/j.jmva.2005.11.001) give the more general Lévy measure criterion (indexed passage, PDF host inaccessible). [Last and Penrose, Lectures on the Poisson Process, Theorems 5.6 and 5.8](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=55) give marking and thinning. The inference from exclusive positive shocks to independent Poisson streams is established mathematics.
* The finite comparison is related to [Le Cam, Pacific J. Math. 10 (1960), pp. 1181–1197](https://doi.org/10.2140/pjm.1960.10.1181) for rare Bernoulli events. Search included subsequent multivariate approximations and decompounding. Use an explicit coupling and give its own proof. [Coherent-state splitter example, Eqs. 26–27](https://arxiv.org/pdf/1406.7189#page=8) and [the existing anticorrelation review](../PhaseRouting/FollowUp/literature.md) give standard comparators. The latter uses heralded and gated records. Ordinary coherent light has different statistics. These sources do not establish the proposed joint meter calibration. Some results were available only as indexed summaries. No priority assertion.

## Decisions before calculation

1. Use the two-port 70/30 ordinary wave at strength one. Require calibrated total blank $e^{-1}$ and individual port blanks $e^{-.7},e^{-.3}$. Use the two bounded total scores of 37M, with one unit of **action** predetermined. Attempt to prove the joint ideal count law without assuming it. Identify the precise part selecting the weights. Test whether one strength and one waveform suffice. Compare with a scan of time origins and strengths, the six-harmonic clock of 37M, equal shares, dark ports and cross-talk.
2. Primary adversary sends 20% of its increments equally to both ports, decreasing the single-port probabilities equally, conserving each mean and every total. Sole primary record is silence in the second port. Midpoint decision, .002 combined adverse absolute bias per law, .01 one-sided risk. Retain invalid launches by intervals. Report full joint blanks, one and multiple counts and any coincidences. Compare a charge error that preserves blanks, a common-shock error, and a device that emulates independent counts on the tested pulse alone. Hold out 50/50 and strengths .25 and 3.
3. For one finite comparison use $M=2^j$ copies with $j=0,2,4,6,8,10,12$. Seek an error guarantee on the entire vector with a declared .2 tolerance on the sum of absolute discrepancies in action units. Avoid claiming total variation control of a continuous amount by its proximity to an atom. Account separately for finite subdivision, calibration, copy independence and statistical errors. Compare direct convolution or explicit Poisson summation against transforms and roots, with $10^{-9}$ tolerance on exact distribution identities. Keep disappointing bounds.


## Search ledger

~~~text
n9276  multivariate Poisson distribution independence zero probability infinitely divisible marginals void events nonnegative jumps common shock compound Poisson characterization
n9277  multivariate infinitely divisible association void probabilities independence compound Poisson point process common jumps multivariate Levy support axes
n9278  photocounting coherent optical fields independence detectors joint no click distribution multiport Poisson statistics void probability anticorrelation
n9279  probability generating functional generating measure zero counts quantum optics coherent beamsplitter independence detection anticorrelation photon conditional Poisson
n9280  marked Poisson process nonnegative increments concentration Laplace transform variance jump size detection detector statistics
n9281  multivariate infinitely divisible random vector independent coordinates Levy measure concentrated axes compound Poisson theorem Sato
n9282  zero probabilities independence compound Poisson common shocks Marshall Olkin shock no events marginal multivariate Poisson simultaneous jumps auto correlation
n9283  site:arxiv.org poisson process marking theorem independent thinning Last Penrose marking theorem multinomial
n9284  site:arxiv.org Grangier Roger Aspect photon anticorrelation beam splitter no click coherent state independent photocount probabilities
n9285  site:arxiv.org Poissonian independent counts coherent state conditional single photon multiport output multinomial photoelectric events statistics
n9286  site:arxiv.org nonnegative infinitely divisible random vector independence Levy measure axes Poisson shocks simultaneous jumps orthant
n9287  Esmaeili Klüppelberg common jumps bivariate compound poisson process common shocks intensity lambda equality equation likelihood marginals
n9288  Kallsen Tankov theorem independent components Levy processes support axes Levy measure Theorem 4.1
n9289  Last Penrose marking theorem 5.6 restriction theorem 5.2 Poisson process book pdf
n9290  site:arxiv.org vacuum coherent state splitter 'no-click' joint probability Poisson photocounts anticorrelation classical light independence P00
n9291  Levy measure Laplace Bernstein function from two Laplace values extremal pure jump rigidity optical energy step
n9292  Poisson common shock model marginal zero and joint zero void probabilities zero inflation independence log ratio independent components
n9293  Poisson approximation law of small numbers multivariate compound Bernoulli random vectors sparse arrays couplings total variation Le Cam theorem
n9294  site:arxiv.org multivariate Le Cam law of small numbers marked Poisson approximation vector generalized multinomial distribution bounds total variation 2024
n9295  optical beam splitter no-click logarithm ratio compound Poisson common shocks controlled splitting score stability photon detector subdivision independence
n9296  finite divisibility Poisson approximation Wasserstein nonnegative jump concentration detector decompounding Laplace moments
~~~
