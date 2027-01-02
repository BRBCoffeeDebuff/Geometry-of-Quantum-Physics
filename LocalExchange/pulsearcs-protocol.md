# 90F · How much of a pulse history may the counter keep?

2 January 2027 UTC · [Source 5a69b6c1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5a69b6c1d5e4a373fc87c5dd59feb0f1a2f597ea) · [Plan](../RESEARCH_PLAN.md)

## Prior and smallest question

Keep the [90E mixer and direct control](dimroute.md). The same incident field is compared at all settings and the two outputs have a common time coordinate. Allow the double response to be an arbitrary coordinatewise increasing function of the two *lists* of temporal-bin energies, including the preassigned thresholds of [90C](quarterflags.md). The list of bins the response sees must be specified. Seek a guarantee for all such functions. Does high mode selectivity or large overlap suffice? Can a weaker phase constraint than identical shapes work? Can the result be checked without resolving all hidden phases when the number of bins is known?

* [Raymer and Banaszek, 2020 manuscript §§2–3, Eqs. (11)–(12)](https://arxiv.org/pdf/2008.09280#page=5) define temporal-mode discrimination using a filter's singular values and separate it from throughput. [Reddy et al., Phys. Rev. A 91, 012323 (2015)](https://doi.org/10.1103/PhysRevA.91.012323) examine multistage sorting. [Bhattacharjee et al., August 2026 preprint, Figs. 2–4](https://arxiv.org/pdf/2608.12544#page=5) demonstrate coherent filtering for remote preparation. These are prior work on mode selection. A large leading singular value and a small unwanted transmission do not by themselves specify a response to the weakest output bin.
* [Agne et al., manuscript Eqs. (5)–(10)](https://arxiv.org/pdf/2004.11259#page=3) treat temporally modulated classical inputs and time-dependent coincidence correlations. [90C](quarterflags-protocol.md) through [90E](dimroute-protocol.md) record the classical phase controls, threshold and reconfiguration precedents. Our statistic is the unconditional signed count in 90E. A phase spread refers to a single classical field history and to **every** relevant bin, including low-intensity ones. Integrated first-order coherence and a per-pair timing reference are different measurements.
* Screened the physical names, temporal-mode kernels, angular coverings and indexed subsequent work. The finite counting argument is elementary. Public versions and available references only. No priority claim for phase filtering, beam splitters or angular coverings.

## Test before extending

Study $m$ full settings equally spaced on $[0,\pi)$ with fixed port order. If local relative phases modulo $\pi$ fit into $K$ arcs of half-width $h$, try clearance $R=\max(0,\lfloor(m-1)/K\rfloor\pi/(2m)-h)$ and sharp transmission $\sin^2(R)/2$. Test necessity with an explicit threshold counterexample above the limit, including at zero clearance. Check the geometry by an independent finite covering search, direct complex pulse mixing, opposite signs, unequal amplitudes, zero bins, held-out $m=17,K=3$, and an imperfect common filter with second singular value tending to zero. Keep all failed controls. Tolerance $10^{-9}$ on exact identities, seed 90006.

Compare two illustrative designs, counting all trials with the [90E signed score](dimroute.md). First use four full settings, one arc of half-width 0.025 and 40% direct transmission. Then use seven settings, two arcs of half-width 0.02 and 15% direct transmission. In both allow phase error 0.01 radians and per-port power error 0.005 times half the incident total **in each bin**. Nominal matched photon efficiency 0.70 includes all loading and filtering losses, independent dark probability 0.0001 each, mean upward score bias at most 0.00005 conditional on each past. Allocate 0.005 per design with evidence threshold 200. Forecast fixed-end power at 2,000 and 30,000 attempts respectively. Check whether each exceeds 90% for the matched example and stress a 1% loss of squared overlap. No apparatus is assumed to meet these tolerances.

## Search log

~~~text
"temporal mode" filtering quantum pulse gate rank one Green function arbitrary input nonideal selectivity time ordering Reddy Raymer realization temporal modes in quantum optics
site:arxiv.org "temporal-mode" filter "selectivity" frequency conversion mode selective temporal mode interferometry quantum pulse gate 2025 2026 sorting efficiency crosstalk
site:arxiv.org photon storage cavity readout temporal mode selectivity arbitrary release pulse shape mode filtering single mode memory temporal finite duration photon shaping
Hong Ou Mandel bound arbitrary classical threshold detector time-resolved pulse shapes time bins monotone detector response classical fields conditional click inequality phase switch visibility quarter turn
"Hong-Ou-Mandel" temporal filtering classical fields arbitrary threshold time-dependent detection loophole nonclassicality interference modal filtering pulse shape gating quantum pulse gate
phase control random classical light HOM time-bin anticorrelation detection hidden variable models threshold optics bright pulse timing arbitrary histories monotone response
temporal mode projection selectivity rank one filter high-order modes detection conditioning time resolved temporal coherent mode filter incompatible amplitude fluctuations Schmidt purity Hong Ou Mandel interference
detector independent click classical nonclassicality in multimode interference time bin intensity threshold monotone response loophole classical temporal shaping nonclassical witness
"phase" "Hong-Ou-Mandel" time resolved multimode residual phase classical light interference temporal phase dependence non-classical classical threshold coincidence power statistics narrow spectral phase difference
"Hong-Ou-Mandel" arbitrary temporal modes detector response temporal bins nonclassicality criterion classical light time-resolved interference coincidence detector thresholds Malus inequalities temporal mode filtering pulses
upper bound violation postselection classical detector response distinguishability Hong Ou Mandel frequency time bin resolved detector filtering classical thresholds phases independent settings no-click optical inequality
site:arxiv.org circular arc covering maximum gap equally spaced points angular width dispersion covering number phase window lengths max min absolute correlation finite phase settings optical beamformer phaseless measurements
"Hong-Ou-Mandel" multiple time slots time-resolved switching relative phases classical simulation maximal phase range multimode threshold gate lower bound optical nonclassicality direct detection
site:arxiv.org zone conjecture cover circle equal arcs spherical zones plank theorem orthogonal directions simultaneous discrete polarization settings
phase resolved measurement classical wave relative phase between two pulses unbalanced visibility spectral temporal phase SPIDER direct spectral characterisation local heterodyne quadrature self referencing residual phase bandwidth
mode filter selectivity worst case optical pulse modes normalized output purity trace norm operator error detector postselection discontinuous arbitrary weak residual 2026 pulse gate temporal modes
site:arxiv.org temporal mode filter efficiency discrimination Raymer Banaszek coherent time frequency filter 2020 optics express DOI
phase interval uncertainty circle finite covering discrete points arc radius equally spaced worst case optical "phase" response optical tomography time bins classical nonclassicality
site:arxiv.org bounded error pulse modes postselection optical filtering near unity HOM overlap probability waveform difference weak tails detector time resolution classical correlations multimode response
~~~
