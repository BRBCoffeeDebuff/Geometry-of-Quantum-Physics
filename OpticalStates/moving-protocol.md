# 38S · A clock that moves while it is being driven

29 December 2026 UTC · [Source 991da01](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/991da01499c632085df67893cc7d380ca148a39d) · [The suspended rotor](fold-proof.md)

## Narrow question

Keep the physical kinetic term throughout $H_n=P^2+nV(\theta,t)$, $P=-i\partial_\theta$, starting at momentum zero. Can a scalar drive give a directed record at finite work? Compare a single moving sinusoidal potential $V=-2g\cos(\theta-t)$ in a square time window with the same drive on a frozen density. Test exact transfer, controlled approximation and the fate of a second input. Count kinetic energy, actuator work, power, duration and record formation separately. A binary empty test only asks for departure from zero on each occupied input. It need not encode momentum equal to $n$.

## Screen before proof or propagation

* [Chen and Wu, Eqs. 3–9](https://arxiv.org/pdf/2510.18375#page=2), discussed in [38R](fold-protocol.md), show why finite motion in a triangular imprint can produce torque. [Wright et al., PRL 2013](https://doi.org/10.1103/PhysRevLett.110.025302), [Fig. 3](https://arxiv.org/pdf/1208.3608#page=3), report circulation changes with a rotating weak link. [Andersen et al., PRL 2006](https://doi.org/10.1103/PhysRevLett.97.170406), [Figs. 1–2](https://arxiv.org/pdf/quant-ph/0607171#page=2), demonstrate optical transfer of angular momentum to atoms. No claim that this direction of transfer or a rotating perturbation is new.
* **The proposed resonance is ordinary Bragg diffraction.** [Neumann, Gebbe and Walser, PRA 2021](https://doi.org/10.1103/PhysRevA.103.043306), [Eqs. 59–60, Fig. 4 and Appendix C](https://arxiv.org/pdf/2101.07647#page=7), treat higher momentum orders, the resonant two-state reduction and pulse corrections. Compare [Chambrion, Automatica 2012](https://doi.org/10.1016/j.automatica.2012.03.031), [Theorem 1](https://arxiv.org/pdf/1103.1130#page=2), on weak periodic excitation in bilinear systems with a nondegenerate transition. Our lab frame has two traveling-wave components and a degeneracy of opposite momenta. Check the rotating frame exactly. [Boussaïd, Caponigro and Chambrion, manuscript Prop. 3](https://arxiv.org/pdf/1302.0813#page=3), bound energy norms by variation under general bilinear controls. Use the elementary energy balance for this specific observable.
* [Vinet and Zhedanov, PRA 2012](https://doi.org/10.1103/PhysRevA.85.012323), [§2](https://arxiv.org/pdf/1110.6474#page=2), and [Kay, Xie and Tamon, p. 1, even-chain argument](https://arxiv.org/pdf/1609.01854) use parity phases and the central link for perfect mirror transfer on **finite** Jacobi chains. See also [Grünbaum, Vinet and Zhedanov](https://doi.org/10.1063/1.4808235) for semi-infinite chains and [Bailey, manuscript p. 3](https://arxiv.org/pdf/2412.16351#page=3) for scope. Examine transfer across the central pair of an infinite momentum chain via its parity blocks. Do not infer impossibility from a finite numerical cutoff.
* Searched Bragg theory, orbit and ring control, energy estimates, kinetic constraints and perfect transfer, including work citing earlier Rabi, kick and spin-chain methods. Search of public indexes and accessible papers only. No priority claim. Seek the exact limitation of this pulse, its cost and its failure as a calibrated binary record.

## Fixed comparisons

1. Use dimensionless duration $T=\pi/(2g)$ for a forward wave. Check $g=1/8,1/16,1/32,1/64,1/128$ and off-grid strengths 0.07 and 0.11. Input one is primary, with vacuum, two, three and higher inputs held out. Compare the kinetic evolution with the two-state prediction and the suspended-kinetic control. Include reversal, zero drive, detuning, area error and finite window. Derive what can be said about a fixed drive and arbitrarily high input numbers. Track the difference between mean momentum, probability of one unit, kinetic cost and total energy including switches.
2. Primary experiment compares probability of momentum $+1$ on every launch at $n=1$, $g=1/8$ with the same moving profile and kinetic term suspended. Use the two predicted rates and midpoint, adverse bias 0.02 per prediction, one-sided risk 0.01 when separation exceeds 0.04. Keep missing trials and unresolved momentum. Other profiles and sectors are diagnostics. State how the field supplies the conditioning and what supplies the work.
3. Solve independently by exact frame change and a time-dependent lab evolution. Vary momentum cutoff and time mesh separately. Target absolute $10^{-9}$ for resolved probabilities and conservation. Attempt to falsify conclusions from the two-mode truncation, including the parity return of the second input. Separate finite-strength effects from numerical errors. No use of new physics.

## Search ledger

~~~text
n9826  quantum particle ring rotating cosine drive weak coupling lifting angular momentum ground state degenerate Rabi oscillations phase slips stirring bosonic superflows torque
n9827  Bragg diffraction light rotating lattice orbital angular momentum ring Rabi oscillations 0 to 1 superfluid persistent current exact rotation Raman ring BEC
n9828  quantum rotor external rotating potential one unit angular momentum transfer exact resonant diffraction atom matter wave Bragg phase imprint pulse ring first order
n9829  quantum control bilinear Schrodinger equation rotor energy growth total variation bounded potential work bounds wavefunctions angular momentum
n9830  site:arxiv.org Bragg diffraction moving sinusoidal potential first order transition high fidelity square pulses quasi-Bragg regime leakage Pendellosung frequencies diffraction order atom
n9831  site:arxiv.org bounded variation controls energy estimates infinite-dimensional bilinear Schrodinger Chambrion rotor growth energy bounded controls
n9832  site:arxiv.org momentum transfer BEC ring Rabi rotating potential states 0 1 phase slip quantized angular momentum superfluid rotating barrier persistent currents
n9833  site:arxiv.org wind number change quantum ring moving barrier phase slip torque quantized currents angular momentum rotating potential two mode regime
n9834  first order Bragg regime moving cosine potential exact solutions diffraction probability square pulse first order two levels Doppler detuning Rabi quasi-Bragg analytical Müller
n9835  rotating laser optical lattice ring trap orbital angular momentum Bragg diffraction Rabi oscillations quantized rotation atom superposition two modes phase imprinting
n9836  quantum control rigorous averaging weak fields resonant Rabi frequency error bound infinite dimensional bilinear Schrödinger Chambrion periodic excitations
n9837  atom one way transfer asymptotic cost phase winding driven quantum rotor time integrated potential necessary bounds return vacuum number coupling dispersive readout
n9838  quantum rotor perfect transfer impossible square Bragg pulse exact population zero leakage Mathieu eigenvalues parity splitting state transfer infinite momentum lattice tilted frame
n9839  infinite Jacobi matrix perfect state transfer adjacent vertices reflection symmetric chains rank one perturbation spectrum necessary condition periodic cyclic transfer quantum spin network
n9840  perfect state transfer continuous time quantum walks infinite unbounded graph Jacobi operator spectrum uniform discreteness finite time impossibility
n9841  high energy splitting parity Mathieu eigenvalues vanishing gaps rotating ring Bragg resonance perfect reflection exact finite pulse
n9842  site:arxiv.org perfect state transfer mirror symmetric Jacobi matrix parity gaps PST spectral criteria phase differences Vinet Zhedanov
n9843  site:arxiv.org exact perfect state transfer time independent on infinite graphs unbounded jacobi matrices graph quantum walk spectral uniformly discrete
n9844  site:dlmf.nist.gov Mathieu gaps splitting characteristic values large order a_n b_n fixed q 28.6
n9845  site:arxiv.org Bragg diffraction perfect mirror theoretical max transfer exactly unity population loss higher order quasi strong intensity rectangular pulses square
n9846  site:arxiv.org perfect state transfer infinite chain adjacency Jacobi cyclic vector finite rank perturbation compact operator no perfect mirror symmetry quantum spin chain impossible PST
n9847  site:arxiv.org energy Bragg pulse momentum lattice perfect transfer all states mirror transfer time bound trace norm bandwidth speed limits quantum chains reflection
n9848  site:arxiv.org mirror inversion time lower bound bound on coupling center perfect quantum state transfer chain minimum time Christandl Kay Yung arbitrary coupling proof
~~~
