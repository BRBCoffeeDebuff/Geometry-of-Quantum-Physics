# 26I · Can a causal receiver collect the mode?

28 December 2026 UTC · Input [ba55cec](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba55cec36bccfb61c38b5e07cc50aa5a4c6e8664) · [26H filters](sensitivity.md)

**Question for review.** Put a single oscillator on a lossless line with a real local time-dependent coupling of displacement to the boundary current and an adjustable spring. Under what conditions does its final pair of quadratures reproduce a specified temporal input pair, up to a constant canonical change of coordinates, attenuation and independent noise? Check the rotation of the pair, the singularity at the ends, and the free energy emitted from vacuum as perfect transfer is approached in a polynomial family. Treat the linear scattering model as ideal. Ask separately what its energy and control requirements cost.

## Earlier work

* [Lin, Phys. Rev. D 98, 105010 (2018), Eqs. 1, 9–13](https://arxiv.org/pdf/1806.00816) gives the time-dependent derivative coupling and **both** damping and spring terms. With the second bath removed and $\lambda^2=2g^2$ this is the bright channel equation used here up to the choice of sign. [Binétruy, Bucher and Carvalho, Phys. Rev. D 70, 043509 (2004), discussion on pp. 15–17 and the two-oscillator example](https://arxiv.org/pdf/hep-th/0403154) already analyze incoming vacuum, residual discrete degrees of freedom and radiation by Bogoliubov transformations on a string. Their switched example couples oscillators to one another. [Uenaga, Gallock-Yoshimura and Taira, Phys. Rev. A 113, 012224 (2026), abstract and oscillator application](https://doi.org/10.1103/t9wh-k9pz) pursue a more general forward memory problem by a train of impulses.
* [Nurdin, James and Yamamoto, IEEE CDC 2016, pp. 2513–18](https://doi.org/10.1109/CDC.2016.7798639), [preprint p. 8, formula for $\gamma(t)$ and following integral](https://arxiv.org/pdf/1609.05643), already give the envelope divided by the square root of accumulated intensity and identify the starting singularity. Their quantum stochastic input has a complex tunable coupling with passive absorption. [Dilley et al., Phys. Rev. A 85, 023834 (2012), discussion of Eq. 8 below Fig. 4](https://arxiv.org/pdf/1105.1699) identify the need for initial population in finite-duration atom-cavity impedance matching. A finite gate cannot be assumed to perform a perfect swap.
* [Bremer, arXiv preprint 2209.14561, Eqs. 3–5](https://arxiv.org/pdf/2209.14561) states the classical normalized sine/cosine basis and Kummer equation. The Wronskian rule, integrating factor and inverse phase equation are established mathematics. The comparison here needs a *physical* time pair of current smears with fixed commutator and a real local coupling, and must count the field produced by switching.
* [Hackl and Jonsson, Quantum 3, 165 (2019), Eqs. 63, 70–71](https://arxiv.org/pdf/1904.06246) assume Gaussian swaps to analyze minimal extraction energy. [Fewster, Jubb and Ruep, Ann. Henri Poincaré](https://doi.org/10.1007/s00023-022-01239-0), [Thm. 4.1](https://arxiv.org/pdf/2203.09529) gives an asymptotic measurement scheme for a classical linear observable with probe fields. Neither assumption supplies the control functions for the particular one-oscillator receiver below. [Torres et al., JHEP 05 (2023) 058](https://arxiv.org/abs/2301.08775) on local probe modes was available here by abstract, the PDF request failed.

Checked earlier and later related models by cited titles, model equations, effective impedance, extraction cost, receiver and dynamical Casimir searches. Coverage is incomplete. No claim of priority for a control law or asymptotic.

## Comparison before computation

1. Keep the 26E massless chiral line, half-duration 1 and normalized one-particle input. Use one incoming and one outgoing wave, mass 1 and the oscillator decoupled at both ends. The classical wave equation plus oscillator determines the response and work for coherent displacements. Ordinary quantization of the same linear map also specifies the covariance for a ground-state receiver and vacuum input, the extra signal from the 26E particle, and the vacuum energy at the free endpoints. Compare to a passive attenuation picture that leaves the free vacuum invariant. No fitting, click postulate, hard spectral cutoff, measurement back-action or time-minimizing trajectory.
2. Test 26H single4 and mix0 exactly, including the admissibility of constant canonical balancing. Try a reversing phase, no coupling, residual seed, a change of basis, and removal of one spring term. If exact matching fails, retain the reason. Construct a test pair with envelope $(1-t^2)^m$ and phase $ct$. Primary $m=c=3$ and target residual squared amplitude $\delta=0.01$. Hold out $c=1,6$, $m=4$ and other residuals. Compare predicted transfer and total work balance with direct propagation from two independent seed vectors and a real wave. Target absolute error $10^{-7}$ with step refinement. A missing spring term must measurably spoil at least one response by $10^{-3}$.
3. Separate the final receiver energy, outgoing radiation due to the initial receiver and outgoing radiation due to the input vacuum. Check the frequency integrals by an independent time-domain norm or analytic identity. Vary resolution and frequency spacing separately. Target 1% relative stability on total energy in the primary case. Check any proposed power law with both the exponent and leading coefficient over a broader residual range, targeting 2% on the leading term in the smallest-residual case. Preserve breakdowns at earlier points. Deterministic quadratures and simulations only.
4. For a laboratory proposal prioritize residual displacement transfer with randomized coherent seeds and an empty incoming line. Require independent oscillator and pulse calibration and an absolute systematic allowance of 0.005 per normalized amplitude. Use simultaneous 95% coverage over two prespecified amplitude components, include all attempts, and estimate precision needed to resolve 0.1 from zero. Statistical precision alone cannot validate the ideal line or the energy law.

## Search record

28 December 2026 UTC. Scholarly m1142–44, 1167–68, 1190–91, 1210–11, 1232–33, 1241 and 1246. Web otherwise.

~~~text
m1128  site:arxiv.org chiral boson current field time dependent local oscillator detector coupling input output quantum Langevin derivative delta action finite time exact Gaussian detector state transfer
m1129  site:arxiv.org time dependent derivative coupling massless scalar field oscillator detector exact equations switching radiation chiral input output 1+1 dimensions Unruh-DeWitt
m1130  site:arxiv.org harmonic oscillator detector derivative coupling 1+1 scalar quantum field exact solutions switching function damping switching cost harmonic probe
m1131  site:arxiv.org exact state swap local field modes entanglement extraction harmonic detector Gaussian finite interaction transfer smearing operations locality vacuum
m1132  site:arxiv.org "entanglement harvesting" "swap" field oscillator localized mode extraction Gaussian unitary spatial coupling temporal field mode detector measurement
m1133  site:arxiv.org "swap" "smeared" "field mode" quantum fields local observer harmonic oscillator measurement state transfer Gaussian entanglement harvesting proxy detector
m1134  site:arxiv.org "field mode" "perfect" quantum transfer into harmonic oscillator state local mode detector smearing profiles harmonic network temporal impedance matching
m1135  site:arxiv.org quantum fields local measurement fewster verch real linear scalar field detector extract exact projective measurement local oscillator conjugate noncommuting observables
m1136  site:arxiv.org optimal finite-bandwidth control time-reversal quantum microwave networks tunable coupling harmonic oscillator catch release input-output residual noise limit exact photon absorption efficiency bounded pulse gate
m1137  site:arxiv.org loading arbitrary waveform single photon harmonic oscillator finite time absorption bounded time dependent coupling energy optimal reflection rising exponential loss
m1138  site:arxiv.org waveguide QED time-dependent coupling oscillator chirality exact non RWA work done switching tunable capacitance inductance vacuum extraction Gaussian pulses
m1139  "local mode" extraction detector "swap" Gaussian QFT temporal support measuring field pair quadratures coupling harmonic oscillator projective time limited
m1140  "mode extraction" "quantum field theory" locally accessible entanglement Gaussian field swap harmonic oscillator local operations cost vacuum energy 2026
m1141  "switching" time dependent coupling harmonic oscillator Unruh detector 1+1 derivative massless field exact work energy Langevin radiation losses
m1142  time ordered interaction transfer one canonical pair local scalar field into receiver via smeared modes quantum field Gaussian swap controlled unitary entanglement extraction energy cost
m1143  time dependent exact detector oscillator current coupling massless chiral derivative field oscillator harvesting quantum states wavepacket finite time mode transfer low noise
m1144  time dependent coupling oscillator absorption finite energy one photon temporal modes bounded coupling capture lobes arbitrary quantum network input output oscillator switching
m1145  site:arxiv.org time dependent coupling non rotating wave 1D bosonic bath Ohmic harmonic oscillator equation input output noise exact work switching time dependent couplings chiral
m1146  site:arxiv.org local particle detector implementing projective measurement harmonic oscillators available localized wave modes temporal interactions two noncommuting field observables noise
m1147  site:arxiv.org exact solvable harmonic interaction non-Markovian bath time-dependent coupling heat work interaction-induced damping symplectic contraction finite time mode overlap
m1148  "derivative coupling" "harmonic oscillator" switching massless scalar field Langevin exactly solvable detector variable coupling in 1+1 Lin Raval Hu Anglin
m1149  site:arxiv.org harmonic oscillator derivative coupling 1+1 dimensional field detector switching time dependent coupling strength backreaction equation of motion damping exact oscillator mirror noise Lin black hole
m1150  site:arxiv.org harmonic oscillator mirror derivative scalar field time-dependent coupling g(t) massless exact Langevin "switching" variable 1+1 dynamical Casimir radiation
m1151  "exact" "harmonic oscillator detector" 1+1 dimensional quantum field time-dependent oscillator coupling damped Langevin Green Wronskian arbitrary frequency
m1152  site:arxiv.org derivative coupled quantum harmonic oscillator pair field (1+1)-dimensions time dependent switch q field radiation Lin Hu Lamb model pair
m1153  site:arxiv.org "time-dependent coupling" quantum Brownian motion Ohmic exact instantaneous Langevin gamma(t) switching harmonic oscillator Hamiltonian renormalization work
m1154  site:arxiv.org time dependent coupling Ohmic bath oscillator Langevin equation derivative g switching local friction quantum Brownian motion energy cost
m1155  site:arxiv.org input output coupling arbitrary temporal mode transfer inverse engineering quantum memory absorbing oscillatory waveform impedance matching real oscillator no rotating wave
m1156  site:arxiv.org quantum capture pulse oscillator positivity Wronskian "time-dependent" cavity field control inverse problem damping frequency temporal mode negative frequencies
m1157  site:arxiv.org "chiral" density field quadrature localized harmonic oscillator coupling quantum Hall outgoing current exact scattering displacement time dependent wavepacket transfer
m1158  site:arxiv.org quantum impurity chiral boson current derivative coupling oscillator state transfer time dependent input current detector bosonization
m1159  "state transfer" "Wronskian" harmonic oscillator time dependent coupling input-output quadratic Hamiltonian local Gaussian field mode exact extraction
m1160  "capture" "temporal mode" "quadratures" tunable oscillator time dependent coupling non rotating wave absorption transfer instantaneous negative frequency photon oscillator
m1161  "temporal mode" "Wronskian" cavity absorption memory arbitrary photonic wave packets time dependent control oscillator real classical field
m1162  "local mode" transfer Gaussian oscillator entanglement harvesting "swap" field wavepacket transfer canonical variables QFT causal measurement detectors arbitrary unitaries energy
m1163  site:arxiv.org "Gaussian" oscillator "entanglement harvesting" exact swap field modes local modes single detector finite interaction field probe coupling local linear measurement
m1164  site:arxiv.org detector state transfer boson swap "local modes" harmonic oscillator time propagation QFT extraction spatially smeared probe mode Gaussian measurement energy
m1165  "input output" oscillator time dependent damping "Wronskian" exact non rotating wave temporal filtering quantum network receive pulse control
m1166  "quadrature" coupling quantum oscillator chiral field scattering transfer time domain symplectic differentiator commutation "Langevin" Ohmic field
m1167  analytic derivative coupling exact harmonic oscillator vacuum detector response 1+1 Langevin switching time dependent derivative massless scalar field Lin Raval
m1168  Gaussian oscillator receiver arbitrary canonical mode pickup real temporal shape time limited capture input-output time dependent couplings oscillator state transfer work
m1169  site:arxiv.org "Unruh-DeWitt detectors as mirrors" "derivative" coupling damping exact action lambda time dependent Lin
m1170  "Unruh-DeWitt detectors as mirrors" time-dependent coupling derivative switching oscillator Langevin 2026 citations
m1171  site:arxiv.org "detector" scalar field "time-dependent coupling" derivative quantum Langevin g dot oscillator derivative damping switching 1+1 mirror
m1172  "derivative coupling" "switching function" harmonic oscillator detector 1+1 massless energy exact Langevin Raval Lin Hotta
m1173  site:arxiv.org "Schwarzian derivative" Wronskian reconstruction oscillator frequency phase amplitude ratio second order differential equation Kummer equation Prüfer
m1174  site:arxiv.org Schwarzian harmonic oscillator parametric frequency time reparameterisation Ermakov Pinney amplitude phase exact solutions quadratic Hamiltonian
m1175  "Schwarzian" input output oscillator capture temporal modes harmonic oscillator quantum impedance matching tunable coupling pulse shape waveform absorption
m1176  "Wronskian" oscillator "absorption" arbitrary wave packet exact photon capture inverse temporal control quadrature tunable harmonic memory stretching time Schwarzian
m1177  site:arxiv.org shaped time varying coupling quantum memory capture delay pulse transfer oscillator current Wronskian phase oscillator time domain causality
m1178  "temporal" "impedance matching" oscillator switching means frequency and coupling time dependent exact microwave photon transfer arbitrary shape perfect absorption quadratures single mode
m1179  "quantum memory" "bounded coupling" catching photons time-dependent receiver bounded amplitude Cauchy modes residual probability memory state efficiency
m1180  "temporal modes" tunable resonator time reversed catch finite pulse coupling rate integral maximum efficiency channel coherent photon state transfer upper bound 2026
m1181  site:arxiv.org capturing single photon tunable cavity coupling "maximum" "fidelity" perfect quantum state transfer finite pulse capture control bounded coupling
m1182  site:arxiv.org "arbitrary" "capture" optimal coupling harmonic oscillator memories temporal wavepackets absorption Markov tunable bounded coupling phase
m1183  site:arxiv.org exact gate-based "swap" "field mode" canonical mode oscillator detector entanglement harvesting partner cost local extraction energy
m1184  site:arxiv.org vacuum entanglement extraction energy cost modes quantum detector swap field Gaussian harmonic oscillator entangled mode squeezing minimal work
m1185  "energy cost" "swap" "harmonic" entanglement harvesting detector partner modes field state vacuum Hotta Gaussian
m1186  site:arxiv.org local canonical pair "field mode" entanglement harvesting swap operator extraction energy cost partner formula chirality
m1187  site:arxiv.org "harmonic" "extraction" "local mode" vacuum gaussian interaction modes extraction time smeared measurement energy particle detectors relativistic field oscillator mode selective
m1188  "temporal mode" receiver harmonic oscillator no rotating wave exact non-Markov quantum Brownian Ohmic absorption transfer wave packet inverse energy envelope impedance
m1189  "first-order" "Langevin" non rotating wave transfer harmonic oscillator string time dependent damping switched energy work derivative scalar field detector entanglement
m1190  time-dependent derivative coupling exact Lin oscillator detector derivative massless scalar field Langevin 1+1
m1191  quantum harmonic oscillator arbitrary temporal mode state transfer inverse design tunable shape frequency chirp quadrature waveguide coupling
m1192  "derivative coupling" "Lin" "Unruh-DeWitt detectors as mirrors" oscillator time dependent control analytic solutions switching field light reflection frequency
m1193  "Langevin" "Wronskian" time-dependent harmonic oscillator time-dependent damping quantum thermal bath canonical pair input output kernels
m1194  "oscillator" "chiral boson" exact input output derivative coupling string on half-line point oscillator waveguide effective boundary conditions massless scalar field derivative action
m1195  site:arxiv.org "time dependent" semi infinite string endpoint harmonic oscillator coupling switched impedance work derivative string Lamb oscillator time dependent
m1196  "massless scalar field" time-dependent switching derivative coupled harmonic oscillator detector exact 1+1 energy divergence work Brownian motion suppression oscillator temporal modes Lin switching
m1197  site:arxiv.org "Schwarzian derivative" frequency reconstruction arbitrary phase harmonic oscillator Ermakov Arnold transformation Schwarzian Kummer 2nd order ODE
m1198  "Schwarzian derivative" "frequency" oscillator reparametrization harmonic oscillator time reparametrization classical solutions Takagi Niederer Schwarzian
m1199  site:arxiv.org modified Schwarzian time transformation harmonic oscillator frequency arctan phase fundamental system Sturm Liouville equation Ermakov Pinney Bargmann
m1200  "Schwarzian" "phase function" Kummer equation second-order differential equation amplitude trigonometric phase Wronskian algorithm Bremer
m1201  "Schwarzian" "impedance matching" time-dependent oscillator chiral coupling current detector inverse design capture quantum pulse inverse scattering time dependent harmonic oscillator
m1202  "field mode" energy cost swap harmonic oscillator "partner formula" coupling entanglement energy finite vacuum Yamaguchi Hotta transfer nonlinear detector mode
m1203  site:arxiv.org "energy cost" "entanglement extraction" field mode Gaussian swapping harmonic oscillator localized energy minimal work
m1204  "capturing" "single photon" "time-dependent coupling" "singularity" perfect quantum state transfer incoming wave packet inverse Wronskian bounded receiver mode high fidelity arbitrary
m1205  "temporal mode" transfer "tunable coupling" maximum rate singularity time dependent capture arbitrary input shaped microwave photons memory quantum information upper bound efficiency
m1206  wave pulse capture time varying string termination coupling oscillator derivative time reversal perfect absorption vacuum energy exact solution oscillator dynamic impedance
m1207  "single oscillator" arbitrary temporal mode "rotating-wave" perfect photon absorption quantum memory arbitrary frequency impedance matched time dependence
m1208  "arbitrary temporal modes" extraction beam-splitter Hamiltonian time direction photon wave packet cutoff finite quantum efficiency temporal modes cavity tunable coupling
m1209  site:arxiv.org time dependent coupling oscillators waveguide quantum field input mode transfer ordered exact impedance charging discharge microwave resonator harmonic oscillator pulse shapes
m1210  "entanglement structure of quantum fields through local probes" localized gaussian swapping finite probes extraction energy follow up detector
m1211  "quantum mechanics" "oscillator" time-dependent frequency Schwarzian derivative local dynamics non relativistic free particle ermakov Pinney waveforms
m1212  site:arxiv.org "work" "derivative coupling" quantum Langevin field mirror vacuum switching radiation energy time dependent thermal friction frequency
m1213  site:arxiv.org quantum energy switch exact time dependent oscillator coupling chiral field harmonic vacuum energy divergence work sharp switching smoke
m1214  "energy cost" "switching" oscillator quantum Langevin equation time dependent exact UDW switching derivative coupling 1+1 scalar field oscillator emitted energy
m1215  "wave packet" "capture" temporal "Schwarzian" "harmonic oscillator" string receiver switching derivative coupling Wronskian inverse control
m1216  "Unruh-DeWitt detectors as mirrors" emitted energy work time varying coupling Ohmic field Lin divergent power oscillator charge creation switching controlled radiative decay
m1217  "absorption" "time dependent coupling" oscillator "counter-rotating" arbitrary shape single photon switched non RWA transition energy cost fundamental limits impedance
m1218  "perfect absorption" "harmonic oscillator" time-dependent coupling singularity wave packets emitted energy switching exact real field time dependent Lamb oscillator inverse engineering
m1219  "quantum Langevin" "Schwarzian derivative" damping time dependent oscillator tunable frequency oscillator mirror arbitrary state capture
m1220  "energy cost" "catching" temporal modes receiver Langevin unwanted squeezing switching beyond RWA vacuum emission storing wavepacket state transfer energy bound
m1221  "switching work" "harmonic oscillator" "quantum brownian motion" vacuum emissions on-off fast strong coupling divergent energy cost quantum fields
m1222  site:arxiv.org perfect capture pulses arbitrary shape tunable coupling initial singularity efficiency "Nurdin" quantum oscillator energy time finite 2026
m1223  site:arxiv.org "perfect absorption" "impedance matching" capture finite time catch cavity tunable oscillator singularity optimal quantum memory non zero residual
m1224  site:arxiv.org oscillator coupled transmission line time-dependent damping work energy quantum noise boundary conditions temporal input output radiation vacuum modulation dynamical Casimir
m1225  site:arxiv.org "Phase function methods for second order" Kummer equation Bremer trigonometric Wronskian
m1226  site:arxiv.org "Improved estimates for nonoscillatory phase functions" Kummer Bremer equation sine cosine oscillator second order
m1227  site:arxiv.org time-dependent quantum harmonic oscillator damping time reparametrisation Schwarzian derivative Niederer Wronskian frequency Arnold Takagi
m1228  "non-Markovian" time varying harmonic oscillator coupling single photon mode absorption finite time oscillator field "non-RWA" Langevin exact time transfer capture work controls
m1229  "harmonic oscillator" "Wronskian" broadband capture mode shape response temporal impulse step detector resonator finite support derivative coupling swapping quantum memory
m1230  "Unruh-DeWitt" switched harmonic oscillator detector energy "emitted" derivative coupling exact 1+1 vacuum spectra positive frequency negative Bogoliubov switching transients
m1231  "residual" finite coupling efficiency continuous traveling fields capture tunable resonator exact singular coupling area Cauchy absorption quantum transfer 2026
m1232  temporal mode selection finite time switching loss coupling exact pulse energy derivative wave oscillator passive matched damping state transfer real field
m1233  time dependent switched coupling Ohmic radiation switching energy diverges friction work excitation harmonic oscillator mirror endpoint compact window inverse control vacuum
m1234  site:arxiv.org "Green function" "Langevin" vacuum energy bilinear derivative switching quantum oscillator Ohmic field work time coupling current input output
m1235  non rotating wave interaction pulse absorption receiver "vacuum" singular coupling energy cost work capture cavity oscillator time dependent quantum memory
m1236  dynamical Casimir effect tunable boundary oscillator coupling energy emitted work vacuum term pulsed switch divergence time dependent derivative
m1237  quantum receiver field single photon mode extraction temporal wave packet power bound singular endpoints detector work oscillator switching energy cost
m1238  Bogoliubov transformation harmonic oscillator string switched coupling radiation energy vacuum switching work divergence rapid coupling temporal state transfer
m1239  "quantum memory" pulse absorption vacuum energy switching cost time dependent coupling ultrastrong emitted noise waveguide
m1240  "Wronskian" "temporal mode" time dependent impedance matching oscillator quantum memory capture second order
m1241  sharp cost capture oscillator singular coupling vacuum work dynamical Casimir time dependent coupling oscillator field work sudden
m1242  "Phase functions" Kummer second order equation Schwarzian Bremer arxiv
m1243  quantum absorption singularity Nurdin James Yamamoto 2025 finite time photon capture singular impedance matching quantum memory
m1244  oscillator field detector mirrors Lin 2018 derivative coupling boundary time dependent 2025 citations
m1245  temporal wavepacket measurement oscillator stationary phase monotonicity Wronskian causal receiver chirp inverse problem
m1246  vacuum energy of switching interaction harmonic oscillator field detector energy cost Bogoliubov sudden derivative coupling waveguide time dependent
~~~
