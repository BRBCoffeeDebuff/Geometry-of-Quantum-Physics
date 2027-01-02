# 90O · Can the same mean heat come in different amounts?

2 January 2027 UTC · [Source 98d10e6d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/98d10e6d2a77769e09e464db73aae17145a19b8e) · [Plan](../RESEARCH_PLAN.md)

## What does the recovery equation actually fix?

Compare a continuously filled layer with a finite number of sites with all-or-none capture. Give both exactly the same short incident pulses and the same recovery statistics. Test pathwise energy conservation and distinguish a mean heat history from individual releases. Determine the **extra variance** of total absorbed energy from the mean for the given pulse train and a replay with twice the energy. Use no click threshold for this test.

* [Bogachev, Gnedin and Yakubovich, §2.2, Eqs. (2.12)–(2.13)](https://arxiv.org/pdf/math/0609498#page=10) already give $V(t)=\Phi(2t)-\Phi(t)$ for independent Poisson occupancy. This is the conditional identity in the proposed calculation. It is not new. [Rosenbaum et al., PLoS Comput. Biol. (2012), Fig. 1 and Results](https://doi.org/10.1371/journal.pcbi.1002557) describe the distinction between deterministic mean and stochastic depletion and replenishment in another setting. [Moya and Rosado, manuscript Eqs. (1)–(3)](https://arxiv.org/pdf/2401.06581#page=2) model the gain and recovery of actual biased photomultiplier pixels. Their gain draws on electrical energy. We compare ideal passive energy stores and must not identify that gain with incident photon energy.
* [90N](resetcuts-protocol.md) supplies the time partition and continuous layer references. Screened the related detection, charge variance and occupancy literature, including subsequent indexed work. The remaining calculation concerns the correction for random intervals and a pathwise energy budget with a fixed incident preparation. Access limited to public versions and summaries. No priority claim.

## Fix before comparison

Start empty. Use complete release including the tail. Use $N$ identical sites, total capacity $Q$, equally split incident energies $e_jQ$. Attempt all-or-none uptake at an empty site with probability $1-\exp(-e_j)$, taking $Q/N$ on success. For partial uptake use that fraction of remaining capacity. Between flashes each site dumps its contents at a rate-one random reset, independently across sites. Include the smooth deterministic model as a third comparator. Check the energy constraint for every arrival, including an intentionally invalid subcapacity pulse. No external reservoir or borrowing from later light. The impulsive law applies to integrated fluence. Do not assume that a jump is possible before enough energy has arrived.

Compute means, variances and pulse histories by summing reset patterns and independently using a two-state transfer matrix plus stochastic simulation. Try one unit pulse, pairs with short and long separation, varied strengths, a held-out five-pulse case and one, four and sixteen sites. Seed 90015, exact tolerance $10^{-9}$, 50,000 repetitions and six estimated standard errors plus 0.0001 on simulations. Keep the result of ignoring the recovery contribution. Check no-reset and independent recovery limits.

For a minimal calorimeter check use a single pulse of energy $Q$, one site and a nominal total reading error at most $0.05Q$. Test a continuous store against full or zero capture. Use the middle interval $[0.2,0.8]Q$. Bound bad trials including source impurity and missed readings by 5% per independent attempt. Require error below 0.005 per direction at 20 attempts. Compare the corresponding calibrated single-photon absorption law. No evidence from real devices is assumed.

## Search log

~~~text
photosensor Silicon photomultiplier pixel saturation recovery exponential random microcell SiPM photon counting exact probability number fired cells generating function time varying pulse mean variance Poisson binomial occupancy recovery
site:arxiv.org single photon avalanches nonlinearity silicon photomultipliers modeling saturation recovery time occupancy exponential recovery number triggered cells probability variance SiPM mean nonlinear light response statistical model 2025 2026
classical coherent light single photon detector dead time stochastic exponential recovery master equation Markov click counting tilted generator full counting statistics photocurrent random pulses two state
"Rao-Blackwell" random reset model molecular two state gene activation total photon counts photocount statistics Feynman Kac conditioning on Poisson site clocks Cox process regenerative photon detectors second cumulant arrival rate
site:arxiv.org photon arrivals intensity full counting statistics stochastic resetting renewal dead time transition probability count two state master equation photon antibunching incoherent pumping Markov two level system generating function
site:arxiv.org "probability generating" dead time photon detector exponential random detector recovery counting distribution arrival intensity waiting time number arbitrary pulse saturation nonparalyzable
Poisson splitting exponential recovery occupancy expected number of arrivals observed non paralyzable detector with random dead time time varying input intensity probability transport covariance measurement reservoir stochastic recovery absorption random resets
"photon transfer" gain variance law photon shot noise calibrated calorimetry optical energy variance Poisson shot noise detectors measurement energy per photon from fluctuations discrete step
"saturable absorber" full counting statistics quantum optical probe coherent state pulse classical saturable absorber photon subtraction loss two level system variance bleaching recovered absorption quantum nonlinear -laser
site:arxiv.org silicon photomultipliers nonlinearity recovery model triggering probability exponential recovery cells simulation Monte Carlo photon response arbitrary light pulses Moya Jaime Rosado recovery 2024 2025
site:arxiv.org "saturation" "SiPM" response arbitrary light pulse width finite pixel number recovery time model analytic charge response recovery crosstalk photon detection
site:arxiv.org photon counting stochastic detector recovery exponential waiting two level classical coherence photon statistics master equation time dependence quantum jump threshold
site:arxiv.org variable amplitude continuous synaptic release versus stochastic quantal models resource depletion vesicle All or none release recovery population deterministic deterministic mean Tsodyks Markram multiple spikes response variance distribution
site:arxiv.org probabilistic vs deterministic release synaptic depression stochastic vesicle response mean same variance resources depletion multiple release sites energy probability synaptic filtering recovery common pulses
"stochastic" "deterministic" depletion model vesicle release exactly mean short term depression synapse input spikes probability refill discrete sites variance conditional binomial release same depression
site:arxiv.org two state stochastic chemical kinetics molecular bleaching Poisson photon absorption pulse timed excitation binomial cumulants two pulses recovery pulsed fluorescence molecule lifetime excitation probability saturation
"variance" "multiple probability fluctuation" analysis quantal amplitude depression stochastic vesicle transmission release pulse trains synaptic exact conditional mean variance finite sites probability recovery deterministic model
"variance" "twice" "occupancy" expected number occupied boxes poissonized Karlin variance doubling identity F(2t)-F(t) Poisson balls bins unequal frequencies
"variance" "F(2t)" poisson occupancy infinite urns mean occupied boxes poissonized variance Karlin Gnedin Pitman asymptotics
"variance" "twice" dose saturation photodetection fluctuations optical detector probability exponential response doubled intensity voxels photon counting variance occupancy poisson binomial mean difference absolute calibration
site:arxiv.org occupancy "variance" Poissonized infinite urn model number occupied boxes Gnedin Hansen Pitman eq variance Karlin poissonization mean regular variation integral
site:arxiv.org poissonized variance occupancy scheme number occupied urns K(t) expectation variance Phi(2t) poissonization
~~~
