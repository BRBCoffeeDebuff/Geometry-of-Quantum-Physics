# 90N · What can be proved without choosing time bins?

2 January 2027 UTC · [Source 450d07c7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/450d07c7ed36ed9858d850941e4eb357373526f9) · [Plan](../RESEARCH_PLAN.md)

## Finite recovery and arbitrary pulse width

Keep the uptake equation of [90L](hotlayer.md), start empty and account for all captured energy including final relaxation. This changes the readout. Test the closed sublevel sets of total capture in units of the layer capacity $Q=P_s\tau_a$. Seek a lower cutoff for convexity for **every** finite gate and waveform, and an upper cutoff from two separated short pulses. Treat any remaining interval as open.

* [Macke et al., Eqs. (2)–(4)](https://arxiv.org/pdf/1704.02820#page=3) give the finite-rate model. [Evans, Majumdar and Schehr, J. Phys. A 53 (2020), Eq. (2.10)](https://arxiv.org/pdf/1910.07993#page=7) give the last-renewal representation for a Poisson reset. [Balog et al., Proposition 1](https://arxiv.org/pdf/1606.05241#page=4) connect random partition co-membership and an exponential distance kernel. Use random cuts as an integration device. They need not be physical events.
* [Barron, Eq. (7)](https://arxiv.org/pdf/1701.03077#page=2) gives the Welsch penalty, the same function as the no-recovery pulse law under a change of scale. [90M](heatcurve-protocol.md) gives the earlier sublevel curvature theorem. Screened optical bleaching and cumulative absorption, single-server loss models, stochastic resetting, random cuts and robust losses, including subsequent indexed work. No general thermal cutoff from those sources is being claimed as new. Limited to publicly accessible copies and abstracts.

## Fixed tests

Test the expectation of the sum of $1-\exp(-e)$ over a random partition of time by independent rate-one Poisson cuts in recovery-time units, with $e$ the incident energy in a cell in capacity units. Compare with the deterministic energy balance by exact constant-input steps and direct integration. First try a safe bound $1-\exp(-1/2)$ from the curvature of one cell, then try to reach $1/2$ by tangency. Seek failure near $2(1-\exp(-1/2))$ from widely separated equal pulses. If a stronger analytic argument appears, check it independently. Use seed 90014. Check a zero drive, varying gap, energy rescaling, an artificial absence of recovery, a held-back complex waveform and an end-of-gate reading that omits the stored tail. Compare 1,000, 10,000 and 100,000 partition draws with a five standard error allowance plus $10^{-9}$. Refine pulse widths independently. Require $10^{-8}$ on ODE and exact identities. This is a deterministic response calculation. Keep the same [90G](threequiet.md) count comparison only where the geometric assumption follows.

## Search log

~~~text
saturable absorption differential equation probability Poisson reset random intervals dead time detectors nonparalyzable exponential recovery expected count rate interarrival time binary pixel click photodetection optical fluorescence single emitter saturation intensity classical
site:arxiv.org Poisson process exponential recovery detector click saturation loss dead time random detector busy rate occupancy intensity nonhomogeneous Poisson loss system accepted arrivals mean integral
site:arxiv.org "saturable absorbers" "rate equations" arbitrary waveform response analytical solution integrated absorption energy saturation fluence transmission power incoherent bleaching response times
site:arxiv.org saturating detector classical optical signals convexity silent set sublevel function nonlinearity clipping intensity attenuation pulse width rate time measurement saturation response gradient optimal control shape
"convexity" "cumulative" "blocked" nonhomogeneous Poisson arrivals exponential service loss system time varying Erlang convexity acceptance rate throughput single server blocking probabilities time-dependent
time dependent Erlang loss system blocking probability rate ordinary differential equation concavity cumulative arrivals temporal variations exact analysis M_t/M/1/1 integral formula lost sales
"Welsch" "convex" sublevel function bounded robust penalty sum of exponentials of squared norm loss quasiconvex sublevel sets
convexity local geodesic convexity kernel correntropy loss Welsch maximum correntropy criterion Gaussian sublevel Hessian residuals
saturation induced broadening photoswitchable molecules two state saturation photon counting Poisson epochs occupancy fluorescent lifetime arbitrary illumination absorbed energy fluence classical response temporal heating fraction integral
"exponential" "Poisson" reset random partition interval representations Markov process expected integral reward saturation time-dependent stochastic resetting tutorial first passage renewal equation resetting Evans Majumdar Schehr review
site:arxiv.org stochastic resetting renewal equation last reset exponential intervals Evans Majumdar time dependent process arbitrary input renewed
inhomogeneous Poisson loss "nonstationary" Erlang loss M(t)/M/1/1 rate blocking forward equation transient saturated absorber input pulses intensity
nonstationary Poisson point process expected number occupied intervals partition Poisson random cuts expected unique cells probability same interval Laplace functional random features Mondrian process exponential kernel time
site:arxiv.org Mondrian kernel two points same bin probability time Poisson point splitting rectangular intervals random features Laplace kernel
"submodular" "absorption" saturating detector integrated fluorescence saturable two level pulse sequence recovery arbitrary pulses total excited states convexity rate equation
site:arxiv.org two state population rate incoherent optical recovery finite duration pulses saturation probability excitation decay fluorescence integrated emitted energy repeated excitations coherent pulse fluence single molecule saturation rectangular
"time-dependent" absorption saturable absorber pulse total energy exact rate solutions integrated transmission theoretical saturation fluence fast slow absorber loss short pulse excitation dynamics analytical expressions bleaching recovery inhomogeneous pulse laser
~~~
