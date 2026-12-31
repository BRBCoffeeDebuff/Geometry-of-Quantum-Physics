# 65L · How much energy has to remain outside a precisely timed deposit?

31 December 2026 UTC · [Source 39e776c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/39e776c05fcfb2b317b9df22fcbdcc5289a0cc18) · [Plan](../RESEARCH_PLAN.md)

## Target and closest results

In [64W](paymentclock.md) let $K_\omega$ be the measured energy law at angular frequency $\omega$. Impose a passive calibration $0\le E\le A\omega$ almost surely for almost every frequency, with independently fixed $A>0$. Require the time marginal to follow every input delay. Can the **mean energy left outside the measured store**, $A\bar\omega-\bar E$, replace the full incident energy in a sharp time-spread inequality? Test a bounded beat statistic as well. An average supply constraint alone is a deliberate alternative.

* [Kiukas, Ruschhaupt, Schmidt and Werner, Eq. (6), proof on p. 3](https://arxiv.org/pdf/1109.5087#page=2), [J. Phys. A](https://doi.org/10.1088/1751-8113/45/18/185301), give the half-line constant for mean arrival time versus energy spread. [Górecki and Demkowicz-Dobrzański, Eqs. (A25)–(A27)](https://arxiv.org/pdf/2107.10863#page=9), [PRL](https://doi.org/10.1103/PhysRevLett.128.040504), use the same variational problem in metrology. [Berry et al., Eqs. (72)–(78)](https://arxiv.org/pdf/1209.3547#page=10), [PRA](https://doi.org/10.1103/PhysRevA.86.053813), treat its nearest-neighbor version with the mean number fixed. Both optimization methods are prior work. [65D](dialmean.md) uses the first for an optical delay cost.
* [Baute et al., Sec. V](https://arxiv.org/pdf/quant-ph/9911088#page=8), [PRA](https://doi.org/10.1103/PhysRevA.61.052111), study a positive joint time-of-arrival and energy apparatus. [64W and its literature review](paymentclock-protocol.md) cover joint observables, continuous spectral overlap and marginal covariance. The outstanding step here is a bound obtained by subtracting a separately measured, frequency-dependent amount, with **no joint covariance** assumed. [Clock entropy production](https://arxiv.org/pdf/2502.00096#page=9), [PRL](https://doi.org/10.1103/5rtj-djfk), Eqs. (5)–(6), concerns the precision of repeated ticks, a different cost. Searched backward and forward around these results, joint timing, passive spectroscopy, clock thermodynamics and metrology. Restricted to indexed results and texts accessible here. No priority inference.

## Checks set before the derivation

Use the positive-frequency line and arbitrary probability kernels as in 64W. Try a sharp bound, an attaining example with at least two nonzero energy labels and overlapping spectra, a direct Fourier time distribution and an independent half-line eigenvalue computation. Refine both step and truncation. Target 1% on the continuum product. Try a freely powered device, a delayed pulse, and removal of time covariance. The quantum comparator is an ordinary joint positive measurement. The corresponding classical intensity does not by itself settle a record.

For a bounded check in angular frequency units with $A=1$, take equal in-phase action bands $[1,1.1]$ and $[2,2.1]$. Use $Z=\cos t+(\min(E,2.1)-1.55)/2$ in the chosen units. Seek a rigorous upper bound over the passive model, using a finite matrix with tail control. Compare a passive filter with a device that gives the ideal time law and always stores 1.55. Take 50,000 independent launches, seed 65012. Reject for .055 above the certified ceiling with .01 adverse bias, only if this leaves room to resolve the alternative. Include missing trials, independent energy and delay calibrations, and source bandwidth errors.

## Search log

~~~text
site:arxiv.org time energy uncertainty arrival time Kiukas mean energy half line Airy sharp bound energy absorption 2025 2026
site:arxiv.org joint measurement time energy POVM average energy lost deposited detector relative energy time resolution lower bound detection energy oscillator calorimetry
site:arxiv.org joint time energy measurement photon conditional uncertainty frequency detection arrival time passive time energy POVM resolution deposited energy
quantum absorption detector work cost timing resolution energy remaining clock photon arrival translation covariant positive operator valued measure energy bias uncertainty
site:arxiv.org number phase uncertainty sharp optimal phase variance given mean Bessel function photon Holevo Wiseman Berry canonical phase
site:arxiv.org one sided frequency half-line quantum arrival time joint covariant observables photon detection energy retention resolution real line generalized Heisenberg Hamiltonian ground energy
"Exact energy-time uncertainty relation" Kiukas lower bound average energy standard deviation arrival time semibounded 2024 2025 2026 mean energy clock higher
site:arxiv.org "mean energy" "Airy" Heisenberg limit time observables covariant mean photon number positive frequencies Holevo asymptotic
site:arxiv.org quantum measurement joint time energy error joint measurability energy time shift semibounded Hamiltonian clock time resolution photon Kiukas Werner Busch
site:arxiv.org energy resolved single photon detection time resolution energy bandwidth uncertainty relation joint detection passive detectors photon counting
site:arxiv.org causal passive optical detector time-energy measurement tradeoff energy threshold remaining energy clock cost of timekeeping quantum precision power thermodynamics
site:arxiv.org statistical uncertainty energy time joint measurement covariant time observable general POVM Cattaneo Holevo continuous energy measurement positive operator density phase
site:arxiv.org "time" "mean energy" Heisenberg limit Airy state energy positivity time uncertainty photon covariant estimator Hayashi Holevo Airy ground state 2025 2026
site:arxiv.org "measurement" "photon" energy time trade off simultaneous measurement frequency and timing uncertainty relation photon detection average frequency joint measurement
site:arxiv.org "energy-time" "covariant" time observable joint measurability phase space energy error Werner Giannitrapani
site:arxiv.org "Airy" absolute global phase estimation mean energy Heisenberg limit estimator asymptotic photon number Berry Giovannetti
"uncertainty" "mean energy" "Airy" quantum clock time-of-arrival mean energy dispersion Erwin Cauchy Brunetti Fredenhagen Wigner
bounded statistics quantum time resolution entropy dissipation thermodynamic clocks precision detection jitter power per tick energy resolution missing energy quantum 2025 2026
~~~
