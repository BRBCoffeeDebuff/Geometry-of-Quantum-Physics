# 27G · How much action must a counting wheel store?

28 December 2026 UTC · [Source 2004af7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2004af714767b5a85fab7e31a3df6271c83c7683) · [Why try a wheel?](halves.md)

## Claim and screen

Could one angle advance in proportion to accumulated action, giving both the probability of the first mark and a unit delivered at each full turn? Compare pulses of one and two units. Extend the balance to a detector of arbitrary complexity with a bounded local store. Ask for the least storage for a given record, the sharp discrepancy in complete record laws and a test robust to missed marks. The unit of action and the classical incident flux profile are inputs.

* [Khrennikov, J. Mod. Opt.](https://doi.org/10.1080/09500340.2012.656718), [§3, Eqs. 24–31](https://arxiv.org/pdf/1105.4269#page=9) integrates signal energy up to a calibrated threshold and estimates long-run rates. [Related Physica A article](https://doi.org/10.1016/j.physa.2013.09.009), [§3.1](https://arxiv.org/pdf/1212.0756#page=5), uses stochastic field hitting times. Fixed incident profiles, exact balance and complete within-pulse histories are substantial additional restrictions here. [U'Ren et al., PRA 72, 021802](https://doi.org/10.1103/PhysRevA.72.021802), [Eq. 2](https://arxiv.org/pdf/quant-ph/0412184#page=2) compare two monotone detector responses after a split. [Earlier two-photon test](../TemporalPaths/action.md) concerns arm occupations and coherent reversal. Here one local counter may have memory.
* A uniformly shifted comb is established **systematic sampling**. [Douc, Cappé and Moulines, ISPA 2005, §§2.4 and 3.4](https://arxiv.org/pdf/cs/0507025#page=3) link samples with a common offset and emphasize dependence. [Moser and Lunglmayr, preprint §3.2, Eq. 14 and Theorem 1](https://arxiv.org/pdf/2305.05772#page=7) bound the integrated error of a threshold spiking device. [Heide et al., research report 04 (2011), directly following Eq. 2.2](https://pure.au.dk/ws/files/44177246/imf_thiele_2011_04.pdf#page=5) use the range of the unconstrained balance as minimum storage when supply matches demand.
* [Díaz Camacho et al., manuscript Eq. 2](https://arxiv.org/pdf/2109.12049#page=1) derive binomial counting probabilities for a number state undergoing spontaneous emission, citing Mandel and earlier variants. Compare our arbitrary fixed single mode using ordinary ideal photodetection. An incoherent pair in different modes can have different statistics.
* [Paltani, A&A 420, 789 (2004)](https://doi.org/10.1051/0004-6361:20034220), [Eqs. 1, 2 and 4](https://arxiv.org/pdf/astro-ph/0403186#page=2), give the Kuiper statistic, photon timing application and exact small-value distribution from Stephens, Biometrika 52 (1965) 309. See also the [Chandra source catalog release 2 paper, table entry kp_intra_prob](https://arxiv.org/pdf/2407.10799#page=10) for later astronomical use. Here the statistic would indicate **physical storage** under an explicit conservation hypothesis. Neither its distribution nor its use on photon times is new.
* Followed references across photon counting, analog integration, sampling, buffer sizing and circular statistics. Did not locate the exact combination of a per-record action budget, attainable distance from a single-mode number-state distribution and a guarded time-separation test. Search was partial, with limited access to some originals and subsequent citations. No priority claim.

## Comparison fixed before calculation

1. Assume positive deterministic incoming flux of total $n$ units, single carrier, cumulative coordinate $x$ from 0 to 1, no external charging, unit releases at marks, and no other exit for action. Work in the narrowband envelope model. A wheel starts at a uniform fraction of a turn. Compare all mark times with the ideal single-mode $n$-excitation quantum law and with classical independent uniform thresholds when total $n$ is given. Test causal continuations with identical initial classical flux. Vary starting angle, store size $B$ and source information. Check if the phase law sets the unit itself.
2. Seek a necessary and sufficient bound for a store with arbitrary initial level possibly correlated with the detector seed. Try the range of the integrated imbalance including both sides of every jump. Compare the feasible mass to the known finite Kuiper formula, including $n=1,2$ and $1\le B\le2$. Distinguish a causal emulator given $n$ from an unknown-total detector and from a state with independent or fixed initial level.
3. Compare exact formulas at $B=1,1.25,1.5,1.75,2$ with at least 200,000 draws per $n=2,3,4,8$ using seed 270700. Independently solve linear storage constraints on representative records including coincident and near-endpoint cases, tolerance $10^{-10}$. Compare with a direct, step-refined accumulation on shaped flux. Use prescribed pulse $x(t)=3t^2-2t^3$ on the unit interval. Include a biased angle, fixed thresholds and a held-out $n=5$. Report statistical discrepancy separately. No independent-trial interpretation of mesh points.
4. A **single** prespecified test of a store of at most 1.5 for two units. Score a launch only if exactly two marks are recorded and their measured cumulative fractions differ by strictly between 0.05 and 0.23. Other launches score zero. This short interval is deliberately one-sided so missing other records or dumping unused action cannot help the store. Compare 10,000 launches per simulation for a wheel, independent quantum times and a large-store emulator. Simulate no more than 1% contaminated launches with vacuum, one or three in the input. Use 80% independent marking efficiency, dark mean 0.001 per gate, uniform jitter ±0.005 in fraction, nonparalyzable recovery 0.02 in fraction, seed 270701. Keep 0, 1, 2 and higher counts. Test a deliberate failure with externally supplied energy. Use a flat pulse for the hardware example.
5. For one fixed experiment allow probability of a bad source launch up to 0.01, extra electronic marks up to 0.002 and calibration failure up to 0.003 per launch. On good launches bound the error of each fraction by 0.01 and the two separated mark efficiencies below by 0.79 each under independent loss. Require full recovery by a separation of 0.04. Give conservative one-sided 99% rejection and 95% power requirements including these errors. Audit narrowing the timing gate, saturation, auxiliary energy, finite time resolution and dead time. No estimation of the store size from the same data. No postselection or claim about an actual measurement.

## Search log


~~~text
m2574  phase accumulator photon detector action energy integrate fire classical model photon counting quantization rotating phase threshold semiclassical Born rule
m2575  "photon" "integrate-and-fire" classical field threshold detection counting energy light anticorrelation beam splitter
m2576  Born rule "integrate and fire" photon detection classical threshold PCSFT energy accumulation periodic reset long term count photon statistics
m2577  cumulative intensity "photon" "systematic sampling" normalized distribution threshold model antique semiclassical detection accumulator deterministic counts
m2578  threshold detector photon counting first passage classical field accumulation energy detection Grangier anticorrelation Khrennikov click probability semiclassical
m2579  classical quantized detector deterministic threshold photon absorption random phase semiclassical counter integrated flux no photon energy conservation pulse
m2580  photon counting semiclassical model stationary random threshold periodic random offset quantization shot noise photocount number variance antibunching exposure
m2581  phase accumulation threshold deterministic photon counting classical model hidden energy stochastic Planck detector initial offset photon
m2582  "Born rule" random offset cumulative distribution energy threshold PCSFT integrate and fire stochastic electrodynamics detection photon splitter
m2583  threshold detectors random threshold levels classical electromagnetic field photon counting statistics classical deterministic detector time of click Born quantum optics
m2584  photon counting detector bounded hidden energy reservoir cumulative classical field detection energy conservation anticorrelation double clicks beam splitter semiclassical
m2585  optical pulse "Fock state" temporal photon statistics counting process time distribution cumulative integrated photon flux binomial conditional photo detection counts
m2586  multiphoton Fock pulses "arrival times" counting independent samples distribution output photodetection times fixed photon number temporal modes
m2587  distinguishing Fock state pulses identical mean intensity first temporal segment early detection quantum optics state reduced density
m2588  "photon counting" "integrate-and-fire" quantum optics random phase detection
m2589  "quantum mechanics" "threshold" energy accumulation detector photon "Born's rule" stochastic process counting time
m2590  "systematic sampling" "photon" accumulation classical threshold detector photon counting model
m2591  systematic sampling survey floor ceil N p cumulative distribution counts variance particle filter resampling stratified residual resampling Eq Douc Cappe
m2592  systematic sampling variance resampling empirical particle filters cumulative mass variance bound number offspring nearest integer sampling randomized rounding
m2593  integrate and fire firing rate floor bounded discrepancy Alexiewicz norm spike time coding threshold Moser 2024
m2594  integrate and fire quantization bounded discrepancy floor spike translation invariant uniform initial potential dithering network calculus token bucket
m2595  Khrennikov threshold detection classical random signals Born rule integrate threshold detection resetting dead time energy model Khrennikov Grangier measurements DOI
m2596  classical fields energy threshold detectors Born probabilities classical fields hitting times Khrennikov critique antibunching classical detector model Calmet
m2597  quantum optics photo count for Fock state short time interval binomial arrival times iid distribution counting statistics reference finite pulse N outputs
m2598  Fock pulse number photon counting binomial statistics density arrival time joint detection wave packet photons Fock state counting process order statistics
m2599  temporal photon counting distribution Fock state N wavepackets time bins binomial detection probability arrival photons joint probability distribution pulse
m2600  photons "Fock" "binomial" detection temporal probability aperture Mandel semiclassical number count factorial moment single mode temporal shape
m2601  two photon Fock wavepacket binomial split time bin photon counting experiment arrival histogram photon number resolving pulse
m2602  single-photon counter detector classical field causality time signal history identical Fock state local mean photon number discrepancy energy
m2603  energy reservoir classical photon detector semiclassical no-go theorem energy conservation accumulation classical detectors anti coincidence time model critiques
m2604  classical model deterministic photon detection energy over time threshold photodetection quantum wave model Planck capacitor detector count
m2605  photon counting "classical fields" threshold detection "dead time" detector loophole unquantized radiation indivisibility Marshall Santos discrete detector
m2606  Fock state photon counting number of arrivals antenna time dependent counting distribution "binomial"
m2607  Kuiper statistic distribution n empirical bridge maximum minimum uniform order statistics range finite sample Stephens exact formula
m2608  Kuiper statistic circular uniform discrepancy minimum initial storage finite dam buffer restricted cumulative arrivals deterministic service fluid queues fixed time horizon
m2609  "Kuiper" test photon arrival time distribution uniform Poisson event timestamps folded uniform time astro photons Paltani detection
m2610  "Kuiper" statistic photon counts quantization uniform empirical distribution photon number Fock time-resolved detection energy constraints
m2611  "Kuiper statistic" queueing storage range empirical process uniform order statistics energy storage capacity optimal initial charge
m2612  "Kuiper statistic" "buffer" lossless energy harvesting arrivals counting process range Kolmogorov circular uniform sample path
m2613  "range" maximum cumulative difference minimal battery capacity optimal initial state of charge sizing energy storage theorem maximum cumulative net load minus minimum
m2614  energy harvesting sample path quantized arrivals queue maximum cumulative surplus range buffer probability uniform epochs fixed n arrivals capacity
m2615  "Kuiper" "photon counting" classical detector model energy conservation threshold detector bounded reservoir
m2616  "name" Kuiper distribution exact simple algorithm 2023 finite n formula Paltani Stephens small z values finite sample scipy astropy method
m2617  "Kuiper" statistic exact distribution empirical process small values n^(1/2) V corrections Stephens Yigit Seyhun finite pdf CDF probability uniform sum
m2618  "Kuiper" statistic storage time photodetection shot noise count energy discrepancy causal field pulse count histories Fock photon arrival
m2619  "Multiphoton Emission" Diaz Camacho 2109.12049 doi Nature photon counting
m2620  photon detector model circle drive quantizer order statistics hidden energy photon arrival times violation semiclassical photon counting energy conservation indivisibility "classical" optical photodetection
m2621  "energy storage" classical radiation continuous field photoelectric effect detector minimum accumulation time photons observed short laser threshold finite energy reservoir theories experimental
m2622  "Kuiper" statistic "fixed number" arrival times conditional uniform energy storage process capacity size minimum integrated energy finite lossless classical demand battery
m2623  "statistics" Stephens 1965 "Kuiper" exact DOI Biometrika Kolmogorov circle
m2624  systematic sampling versus multinomial resampling "Kuiper" bound circular discrepancy distribution regular spacing
m2625  "Kuiper statistic" "threshold" photodetection photon arrival time interval test finite reservoir hidden action flux continuous wave integrated energy stochastic hidden variables
m2626  "Kuiper" "storage" packet regulator fluid model bounded energy photon emissions quantizer discrepancy battery capacity arrival times photodetection poisson optical counting
m2627  minimum battery capacity "maximum" "minus" "minimum" cumulative power difference energy storage battery swing sizing perfect foresight analytic formula cyclic lossless
m2628  "capacity" range cumulative difference maximum minimum storage sizing lossless reservoir energy mismatch battery generation demand analytical solution
m2629  "interval discrepancy" point process "Kuiper" photon detection count bounded buffer spike process threshold model survey
m2630  "classical" light "reservoir" radiation detector discretization energy photoelectric classical alternative quantum photocounts Fock threshold double click
m2631  "Kuiper" "photon" "reservoir" radiation energy maximum current timing sample distribution photocount hidden energy budget circle reset
m2632  "Multiphoton Emission" Díaz Camacho "Physical Review" 2022 photon counting wave packets photon arrival times delay statistics
m2633  "photons" time distribution "two-photon Fock state" same mode detection photo counts experiment time measurement conditional photon pair arrival photons photon-number-resolving
~~~
