# 26O · How soon could a continuous monitor decide?

28 December 2026 UTC · Source [d1cef5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d1cef5b499b0876b9fe38fdf83c06bbeca290acf) · [Storage and reversal](choice.md) · [Earlier pointer](../TemporalPaths/record.md)

**Small claim for screening.** Keep one excitation in two paths and monitor their occupations without exchanging them. Suppose the inferred path probability moves continuously. After every earlier record, the unread future interaction on any interval retains at least a specified fraction of the off-diagonal amplitude for a fresh input. Does that bound the *whole distribution* of times to reach prescribed confidence, and the performance of any binary decision based on the record? Compare with a bound known only for the unread experiment from launch. Locate the assumption that supplies one outcome. Keep a random singular coupling and its restart experiment as a separate hypothesis for the next checkpoint.

## Literature before calculation

* [Kryukov, Foundations of Physics, Eq. 2.45](https://arxiv.org/pdf/0704.1934) relates transition probability to angular distance and proposes a random perturbation of state geometry. A relation between distance and transition probability by itself gives no time law. [Adler, Brody, Brun and Hughston, J. Phys. A, abstract and §III](https://arxiv.org/pdf/quant-ph/0107153) develop martingale reduction. [Bauer, Benoist and Bernard, Ann. Henri Poincaré](https://doi.org/10.1007/s00023-012-0204-x), [§§3–6, Eq. 23](https://arxiv.org/pdf/1206.6045) treat repeated quantum nondemolition measurements, Bayesian updates and their continuous limit. These are prior. A martingale is a process whose present value is its expected future value given everything seen so far.
* [Wiseman and Diósi, Chem. Phys., Eq. 4.6 and following constraints](https://arxiv.org/pdf/quant-ph/0012016) parameterize diffusive conditional trajectories. [Szigeti et al., PRL 113, 020407 (2014), Eqs. 2–5](https://arxiv.org/pdf/1401.4493) give monitoring with no knowledge and reversible random phases. [Korotkov, PRB 63, 115403 (2001), Eqs. 17–18](https://arxiv.org/pdf/cond-mat/0008461) compares information and decoherence for a qubit detector. [Clerk, Girvin and Stone, PRB 67, 165324 (2003), Eq. 12](https://arxiv.org/pdf/cond-mat/0211001) bound measurement rate by dephasing rate under weak coupling and linear response. Do not claim a new measurement efficiency principle.
* [Wiseman and Ralph, New J. Phys. 8, 90 (2006), Eqs. 13–16](https://arxiv.org/pdf/quant-ph/0603062) give the exact mean passage time of the diagonal qubit diffusion. [Wiseman and Bouten, Quantum Inf. Process. 7 (2008), Theorem 2 and the verification following it](https://arxiv.org/pdf/0707.3001) optimize mean time to a purity target with basis feedback. [Franquet et al., preprint, §D on p. 6, Fig. 4](https://arxiv.org/pdf/1808.00836) directly simulate threshold decision times and fit their density. [Kewming et al., PRA 109, L050202 (2024)](https://arxiv.org/abs/2308.07810) study passage of measurement currents. [Liu et al., preprint 2607.09118, Eq. 3 and supplemental S12](https://arxiv.org/pdf/2607.09118) study the long-time probability of impurity above threshold and optimal moments under record loss. Current at an instant, impurity at a deadline, and first exit from a confidence band are separate events.
* [Gasbarri et al., Quantum 8, 1289 (2024), Theorem 1](https://arxiv.org/pdf/2307.14954) study sequential likelihood tests. [Shepp, Wolf, Wyner and Ziv, IEEE Trans. Inf. Theory (1969), Eq. 2](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Binary-communication.pdf) bound binary error with feedback and a peak energy constraint on a white Gaussian channel. The likelihood and Brownian calculations, the martingale time-change theorem of Dambis, Dubins and Schwarz, and spectral expansion of the heat equation are standard. The proposed bridge is from a conditional quantum coherence guarantee to a comparison with Gaussian evidence for **any continuous** nondemolition posterior, without assuming an output current model.
* [Brody and Hughston, J. Math. Phys. (2005), Eq. 2](https://arxiv.org/pdf/quant-ph/0503231) explicitly compress infinite evidence into a finite time. [Brody et al., J. Phys. A (2006), Eqs. 5–6 and §§VIII–IX](https://arxiv.org/pdf/quant-ph/0511046) consider time-dependent coupling including singular schedules. [Lonigro and Chruściński, J. Phys. A (2022), Cor. 2.1 and §2.3](https://arxiv.org/pdf/2202.11056) already show why even an exact dephasing semigroup need not imply quantum regression. A finite-time assertion needs careful qualification.

Followed predecessors and subsequent work through named references, matching formulas, detector engineering, sequential inference, classical communication, feedback control and later preprints. Some secondary references were visible only as abstracts or indexed text. No exact priority claim. The proof will keep familiar results even when only their assembly and the operational assumptions are at issue.

## Frozen comparison

1. The noise-free reference is a controlled rotation of independent two-state probes with the paths fixed. Observe the informative quadrature, its complementary phase quadrature, or leave all probes unread. Compare to a fixed classical sign in additive white noise with the same independent path preparations. Standard quantum theory uses the squared norm of each record branch. Show what happens if one keeps the update but supplies fair noise instead. Test a fair random walk in the geodesic angle as another alternative. Compare rate conventions using **amplitude** dephasing $\exp(-\Gamma t)$. The laboratory angular frequency, the sweep duration in Note 12 and $\Gamma$ are independent.
2. Seek a stochastic lower bound, including all runs which never decide, and a test that does not require seeing a posterior. Check a discontinuous projective jump with the same dephasing and an efficiency-zero record. Check the distinction between reaching confidence and eventual agreement. A finite stopping time with no possibility of error under a finite conditional rate would defeat the continuous bound.
3. Use dimensionless $t$ in units of $1/\Gamma$ for the code. Primary prior $p=0.75$, error target $\epsilon=0.1$, horizon 0.5. Hold out $(0.5,0.01,1)$ and $(0.7,0.05,0.2)$. Check first-passage results by a killed diffusion expansion and a discrete quantum probe chain computed from matrix exponentials. Scan 8, 16, 32, 64, 128 steps per half-width in the half log odds. Report lattice overshoot separately, including the time grid. Demand agreement on aligned limiting probabilities and mean within 0.001 at finest grid, and analytic normalization within $10^{-10}$. Check explicit probe evolution against branch densities and absorption probabilities. Use a separate simulation of 80,000 launches on the primary 32-grid with NumPy seed 261500. Keep incomplete runs and feedback-free rates separate. Do not fit or retune.
4. On separately calibrated definite inputs, compare a predeclared output bit at fixed time on all launches. For an illustrative rejection test use dimensionless upper time bound 0.5, bias at most 0.002 per rate and joint 99% Hoeffding intervals on the two observed frequencies. Report trials needed for an excess of 0.05. Use a single strong binary probe as a broken continuity control at the same total unread dephasing. This challenges a continuous monitor implementation under its assumptions, with no proposed difference from general quantum mechanics.

## Search log

28 December 2026 UTC. Web except scholarly m1778–81, m1797–99, m1815–17, m1833–35, m1846–48 and m1861–63. Also covers the initial screen for the scheduled-rate control in 26P. Empty hits retained.

~~~text
m1764  site:arxiv.org continuous quantum measurement two state collapse first passage time discrimination confidence threshold likelihood ratio mean hitting time Jacobs Jordan qubit measurement
m1765  site:arxiv.org continuous measurement quantum trajectories first passage time qubit sigma z collapse mean distribution confidence threshold stopping time state discrimination
m1766  site:arxiv.org "collapse time" "martingale" weak measurement qubit QND Born probabilities Girsanov Brownian geometric stochastic reduction Hughston Brody
m1767  site:arxiv.org continuous stochastic Schrodinger qubit dephasing measurement physical probability measure likelihood change Girsanov weak measurements drift Born rule martingales quantum state reduction
m1768  site:arxiv.org repeated QND measurements continuous time limit Bauer Bernard quantum state reduction martingale information Bayesian filtering
m1769  site:arxiv.org continuous measurement qubit population Brownian motion log likelihood coordinate Born rule stochastic process Gambler ruin martingale hitting time mean
m1770  site:arxiv.org geometric collapse Born rule Brownian motion Fubini Study isotropic random walk state simplex dynamics stochastic Schroedinger
m1771  site:arxiv.org geometric derivation Born rule quantum measurement geodesic Brownian motion Fubini Study metric Kryukov state space boundary hitting
m1772  site:arxiv.org no signaling continuous collapse qubit diffusion covariance unbiased martingale stochastic Born rule density matrix Lindblad dephasing measurement drift
m1773  site:arxiv.org "finite-time" stochastic collapse "Born" measurement continuous trajectories finite time Born rule hitting quantum state variance boundary
m1774  site:arxiv.org no-knowledge quantum feedback homodyne dephasing continuous measurements environmental unraveling same master equation Born state collapse weak measurement
m1775  site:arxiv.org quantum trajectories continuous measurement information gain dephasing rate coherence path detector likelihood ratios feedback measurement threshold qubit measurement time
m1776  site:arxiv.org continuous qubit measurement hidden Markov dephasing Bhattacharyya fidelity relation noise homodyne efficiency rate overlap
m1777  site:arxiv.org "quantum measurement" "sequential probability ratio test" qubit homodyne Wald sequential analysis continuous quantum detection nondemolition
m1778  stochastic quantum trajectories measurement collapse first exit times posterior log odds QND continuous qubits sequential discrimination
m1779  Born rule gambler ruin diffusion projective geometry isotropic stochastic evolution qubit continuous measurement
m1780  continuous stochastic state reduction no signalling hitting time dephasing measurement threshold probability
m1781  unravelling quantum trajectories different measurements same decoherence QND detector information erasure collapse
m1782  site:arxiv.org "quantum limit" "measurement time" "dephasing" qubit continuous detector information efficiency Korotkov trajectory weak measurement detector output quantum noise
m1783  site:arxiv.org first passage stopped qubit homodyne "log likelihood" information sequential Wald decision time dephasing measurement quantum limited qubit detector threshold
m1784  site:arxiv.org "continuous measurement" "collapse time" distribution hitting time qubit Fokker Planck conditional confidence waiting time Korotkov Bayesian detectors qubit readout
m1785  site:arxiv.org qubit "first passage" continuous measurement feedback rapid state purification mean hitting time Wiseman Ralph commuting dephasing log tanh
m1786  site:arxiv.org "first passage" continuous measurement measurement time Bayesian probability log likelihood ratio integrated readout QND stopping time hitting
m1787  site:arxiv.org sequential hypothesis tests continuous quantum measurement homodyne likelihood Brownian drift stochastic master equation bosonic sequential decision time exact log density
m1788  site:arxiv.org "dephasing" "quantum efficiency" signal purity trajectory unraveling fastest noisy information time change classical-quantum measurement
m1789  site:arxiv.org "finite time" "collapse" stochastic pure state diffusion asymptotic continuous measurement Brownian bridge divergence collapse time variance Brody Hughston
m1790  site:arxiv.org "quantum state reduction" "martingale" Gisin finite time solution continuous collapse measurement positivity collapse statistics
m1791  site:arxiv.org "Girsanov" "Born" stochastic Schrödinger no signalling diffusive unraveling quantum trajectory measurement physical measure norm squared Gisin Pearle
m1792  site:arxiv.org "no-knowledge" measurement fluorescence homodyne dephasing strategies Szigeti no information unitary unraveling
m1793  site:arxiv.org "quantum trajectories" diffusive unravelings gauge freedom Wiseman Diósi Markovian equation measurement diffusive trajectories conditional state evolution purity
m1794  site:arxiv.org diffusive unravelling upper bound measurement speed deterministic initial no feedback measurement qubit Lindblad collapse survival first passage time
m1795  "first-passage" "qubit" "measurement" fastest discrimination quantum non-demolition confidence collapse time bound dephasing information rate continuous diffusion
m1796  "continuous quantum measurement" fastest measurement collapse boundary diffusion finite dephasing first exit time change universal bound drift posterior quantum trajectories
m1797  sequential control of dephasing measurement speed upper bound diffusion qubit rapid purification collapse signal thresholds
m1798  quantum Bayesian measurement collapse record speed limit Bhattacharyya coefficient dephasing decision qubit first passage
m1799  continuous Bayesian measurements posterior threshold diffusion information rate first exit time change bounded signal information filtering martingale Dambis
m1800  "Finite-time stochastic reduction models" random collapse time gamma stochastic horizon mixtures Brody Hughston dephasing finite collapse rate
m1801  site:arxiv.org finite time collapse random reduction time distributed deadline Brownian bridge Brody Hughston dephasing exponential averaged density matrix semigroup
m1802  site:arxiv.org finite time collapse "random time" stochastic Schrödinger equation diffusion "Born" time change dynamical reduction finite-time dephasing
m1803  site:arxiv.org "finite-time collapse" "Lindblad" dephasing stochastic pure state continuous collapse time random time distribution rate
m1804  site:arxiv.org non-Markovian trajectories with same Lindblad semigroup non-Markov continuous stochastic collapse noise dephasing conditional decoherence semigroup memory reset test
m1805  site:arxiv.org quantum non-Markovianity "semigroup" interventions process tensor dephasing memory hidden classical noise mixture non-Markovian processes time homogeneous Lindblad equation
m1806  site:arxiv.org "exponential" "dephasing" echo Markovian semigroup cannot tell intervention memory frequency random static
m1807  site:arxiv.org "gamma" random deadline finite reduction time Brownian bridges reduction quantum collapse posterior time-dependent singular coupling
m1808  "finite time" "reduction" "martingale" quantum stochastic state random collapse time exponential master equation mixture semigroup random rate models diffusive stochastic measurement
m1809  "finite-time" "collapse models" "dephasing" Brownian bridge state vector stochastic Schroedinger random duration feedback gamma distribution
m1810  site:arxiv.org Williamson transform "exponential" survival uniform mixture Gamma 2 distribution convex survival function triangular function
m1811  "exponential" "mixture of uniform distributions" gamma length-biased distribution convex survival scale mixtures uniform Williamson
m1812  "quantum trajectories" exponential decoherence rate paths finite time collapse measurement random clock observed same master equation nonmarkovian
m1813  site:arxiv.org "finite-time" quantum state reduction finite decay limiting time decoherence measurement nonstandard quantum jumps finite-time diffusions continuous Lindblad conditional distribution
m1814  site:arxiv.org distribution of spontaneous collapse waiting time finite time measurements physical collapse models stochastic equations 2025 2026
m1815  finite collapse random measurement time continuous stochastic wave function semigroup intervention memory operation exponential dephasing
m1816  Brownian bridge random pinned time finite collapse models stochastic filtering random endpoint quantum measurements
m1817  dephasing memory semigroup operational Markov break and reprepare experiment pure dephasing echo collision causal break
m1818  site:arxiv.org qubit measurement average time "purification" Ralph Wiseman "first-passage" commuting standard measurement rapid purification consider
m1819  site:arxiv.org first passage "quantum trajectories" mean measurement time "hitting time" nondemolition measurement qubit partial collapse threshold multiple detector measurement stochastic quantum trajectories
m1820  site:arxiv.org "quantum efficiency" "measurement-induced dephasing" qubit rate distinguishability continuous measurement readout Korotkov Bayesian detector output quantum ideal Caves Clerk
m1821  site:arxiv.org dephasing qubit "measurement rate" inequality detector records overlap Bhattacharyya arbitrary measurement information integrated dephasing weak measurements Korotkov
m1822  site:arxiv.org "information-disturbance" "continuous measurement" dephasing quantum speed limits measurement time continuous stochastic conditional dynamics trajectory information variance bound measurement
m1823  site:arxiv.org "first passage" geometric Brownian motion hitting time likelihood posterior drift filtering "Wald" rectangle absorbing barriers Sprt
m1824  site:arxiv.org "finite time" spontaneous state collapse Brownian bridge random time wave function reduction white noise coupling Brody Hughston stochastic collapse models 2026
m1825  site:arxiv.org "random" "finite-time" collapse non Markov quantum master equation stochastic dynamical reduction Pearle Brownian bridges general time-distributed wave function collapse physical random clock
m1826  site:arxiv.org "Hidden" "Markov" semigroup memory dephasing process tensor operational quantum process restarting interventions Markovian exponential dephasing
m1827  site:arxiv.org process tensor no initial correlations non-markovian phenomena undetectable single time semigroup causally broken instrument dephasing "semigroup"
m1828  site:arxiv.org discrete continuous unraveling exponential dephasing same Lindblad but non-Markovian trajectories memory random classical noise restart intervention
m1829  site:arxiv.org quantum trajectories "time change" martingale state collapse measurement law dephasing fastest continuous path "collapse time" theorem
m1830  site:arxiv.org dephasing quantum speed measurement time quantum non-demolition integrated efficiency measurement rate continuous qubit stochastic path Fokker Planck entropy rate diffusive
m1831  site:arxiv.org "Williamson" transform gamma exponential Archimedean copulas completely monotone Williamson d-transform exponential generator Erlang
m1832  site:arxiv.org "time-change" posterior martingale volatility binary hypothesis information rate optimal dynamic experiments stopping likelihood ratio Brownian
m1833  continuous time Bayesian sequential sampling maximum information rate posterior probability volatility random time change evidence accumulation optimal stopping binary drift
m1834  time change martingale approach optimal purification continuous monitoring controlled basis first hitting distribution quantum measurement
m1835  quantum continuous stochastic measurement optimal discrimination qubit hitting time distribution speed limit dephasing Markovian measurement unravelling
m1836  Wiseman Bouten hitting time optimal control purification qubit proof Ralph Jacobs site:arxiv.org
m1837  "Reconsidering rapid qubit purification by feedback" Wiseman Ralph hitting time arxiv
m1838  "first passage" time sequential qubit "threshold" decision distribution weak linear measurement Nazarov exact analytic DOI 1808.00836
m1839  "Bound" mean measurement time diffusive unravellings self-adjoint qubit purification fixed dephasing optimal homodyne no feedback limit optimal filtering first crossing
m1840  site:arxiv.org dephasing "Hellinger" efficient continuous monitoring bound rate "Bhattacharyya" quantum detector information dephasing overlap statistical distance dark counts
m1841  site:arxiv.org "Bhattacharyya" "dephasing rate" detector quantum limited efficiency measurement dephasing inequality no assumptions QND
m1842  site:arxiv.org posterior "time change" "martingale" "experiment" maximal instantaneous informativeness binary optimal information design diffusion log likelihood process sequential sampling
m1843  site:arxiv.org exact solution first passage time double barrier likelihood drift diffusion posterior thresholds gambler ruin uncertainty trigger continuous monitoring qubit
m1844  site:arxiv.org Lindblad semigroup observed non-Markovian processes hidden non-Markovianity beyond dynamical maps multi-time measurement causal breaks Milz Pollock intervention
m1845  site:arxiv.org "operational" "semigroup" dephasing interventions memory quantum regression Lorentzian distribution time homogeneous non-markovian dephasing static noise dynamical maps
m1846  quantum continuous measurement bound speed qubit hitting time Wiseman Ralph optimal first passage time quantum trajectories efficiency varying rate
m1847  collapse time distribution exact diffusion continuous quantum nondemolition measurement dephasing confidence intervals quantum speed limit continuous monitoring speed
m1848  probability martingales QND filtering Hellinger process time change Bayesian continuous trajectories adaptive measurement diffusion differences quantum dephasing constraints
m1849  site:arxiv.org "Gaussian" "Blackwell" experiment Brownian likelihood continuous martingale bound posterior instantaneous signal rate time change ROC discrimination binary controlled sensing
m1850  site:arxiv.org "time change" "Blackwell" "Brownian" informativeness experiments posterior variance diffusion adaptive continuous time Gaussian signal sequential probability
m1851  "Blackwell" "time-change" bounded volatility posterior continuous time experiment dynamic information binary diffusion maximal precision sequential decision time
m1852  site:arxiv.org binary controlled sensors signal Brownian filtering nonlinear adaptive design fixed peak energy bound error probability feedback antipodal transmission Gaussian channel peak power binary hypothesis detection
m1853  optimal antipodal binary signals energy constraint white Gaussian noise feedback Shepp Kailath Dvoretsky martingale ROC error probability
m1854  site:arxiv.org qubit continuous QND measurement maximum fidelity bound signal to noise ratio homodyne measurement rate error erf measurement induced dephasing
m1855  site:arxiv.org "measurement-induced dephasing" "error function" qubit state discrimination quantum limited measurement single shot fidelity SNR record threshold
m1856  site:arxiv.org continuous measurement qubit trajectory distinguishing measurement record classical fidelity integrated dephasing bound threshold feedback discrimination visibility receiver operating characteristic
m1857  site:arxiv.org Brownian motion hypothesis testing log likelihood ratio quadratic variation bounded time change asymptotic testing error probability Le Cam sharp bound
m1858  "classical" "quantum measurement efficiency" information dephasing discrimination qubit SNR "erf" homodyne measurement fidelity limits trajectory feedback
m1859  site:arxiv.org receiver operating characteristic best qubit readout fidelity erasure inconclusive threshold total dephasing continuous measurement time comparison detectors QND Helstrom
m1860  site:arxiv.org "first hitting time" posterior martingale volatility comparison bounded quadratic variation Gaussian binary evidence accumulation
m1861  optimal signaling binary signals white gaussian channel feedback peak energy constraint martingale Shepp Duncan Kadota Kailath antithetic signaling
m1862  controlled Bayesian experiments time-change posteriors diffusion binary optimal stopping first passage bound comparison Blackwell sequential testing
m1863  quantum non-demolition continuous measurement ROC information gain tradeoff dephasing time homodyne stochastic monitoring first passage
~~~
