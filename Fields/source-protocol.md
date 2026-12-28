# 26C · How much can a pulse give a source before a deadline?

28 December 2026 UTC · Starting revision [f79599b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f79599ba1fe0511eaee57e7da2ee1e0c91bb3b75) · [Free-light normalization](light.md)

**Claim to try to break.** Connect a parallel LC oscillator permanently to two identical ideal transmission lines. Give it the best possible pulse ending at a prescribed time. How does the maximum stored energy change if the incident state must be a finite coherent displacement? Allow a compensating pulse after the deadline but charge it against the total energy. Determine the least mean incident photon cost of approaching the unconstrained optimum. This is a question about the geometry of waveforms. It does not assume that energy is deposited by a nearest-path decision.

## Originality checkpoint

* [Gough, J. Math. Phys. (2016), Eqs. 13–15 and 21–22](https://arxiv.org/pdf/1604.02279) derives the wave boundary equation and unitary scattering of a loaded lossless line. Charge and current there are dual to the flux and voltage here. [Clougherty and Dinh, published quantum Lamb model, Fig. 1 and introduction](https://arxiv.org/pdf/2503.00562) treat a generalized string and oscillator, including the coupled ground state. [Fleming, Roura and Hu, Ann. Phys. (2011), §§IV B 2 and V](https://arxiv.org/pdf/1004.1603) discuss the sensitivity of the momentum covariance to high frequencies in quantum Brownian motion. These results motivate keeping a finite measurement bandwidth.
* [Bader et al., NJP (2013), Figs. 2–5](https://arxiv.org/pdf/1309.6167) measured optical resonator loading with rising exponentials and varied duration. Limited one-sided coupling and the role of time reversal are prior results. [Mirmoosa et al., Phys. Rev. Applied (2019), Fig. 1](https://arxiv.org/pdf/1802.07719) vary a termination in time. Our circuit is fixed, with no switching operation hiding work.
* [KTH notes, §4.2, reachability Gramian](https://kth.diva-portal.org/smash/get/diva2%3A1338145/FULLTEXT01.pdf#page=26) give the standard input-to-state operator and minimum-energy control. [Trélat and Zuazua, preprint, Thm. 1 and Cor. 2](https://arxiv.org/pdf/2609.37077) expand the ordinary small-time Gramian spectrum. [Sugny et al., J. Mod. Opt., Eq. 5](https://arxiv.org/pdf/1406.7809) penalize pulse area in molecular control. Orthogonal projection onto the zero-integral subspace is elementary. We require exact cancellation across both parts of one physical waveform.
* [Varvelis, Biswas and DiVincenzo, PNAS (2024)](https://doi.org/10.1073/pnas.2314846121), [preprint Eqs. 34–38](https://arxiv.org/pdf/2307.14756), supply the bipolarity condition and the photon integral on a transmission line. We use the positive spectral integral in preprint Eq. 37. Article numbering differs. The publisher text was only partly accessible. [Dinu, Heinzl and Ilderton, Phys. Rev. D (2012), Eqs. 14–15](https://arxiv.org/pdf/1206.3957) exhibit a logarithmic soft spectrum for radiation in a different problem. A soft logarithm by itself is well known.
* The narrower question is the **optimal coefficient of the photon cost as a function of the shortfall in stored energy**, over arbitrary finite-duration compensations when the free optimum has nonzero integral. The comparison must include a lower bound on all near optimizers, a constructive family and the exception when a leading waveform already has zero integral. No claim of priority. Searches covered linear control, resonator experiments, microwave pulses, infrared radiation, earlier Lamb models and follow-ups by titles and citations. Preprints and excerpts supplement journal sources. Recent and unindexed literature may be missing.

## Frozen tests before calculation

1. Choose $C=1$, $L=1$, characteristic admittance $Y=0.4$ on each line in circuit units. Write $\Omega=1/\sqrt{LC}$ and $\gamma=Y/C$. The oscillator starts at rest. Time is in units of $1/\Omega$. Observe the fraction of total incoming energy present at $T=1$ in both oscillator quadratures. Total energy includes all compensation to time $T+S$. Use equal in-phase drives, a one-sided drive and the opposite-phase control. A normal classical circuit and the excess mean energy of a coherent state under ordinary quantization should agree. Compare a fixed amount per event by rescaling voltages by two. A photon click is a separate proposed readout.
2. Compare unrestricted real voltages on $[0,T]$, zero integral by $T$, and zero integral by $T+S$, with $S/T=1$ primary. Compare also the unrestricted maximizing waveform followed by uniform compensation. Hold out $T=0.2,2,5$, a half damped period, critical and overdamping. Examine the short-duration powers. Removing the zero-integral requirement may give a finite-energy pulse outside the finite-photon Fock model. Count both the resource and the initial preparation.
3. Start from a field action and audit the scattering poles, unitarity, conserved energy, preparation work and readout. Compare independent time evolution of the circuit with the projected optimum. Also reconstruct the maximal fraction from piecewise constant input bins, using separate quadrature and time refinements. Target absolute error $10^{-9}$ for ODE and identities, $10^{-5}$ at final bin resolution. Deliberately lose a port, reverse a sign and break the scattering balance. Treat the high-frequency limitation on the ground state or operator observables separately from coherent mean signals.
4. Define $\delta$ as the relative fractional shortfall from the unrestricted maximum. Test whether the least mean photon count at fixed energy grows as $\log(1/\delta)$ with coefficient proportional to the squared time integral of the normalized leading waveform. Test $\delta=10^{-1},\ldots,10^{-6}$, including the mean cost of the late pulse. Compare a logarithmic time kernel and positive frequency quadrature or rigorous integration bounds, aiming for $10^{-6}$ in dimensionless number per energy. Separately vary a physical low frequency cutoff. Reject the candidate on any counterexample to its lower bound or a bounded-cost construction in its stated nondegenerate, nonzero-integral regime. The degenerate control must be reported separately.
5. Prospective circuit check of the two achievable primary waveforms, one with $S=0$ and one with $S=T$, synthesized from their respective projected solutions. Use integrated outgoing power at both ports and an independent energy calibration. Design simultaneous 95% intervals for those two fractions with at most 0.01 absolute systematic error per mean and bounded scores in $[0,1]$ after calibration. Aim for total half-width 0.03. Record clipping, misses, timing jitter, voltage offsets, attenuator noise, parasitic loss and model bandwidth. No other case counts as a confirmatory test. A discrepancy challenges the linear source and measurement specification. A zero-integral digitized record alone is insufficient to establish an exact infrared property of the full line.

## Query record

28 December 2026 UTC. Scholarly index m528, m537, m542, m543, m559, m566, m578, m595, m600, m613 and m626. Web otherwise. Includes failed queries.

~~~text
m520  site:arxiv.org harmonic oscillator attached to string Lamb model scattering Wigner delay energy transfer point mass reflection pulse oscillator quantum field
m521  site:arxiv.org "Lamb model" oscillator string radiation elimination exact quantum Hamiltonian damping scattering ground state
m522  site:arxiv.org "harmonic oscillator" infinite string junction scattering resonant energy time delay finite pulse optimal loading
m523  site:arxiv.org "harmonic oscillator" transmission line resonator point scattering Wigner Smith delay energy stored exact wave packet
m524  site:arxiv.org scattering transmission line shunt LC resonant cavity oscillator exact wave equation transmission scattering time delay energy
m525  site:arxiv.org resonant cavity maximum energy storage time reversal finite duration incident pulse from one side time optimal coupling passive single mode resonator
m526  site:arxiv.org cavity photon single ended excitation maximum 50 percent time reversed photon absorption pulse shape finite duration asymmetric coupling
m527  site:arxiv.org optimal control finite-time loading damped harmonic oscillator controllability gramian maximal energy coupling time reversal resonator transient storage
m528  "maximum" "finite time" excitation energy of a resonator finite duration controllability Gramian cavity time reversal second order oscillator pulse shaping 50 percent
m529  site:arxiv.org atom waveguide single photon perfect absorption two sided 50 percent temporal pulse shaping 1d time reversal
m530  site:arxiv.org "Lamb" "oscillator" quantum radiation cutoff zero point momentum variance infinite string divergence damping renormalization
m531  site:arxiv.org exact single photon capture energy impedance matching pulse temporal cutoff zero area pulse oscillator optical resonator
m532  site:arxiv.org "Lamb model" "time reversal" control resonator string damping reachability observability wave
m533  site:arxiv.org scattering field "oscillator" damped cutoff nonrelativistic quantum model radiative damping time delay Wigner field energy generated Lorentz oscillator
m534  site:arxiv.org single photon broadband waveguide counter rotating exact harmonic oscillator energy detection non rotating wave transmission line positive frequencies
m535  site:arxiv.org electromagnetic pulses zero area finite energy single photon electric field constraint spectrum time band transmission line control cavity time reversal
m536  site:arxiv.org emission atomic quantum pulses energy zero area finite duration compact support single photon positive frequency localization tails
m537  point harmonic oscillator coupled infinite string model exact optimal absorption reversed emission finite duration wave signals maximal energy fraction zero area pulses
m538  site:arxiv.org "maximum transient" scattering energy passive cavity storage pulse shaping matched filter time limited controllability gramian optics energy absorption
m539  site:arxiv.org "oscillator" "transmission line" quantum capacitor point Shapiro scattering vacuum voltage fluctuations impedance single photon circuit QED ultraviolet
m540  site:arxiv.org zero area pulse "time reversal" oscillator energy loading mode matching maximum energy storage resonator optimal pulse time domain
m541  site:arxiv.org single photon finite pulse zero DC zero integral "time-reversal" waveguide resonator excitation quantum optical cavity time limited
m542  zero area optimal loading of resonator waveguide time reversal energy finite pulse passive second order resonant harmonic oscillator maximum stored fraction
m543  "zero area" "controllability gramian" optimal control pulse area constraint quantum optics field unipolar control zero net
m544  site:arxiv.org "zero-area" time reversed pulse optimal control harmonic oscillator absorption cavity control velocity constraint projection zero integral
m545  site:arxiv.org flux charge zero mean voltage pulse time reversal "transmission line" resonator electromagnetic excitation maximum energy finite pulse
m546  site:arxiv.org "zero area" optimal control pulse projection mean constraint field electromagnetic pulses area Pontryagin singular vector
m547  site:arxiv.org "zero-area" optimum coherent absorption single photon Maxwell finite time bipolar unipolar pulses cavity pulse
m548  site:arxiv.org "quantum" "transmission line" exact lumped element port Hamiltonian capacitance frequency response scattering modes divergence flux resistor series point dispersion oscillator
m549  site:arxiv.org "damped harmonic oscillator" "transmission line" Lamb model quantization exact coupling string energy zero point fluctuation linear network scattering
m550  site:arxiv.org quasilocal "waveguide" "quantization" Foster circuit Hamiltonian ultraviolet capacitance waveguide cutoff ultraviolet modes Lamb shift damping transmitted field
m551  site:arxiv.org microwave coherent radiation pulse photon number Fourier voltage wavepacket photon number integral zero area divergence time domain single-photon waveguide
m552  site:arxiv.org time limited electromagnetic pulses finite number photons low frequency divergence DC voltage pulse zero area electromagnetic memory optical pulses photon spectrum
m553  site:arxiv.org "unipolar" pulse "number of photons" infrared divergence electric field nonzero area
m554  site:arxiv.org "zero area" "photon number" pulse localized quantum fields pulse positive frequency photon number spectrum coherent state
m555  site:arxiv.org radiation soft photons memory infrared coherent state finite energy infinite number photons asymptotic memory electromagnetic pulse
m556  site:arxiv.org cavity "time-reversed" "energy" absorption optical resonator transients stored energy pulse duration optimal envelope rising exponential 2025 2026
m557  site:arxiv.org time reversed radiation "optimal" oscillator energy transfer waveform constrained short pulse Green's function integral energy load hertzian antenna
m558  "RLC" "maximum" "stored energy" time limited pulse optimum waveform transient antenna time reversed loading scattering time reverse damped oscillator finite duration
m559  finite horizon energy loading shunt LC transmission line two ports growing pulse time reverse oscillator waveguide Gramian finite photon number pulse
m560  site:arxiv.org "2307.14756" wave packets transmission line photon pulses zero flux area continuation 2025 2026
m561  site:arxiv.org "photonic description" short pulses transmission lines photon "DiVincenzo" Hilbert transform photon voltage
m562  site:arxiv.org "single-photon" "transmission lines" single photon energy density voltage square coherent pulse Hilbert transform circuit excitation compact strictly localized photons
m563  site:arxiv.org cavity optimal absorption "zero area" single photon realistic pulse shape strictly localized energy density positive frequency microwave LC transmission line
m564  site:arxiv.org "loading" transmission line LC circuit energy exact classical time reverse pulse bandwidth maximum energy oscillator Q switching fixed coupling
m565  site:arxiv.org lossless linear systems "finite horizon" controllability gramian time reversal maximum storage energy optimal input constraints zero net control
m566  "maximum stored energy" optimal input waveform "controllability Gramian" passive resonator time reversal pulse storage
m567  site:arxiv.org temporal coupled-mode time reversed excitation of optical resonator Heugel exponential energy efficiency asymmetric mirrors space mode finite pulse 2026
m568  site:arxiv.org short strictly localized single photon pulses Gulla Skaar Hilbert transform time domain positive frequency spacelike localized state
m569  site:arxiv.org localization "single photons" maximum probability time-limited pulses coherent state Hilbert transform strict localization wavepackets
m570  site:arxiv.org harmonic oscillator exact optimal load "time reversal" antenna stored energy time delay circuit finite duration pulses filter conjugate matched
m571  site:arxiv.org time dependent pulses scattered by an LC resonator oscillator transmission line oscillator charge radiation voltage point coupling exact energy
m572  site:arxiv.org "oscillator" string Lamb model quantum field "damped" infinite momentum variance ultraviolet cutoff Ford fluctuations bound variance bath
m573  site:arxiv.org voltage fluctuation variance high frequency divergence capacitor resistor harmonic oscillator ground state energy Lamb cutoff LC
m574  site:arxiv.org "oscillator" "thermal" momentum variance Ohmic logarithmic divergence position finite oscillator entangled environment zero temperature quantum Brownian motion
m575  site:arxiv.org "positive frequencies" "single-photon" energy density time-dependent scattering response compact support causal tail single photon wavefunction exact oscillator
m576  site:arxiv.org "finite duration" "optimal" incident pulse energy waveguide harmonic resonator time reversal finite time bound gramian matched filter
m577  site:arxiv.org optimal pulse absorption loaded lifetime optical resonator transient finite-duration optimization non exponential pulses chirp 2026
m578  "Lamb model" string attached mass coupled oscillator Brownian motion radiation optimum loading time reversal "single photon"
m579  site:arxiv.org zero flux pulse "field" photon quantization "wave packet" infrared "transmission line" orthogonal localization photon number 2026
m580  "Where are the photons in a transmission-line pulse" DiVincenzo time localized pulse dual photon spectroscopy 2026 transmission lines unipolar photon number
m581  "Where are the photons" pulses "Varvelis" bipolar circuit QED unipolar pulse finite photon number excitation single photon 2025 2026
m582  "Lamb model" "input-output" circuit transmission line scattering oscillator damper Hamiltonian Gardiner Yurke exact non-Markov shunt LC
m583  site:arxiv.org damped oscillator "string" "Lamb" incoming outgoing quantisation transmission line Gardiner Collett non-markov exact boundary conditions without rotating wave
m584  "Classical" "Lamb model" exact scattering Hamiltonian voltage quantization circuit arbitrary oscillator transmission line scattering input output Gough non Markovian
m585  "shunt" "transmission line" input output lumped resonator spectral density capacitance field exact voltage RLC analytic transmission line circuit
m586  "zero area" "compensating" tail pulse zero DC control optimum spectral pulse electric field half cycle weak tail zero energy
m587  zero area control pulses field zero constraint integral slow long pulse tail finite energy optimal pulses absorption "zero area" high energy cavity compensation temporal
m588  "controllability Gramian" "integral constraint" minimum energy finite time linear systems optimal control additive zero average projection
m589  energy optimal input waveform passive linear system maximum stored energy time reversed finite time controllability observability Gramian pulse response time limited
m590  site:arxiv.org quantum Brownian motion ohmic cutoff logarithmic divergence "momentum variance" fluctuation exact solvable oscillator Ohmic damping
m591  site:arxiv.org "quantum" circuit theory Caldeira Leggett transmission line capacitor voltage variance zero point LC resistor cutoff ultraviolet dissipative
m592  site:arxiv.org Fano impedance matching time reversal optimal pulse resonator RF coherent absorption virtual critical coupling 2026
m593  site:arxiv.org exact field theory Lamb model real oscillator quantum string stationary incoming outgoing scattering matrix oscillator harmonic string Hamiltonian off resonance delay energy
m594  site:arxiv.org "controllability gramian" maximum eigenvalue energy reachability control time finite horizon control input unit norm LTI system
m595  site:arxiv.org finite-time passive quantum linear systems perfect state transfer time reversal zero dynamics observability grammian finite horizon optimal input wave function
m596  site:arxiv.org capture of itinerant photon finite-time quantum memories "Gramian" optimal pulse passive quantum linear system Yamamoto 2026
m597  site:arxiv.org single photon control linear quantum passive systems energy storage finite-time Gramian optimization pulse shape stored energy
m598  site:arxiv.org quantum feedback network lossless transmission line circuit non-Markovian conservative oscillator Lamb model Hamiltonian quantization Gough modes
m599  site:arxiv.org fundamental limit "time-reversal" "energy storage" passive systems Wigner delay wavefront focusing arbitrary pulse optimal excitation transient wave equation resonance 2026
m600  infrared photon cost optimal loading resonant cavity waveguide arbitrary zero area pulse trailing tail soft photons logarithmic mean photon number efficiency gap optimal waveform
m601  "compensating" "photon number" "unipolar" coherent pulse infrared divergence temporal pulse opposite areas infrared photon logarithm pulse duration
m602  site:arxiv.org "unipolar" "photon number" long compensation field "logarithmic" pulse infrared divergence memory pulses
m603  site:arxiv.org soft photon number bound logarithmic duration fixed energy electromagnetic memory coherent states adiabatic switching minimizing radiation
m604  site:arxiv.org finite energy pulses logarithmic infrared photon number coherent soft photons asymptotic electromagnetic memory finite time detector switched on off
m605  site:arxiv.org "infrared divergence" "photon number" long switching pulse packet unipolar net electric field time delay compensation coherent photons
m606  site:arxiv.org "finite mean photon number" time localized pulse energy DC area pulse bound compensation field transmission line control
m607  site:arxiv.org finite time pulse "photon number" soft photon dressing lower bound optimization coherent photon memory infrared regulator
m608  "short time" "controllability Gramian" small time eigenvalues expansion orders energy powers small t linear systems Brunovsky
m609  site:arxiv.org small time control eigenvalues of controllability Gramian small eigenvalues constants determinant asymptote powers t minimum energy controls
m610  site:arxiv.org control cost harmonic oscillator zero area electric field constraints short pulses time energy inverse cubic
m611  "zero area" integral constraint "harmonic oscillator" short pulse energy absorption few cycle bipolar half cycle field scaling duration square
m612  site:arxiv.org zero area THz pulse "harmonic oscillator" classical control half cycle pulse energy absorption duration scaling
m613  soft photons quantum communication transmission line localized voltage pulse photon number cost optimum finite photon budget logarithm soft photons Diósi long compensation pulse
m614  site:arxiv.org "memory" soft theorem photon number "logarithm" soft photons "finite time" pulse compensation infrared divergence
m615  site:arxiv.org minimization spectral norm fractional Sobolev negative half nonzero mean approximation zero mean energy cost logarithmic critical pulse Hilbert transform spectral interpolation
m616  site:arxiv.org optimal control causal compensation pulse memory energy infrared cost photon number critical H minus half logarithmic divergence pulse
m617  site:arxiv.org field pulse "long tail" area theorem low energy infrared divergence energy integrated electric field photons zero area
m618  site:arxiv.org Born approximation pulse "logarithmically" "number of photons" memory nonzero time integral field universal soft photons
m619  site:arxiv.org coherent classical radiation memory divergence soft photons number as frequency cutoff infrared profile memory log divergence lower bound charge nonzero area energy
m620  "Where are the photons in a transmission-line pulse?" "ln" kernel Erratum correction Eq (38) Varvelis negative sign
m621  "Where are the photons" site:pmc.ncbi.nlm.nih.gov Varvelis pulse logarithm beta bipolar number
m622  site:arxiv.org "Varvelis" photonic "ln" "photon number" bipolar pulse correction minus sign Eq. 38
m623  site:arxiv.org "transmission-line pulse" "bipolar" 2026 DiVincenzo quantization pulses noisy infrared logarithm correction mean number photons
m624  "harmonic oscillator" "logarithmic" "momentum" "cutoff" quantum Brownian motion zero point variance ohmic heat bath
m625  site:arxiv.org "logarithmically" "momentum" "Ohmic" cutoff variance momentum harmonic oscillator exact quantum Langevin equation
m626  site:arxiv.org infrared logarithmic lower bound photon memory cost approximating finite time control signal pulse spectral null compensating time tail waveform energy constrained
m627  site:arxiv.org "minimum photon number" electromagnetic pulse approximation optimal photon energy infrared divergence zero flux coherent states bipolar time-frequency signal
m628  "Gramian" reachability unit ball maximal energy maximum eigenvalue finite time reachability optimal linear system input L2 projected constraints control
m629  site:arxiv.org "photon" "logarithmic" infrared energy regularization memory soft infrared coherent states zero area radiation Fourier transformation logarithm finite photon number problem
m630  site:arxiv.org "finite" "mean photon number" "Varvelis" transmission line 2026 short microwave pulses photon number constraints
m631  "zero integral" "optimal control" harmonic oscillator resonator time reversal pulse zero DC voltage area optimal loading finite horizon oscillator energy maximum
~~~

## Follow-up on the tied example

After the half-period control at revision 447a8e0 gave the same maximum, screen a narrower question before generalizing. Can equality also occur away from a half period? Compare the singular values and the integrated response column for critical damping, overdamping and two additional underdamped ratios, including offsets of 0.1% either side of one half period. Check the identity on normalized matrices at $10^{-10}$ absolute precision. This is an exploratory subcase of the Gramian comparison above. The same prior references apply. No further hypothesis about a new resonance is assumed. Web queries on 28 December 2026 UTC except scholarly search m637.

~~~text
m632  "zero area" optimal pulse exact equality half period harmonic oscillator maximizing stored energy control bipolar damped LC
m633  "finite time" Gramian "half period" two equal eigenvalues damped oscillator control zero mean input equal energy loading resonator
m634  "controllability gramian" damped harmonic oscillator explicit eigenvalues time reversal pulses optimal rotation half period energy reachability matched filter
m635  site:arxiv.org exact eigenvalues harmonic oscillator controllability Gramian damped force half period zero average constrained reachability
m636  site:arxiv.org half cycle control pulses zero integral time reversed resonant oscillator loading cost energy zero-frequency projection shell
m637  site:arxiv.org second order systems controllability oscillator energy optimal transfer bipolar pulse integral zero time reversing damping finite time phase equal maxima degeneracy
m638  "harmonic oscillator" "zero mean" optimal pulse area control gramian storage energy half period singular direction finite time free emission
m639  unipolar microwave pulse integral zero equality absorption resonator damped half cycles pulse optimal threshold zero area oscillator phase extremal
~~~
