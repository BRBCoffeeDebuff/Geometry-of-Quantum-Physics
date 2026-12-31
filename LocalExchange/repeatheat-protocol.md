# 67S · Can repeated heating test every finite reserve at any positive absorption?

31 December 2026 UTC · [Source 67ba1dcd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/67ba1dcddc4c749bebc7f529c488e12d45ed2119) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior art

Fix a local reserve $K<\infty$ per receiver, a positive lower heat credit $h$ per fully absorbed photon and a positive absorption probability. Increase the number of modes and the number of launches in each block. Randomize the physical mixer independently after every wave is committed. Compare the largest **cumulative** lower heat at one receiver minus its possible starting reserve to the block's total audited energy. Can the photon probability of crossing a threshold approach one while the maximum wave probability approaches zero? The apparatus may grow with the specified reserve. No assumption that a single fixed apparatus handles unbounded reserves.

* [Camarri, Theorem 1 and §3.3(i)](https://statistics.berkeley.edu/sites/default/files/tech-reports/524_0.pdf#page=3), [report 524 and publication details](https://statistics.berkeley.edu/tech-reports/524), Random Structures & Algorithms 15 (1999), 176–195, treats the first repeated cell of a given multiplicity under random sampling. [Arkhipov and Kuperberg, Theorems 3 and 5](https://arxiv.org/pdf/1106.0849#page=2), preprint, treats bosonic occupancy with a common state and a related mixture of classical samples. Count different launches with fresh mixers here. The repeated destination is ordinary independent occupancy, without interference between launches.
* [67P and its prior work](brightest-protocol.md) include the uniform simplex maximum and state-independent concentration. In particular [Srivastava et al., Eq. (5)](https://arxiv.org/pdf/1205.0698#page=3), [EPL](https://doi.org/10.1209/0295-5075/101/10003), give the distribution of that maximum. [67D](paidpairs.md) and [67H](equalfeed.md) treat repeated funding for fixed input patterns. [67R](quartermix.md) leaves open the full-reserve case. The specific gap concerns a block ratio with an arbitrary adaptive wave, unknown intensities, local storage, unresolved modes and unobserved destinations of losses bounded through the audit. Search by occupancy, photon counting, optical interference, calibration and memory. No priority claim from indexed and accessible literature.

## Before derivation or runs

Begin with independent uniform complex bases in $d$ modes on every launch. Seek a finite probability bound valid for every positive semidefinite normalized input covariance and every finite initial fill. Compare the ideal asymptote with a finite example. For the finite test use $K=1$, $d=2048$, 96 launches per block, a certified upper energy audit $U$ and cumulative lower heat $H_i$ at each lamp. Record success if $\max_i H_i>1+.009\,U$. Include every gate. No conditioning on which receiver wins or how much energy arrived. Unresolved accounting makes a block a failure for evidence. Reject at 10 or more successful blocks in 64. Require false probability below .001 and photon miss below .05 before calibration risk.

One independent photon per gate for the main benchmark. At uniform .50 absorption credit at least .96 at the correct receiver, bounded total audit up to 100. Compare independent ideal observations, .25 absorption, .001 each vacuum and pairs, and calorimetry failure. Test $K=0,1,2,3$ with the latter two held out for scaling. Require a finite constructive mode count or an explicit sufficient inequality, and state when the resource requirements defeat the purpose. Check occupancy by two methods, analytic pure-state tails and mixed inputs separately. Include a setting leak, arbitrary bursts, a hidden larger reserve and an unobserved exit. Exact agreement $10^{-9}$ where comparable, five standard errors for sampled probabilities, seed 67019. Distinguish a proof for every fixed reserve from a useful laboratory design.

## Search log

~~~text
site:arxiv.org birthday problem multiple collisions classical balls bins first triple r-fold Poisson approximation distribution repeat occupancy distinct boxes
site:arxiv.org occupancy problem r-collisions birthday matches uniform balls Poisson convergence multiple coincidences generalized birthday problem exact probabilities
site:arxiv.org bosonic birthday paradox photon collisions optical indistinguishable photons Haar random interferometer repeated measurements nonclassicality classical energy inputs witnesses
site:arxiv.org repeated single photons collision probability single photon nonclassicality energy conservation classical wave model arbitrary detector memory efficiency finite storage Haar optical random mixer
site:arxiv.org optical test classicality minimum energy classical waves detectors finite memory single-photon interference arbitrary loss many settings energy delivery multiport detectors calorimeter
site:arxiv.org compare maximum occupancy multiple classical photons versus quantum particles time bins detector response collision witness arbitrarily small efficiency
site:arxiv.org measurement incompatibility steering inequalities random measurements harmonic number hidden classical state high dimension detection inefficiency arbitrary low efficiency single photon
site:arxiv.org k fold birthday "first" k collision multiple birthdays Camarri limit distribution uniform balls probabilities k-tuple repeat
site:arxiv.org "birthday problem" first k-fold collision waiting time urn Weibull occupancy "Camarri" probability
site:arxiv.org "repeat" k-th arrival birthday problem birthday matching not necessarily uniform birthday Camarri Pitman
"asymptotics for k-fold repeats" birthday Camarri 1999 DOI first k-fold uniform limiting distribution
site:arxiv.org photon bunching "birthday" distinction independent trials Boson sampling multiport photon detectors threshold many modes loss 2026
site:arxiv.org largest overlap tail Haar random vector mixed state numerical shadow subentropy distribution diagonal element size maximum bound concentration purity state
site:arxiv.org high order projective designs approximate Haar maximum probability anticoncentration polynomial passives measurement photonics random Clifford coherent intensity moments quantum
site:arxiv.org classical light random basis interference many detectors peak to average ratio specklemaximum power tail Haar wave energy port probability threshold hidden variables
site:arxiv.org fixed finite memory detector models accumulated light single photons thresholds calibration collision waiting time beamsplitter random unitary hidden variables
site:arxiv.org maximum bin load probabilities uniformly thinning correlated locations repetitions birthday probability nonuniform lower bound Schur convexity occupancy no k equal
~~~
