# 90L · Does a passive absorber need a separate timer for every window?

2 January 2027 UTC · [Source 3567bbcf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3567bbcf54cf0816f37d26f31e3f432c44270eec) · [Plan](../RESEARCH_PLAN.md)

## Physical question and overlap with prior work

Can a passive classical system with one absorption variable, one heat store and one threshold reproduce the [90J](everytable.md) counterexample? Test it without electronics that recognize individual time windows. Compare a linear absorber and a saturable absorber with finite recovery. Check the distinction between a fixed energy at a threshold and a fixed amount of incident action.

* [Macke, Razdobreev and Ségard, 2017 manuscript, Eqs. (2)–(4)](https://arxiv.org/pdf/1704.02820#page=3) give the population rate and the stationary saturation law. Their references 12–19 cover earlier rate models and intensity-dependent pulse delays. We take the same population equation at a prescribed local intensity in a lumped element. We assign an energy to the filled fraction and track released heat, without using the pulse propagation equation as a lumped transfer function.
* [Perera et al., §3, Eq. (1)](https://arxiv.org/pdf/astro-ph/0610580#page=6) discuss thermal balance with bias and heat links. We use a passive linear cooling link in the small temperature range model. [Selmi et al., Figs. 2–4](https://arxiv.org/pdf/1510.07853#page=2) demonstrate summation of subthreshold pulses in an active micropillar laser with saturation. [The subsequent VCSEL experiment](https://doi.org/10.1038/s41598-020-62945-5) also concerns temporal integration. A pumped spike and a passive crossing have different energy budgets.
* The [90J screen](everytable-protocol.md) covers finite count assignments and optical energy thresholds. The question left here is whether ordinary nonlinear absorption can implement every one of those assignments, with the same receiver on both outputs. Examined public copies, references and indexed subsequent work. The full text at arXiv:2411.01968 did not load. This is no priority claim.

## Comparison before calculation

Use the three balanced mixtures and 33% direct route in 90J, no postselection. For pulses of constant power over each slot of duration $\Delta$, use incident energy $E_k$ in units of one input's calibrated energy. The linear model puts input power in a store that cools exponentially. The saturable model fills a layer with rate proportional to power times the available fraction. It relaxes into the store. Track transmitted power, energy in the layer, heat retained and loss to the bath. An ideal nonloading readout latches the first heat crossing. Reset only by waiting and clearing the flag. Do not charge the light for unspecified readout work.

Try ten equal slots. Use layer relaxation time $0.01\Delta$, heat relaxation time $500\Delta$, saturation energy per slot $S=B/100$ for the 90J lower bound $B$ on nonzero bins. Use one value of $B$ from the weakest of the registered matrices, and one heat threshold $9.4S$ for **all** matrices. Allow $0.04S$ initial heat and any initial filling. Try a dark slot in every position and test leakage into that slot. Compare with no saturation, rapid cooling, delayed recovery and complete darkness. Hold back a complex input coherence matrix. Use seed 90012. Rebuild the source independently. Check all 256 words per matrix. Use closed time steps and a separate implicit ODE integration for selected transitions with dimensionless error below $10^{-7}$ and conservation to $10^{-9}$ relative to total input energy.

Before interpreting counts, require a margin of $0.1S$ to the heat threshold for the good cases. Measure the size of the heat store at firing and the whole incoming energy. Check the fixed amount separately after a change of carrier. If the [90G photon table](threequiet-records.csv) can be copied exactly, no count sample size suffices for that comparison. Give a separate calibrated waveform test. This is a constructed passive model and feasibility calculation, with no actual material parameters assumed.

## Search log

~~~text
saturable absorber instantaneous intensity absorbed power I/(1+I/Isat) photothermal calorimeter threshold bolometric response pulse heating fluence power nonlinear absorber pulse width recovery time bolometer model
site:arxiv.org saturable absorber fast slow recovery equation instantaneous absorption coefficient time dependence two level saturation pulse intensity recovery differential equation
site:arxiv.org superconducting photon detector thermal threshold leaky integration single photon bolometer energy resolution lumped model time dynamics thermal relaxation photon detection pulses
site:arxiv.org saturable absorber optical AND gate coincidence nonlinearity saturable detector temporal recognition pulse sequence saturation photonic integrate and fire temporal pulses selective receiver
"saturable absorber" "integrate-and-fire" optical pulses threshold cavity energy storage pulse bursts firing detection response coincidence detectors logic spike
classical optical saturable absorber responding every pulse threshold energy coincidence linear passive detector Hong Ou Mandel click threshold nonclassicality weak classical violation phase sensors saturation
"saturation" "classical" Hong Ou Mandel threshold multimode detectors nonlinear detection loophole fixed energy classical pulse resolving bins wave classical coincidence 2026
nonlinear optical detector response coincidence saturation calorimetric detector ultrafast optical AND gate multipulse threshold absorption correlation nonlinear spectroscopy thresholds photonics time bin statistics
"Hong-Ou-Mandel" "saturable" coincidence photon bunching classical fields nonlinearity receiver monotonic detection loophole temporal saturation threshold time bins proof convexity counter
site:arxiv.org "saturation intensity" "absorption coefficient" "saturable" graphene nonlinear absorption power vs intensity fitted equation one over 1 + I optical laser nonlinear transmittance
site:arxiv.org "saturable absorber" bleaching "recovery time" rate equation saturation power time dependent pulse propagation absorber two level dynamics simplified equations rate
Kartner MIT pulse laser saturable absorption slow fast rate equations q saturation power fast saturable absorption sech
site:arxiv.org bolometer time domain thermal model energy balance equation optical input power thermal conductance P(t) decay time constant linearized microcalorimeter exponential relaxation detector TES
site:arxiv.org bolometer "thermal" heat capacity "absorbed power" relaxation differential equation time response heat conductance C dT/dt absorbed photon pulse bolometer detector threshold
site:arxiv.org "saturable absorber" "saturation intensity" two level bleaching model time response α(I) saturation transmitted optical power relaxation saturable absorber slow light
site:arxiv.org saturable absorber slow light rate equation population transmission intensity time constant bleaching Selden Macke Segard
~~~
