# 26H · Can a quiet mode still see the photon?

28 December 2026 UTC · Input [5e176c8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5e176c81e23fac85143380e709bf24b341ecb7c1) · [Unrestricted test](local.md) · [Noise cost](quiet.md).

**Claim for review.** Audit the physical mean frequency of the positive interval-frequency packet proposed in 26E. For the specified chiral photon and a single balanced oscillator with a nonempty-number reading, determine what fraction of the 26E leading optimum survives a finite multiplier on the logarithmic frequency cost of 26G. Ask whether a hard sign constraint or control of the edge of the time gate changes the result. No claim for arbitrary instruments with an undefined energy budget.

## Prior results

* [26E sources](local-protocol.md) include the local measurement bound of Falcone and Conti, Eq. 8, and the thermal number law for a spacetime diamond in [Su and Ralph, PRD 2016, Eqs. 6–8](https://arxiv.org/pdf/1507.00423). [26G sources](quiet-protocol.md) cover energy bounds and ordinary Fourier localization. [Kattemölle and Freivogel, JHEP 2017, Fig. 1 and §1](https://arxiv.org/pdf/1707.04954) study the trade-off between localization and purity of Gaussian wave packets. Optimizing one-particle sensitivity with a fixed false-alarm budget is a different trade-off.
* [Maldacena and Susskind, Fortschr. Phys., text after Eq. 5.4 and footnote 11](https://arxiv.org/pdf/1306.0533) discuss infinite Minkowski energy for boost-invariant states. A wave packet need not be boost invariant. [Foo et al., NJP 2020, Eqs. 45–49 and Fig. 6](https://arxiv.org/pdf/2004.07094) study radiated energy from a finite-lifetime mirror. A Gaussian **in the stretched coordinate** like their Eq. 47 is smooth at the gate edges. Taking only the positive half of its transformed spectrum is a different operation. Our question concerns the actual mean frequency of the normalized creation vector of one selected mode. We draw no conclusion about the whole mirror's flux or the convergence of an unrelated detector response.
* **Nearest mathematical solution.** [Carvalho Corso, Complex Anal. Oper. Theory 2026](https://doi.org/10.1007/s11785-026-01997-3), [preprint Thms. 1.3, 1.5 and 1.6](https://arxiv.org/pdf/2407.10117), gives sharp three-lines interpolation, its optimizers and a weighted version with bounded weights bounded away from zero. [Akopyan, Sb. Math., abstract](https://doi.org/10.1070/SM8952) and [2020 generalization, abstract](https://journal.imm.uran.ru/node/760) treat weighted boundary norms and optimal recovery in more general domains. [Grabovsky and Hovsepyan, CPAM, Thm. 2.7](https://arxiv.org/pdf/1812.05715) give a sharp boundary continuation comparison. Treat Poisson interpolation and construction of extremizing moduli as prior methods. An unbounded weight here has integrable logarithm under harmonic measure. We must justify the physical reduction, the simultaneous constraints and implementation by a limiting sequence of actual balanced current modes.

Searched by mirror and accelerated-frame detectors, energy divergences, uncertainty and finite bandwidth, local QFT hypothesis testing, sharp analytic continuation and weighted strip estimates. Checked earlier and later works by cited title and topic. Public records are incomplete. The direct arXiv PDF of the detection dissertation 2210.04089 was unavailable. One Math-Net full-text link redirected, so the Akopyan comparisons use abstracts only. No claim of priority.

## Frozen comparison

1. Keep the vacuum, photon, clock units, geometry and current of 26E. Let $d\to0$ denote a small upper vacuum probability, $a=\log(1/d)/(2\pi)$, $L=R\bar\omega/a$. The observable is the nonempty probability of one canonically balanced, time-limited mode on that photon. The budget refers to the mean physical angular frequency of its normalized raising excitation. Compare to the leading 26E all-effects optimum without this budget. Standard local quantum theory specifies both, using ordinary Fourier analysis of the input filters. The lab electronics and switching work remain outside the comparison.
2. Check the exact half-spectrum proposal first. If it fails, retain the failure, allow both signs of the stretched frequency, and bound and attain the leading fraction for every fixed cap $L>2$. Test whether attaining all of the leading rate forces an unbounded multiplier. Check the small and large cap limits and normalization. Try an escaping component at very high frequency, loss of norm in taking limits, a vanishingly weak tail of the wrong sign and a phase rotation. Do not silently normalize a vector that has lost mass.
3. Primary case $\alpha=1/2$, $L=4$. Hold out $\alpha=1/4,3/4$ and caps 2.5, 3, 6, 10. Compute the limiting trade-off by a scalar boundary integral and independently by constrained optimization of Gaussian superpositions in frequency. Target $10^{-5}$ absolute on a simple exact integral and $0.005$ on the primary efficiency ratio at the best resolution. Vary interval size and basis density separately. Verify at least one family on the actual finite-$d$ equations against a separate Fourier or analytic calculation. Record any infeasible finite waveform. No Monte Carlo, fits or laboratory trials.
4. For a prospective test use one feasible finite-energy Gaussian profile at $R=\tau=1$ and $d=10^{-4}$ or document why it fails. Compare with the 26F fixed polynomial input, including any difference in vacuum rate. Use independent preparation and gate certification. Require simultaneous 95% coverage on both vacuum and photon probabilities for both settings. Plan with $10^{-5}$ absolute systematic error per rate, and quote the needed precision. Keep asymptotic upper curves out of finite rejection rules. The nominal comparison is between filters in standard field theory.

## Searches

28 December 2026 UTC. Scholarly m1064–1066, m1087–1088, m1105–1106 and m1125. Web otherwise.

~~~text
m1048  site:arxiv.org "Spacetime diamonds" "energy" "wave packets" finite energy cost diamond modes localization wave packet detector smearing energy
m1049  site:arxiv.org localized Rindler wavepackets "infinite" Minkowski energy wave packets positive-frequency horizon regular detector localization cutoff
m1050  site:arxiv.org "infinite energy" "Rindler" Gaussian wave packets positive Rindler frequency Minkowski wavepacket energy localization mixing sign regularization modes
m1051  site:arxiv.org accelerated observers "Minkowski energy" Rindler wave packet positive frequencies Unruh mode divergent energy horizon finite
m1052  "positive Rindler frequency" "infinite energy" finite energy localized Rindler particle Minkowski photons compact localization horizon tails
m1053  "diamond modes" "energy" regularization finite stretched time packet Minkowski boundary divergent energy cutoff vacuum entanglement chiral
m1054  site:arxiv.org "entangled wavepackets in the vacuum" energy cost harvesting Rindler modes squeezing regularity frequency bandwidth
m1055  site:arxiv.org Reeh Schlieder detector response "energy constraint" probability dark counts vacuum localized one-particle efficiency time energy tradeoff sharp wave packet
m1056  site:arxiv.org Skaar local detector energy constraints false alarm optimal mode photon positive frequency vacuum noise finite bandwidth gate
m1057  site:arxiv.org temporal modes detector "dark counts" localization finite energy operator single photon bound tradeoff Falcone efficiency energy
m1058  site:arxiv.org energy cost finite region QFT discrimination vacuum localized one particle mode quantum hypothesis test energy constraint detector
m1059  site:arxiv.org local detector "dark" "Bekenstein" energy vacuum click probability localized bound tradeoff false alarms one photon
m1060  site:arxiv.org "Minkowski frequency" "diamond modes" wavepacket Su Ralph energetic cost finite quantum field
m1061  site:arxiv.org Rindler modes analyticity localization positive negative frequency energy divergence Minkowski creation wavepacket Kay Wald Fulling
m1062  "positive Rindler" "wave packet" energy cost local mode divergence detection bound vacuum frequency
m1063  "entanglement" "diamond" wave packets finite-energy Gaussian localized modes energy squeezing ultraviolet cutoff time measurement detector
m1064  localized detector optimal wavepacket one photon dark clicks finite energy probability mode vacuum in diamond modular energy spillover
m1065  single-particle Rindler wavepacket infinite energy Minkowski finite energy localization horizon positive Rindler frequencies
m1066  energy constrained local quantum field hypothesis testing vacuum one photon efficient detector bound Araki Woods regularized thermal packet
m1067  finite physical frequency cost optimal local photon detector false positive quantum optics trade off dark counts vacuum energy window state current field
m1068  "analytic functions" Hardy strip optimal interpolation fixed weighted L2 norms at boundaries sharp constant outer functions evaluation point three lines theorem
m1069  "Hardy spaces" "strip" "sharp" "three lines" extremizer pointwise evaluation Lp boundary norms Poisson kernel weighted 2025 2026
m1070  site:arxiv.org "three lines" "Hardy" optimal sharp functions strip L2 outer evaluation inequality interpolation pointwise extremizers
m1071  site:arxiv.org sharp pointwise interpolation Hardy strip Lp three lines inequality weighted boundary Poisson kernel outer function variational energy
m1072  "extremal" point evaluation weighted Hardy strip constraints norm minimization two boundaries Poisson kernel exponential weight outer function
m1073  "finite energy" "Rindler" "wavepackets" energy divergence Minkowski regulated frequency support near horizon Dragan Davies Louko photons
m1074  site:arxiv.org "infinite Minkowski energy" wave packets light cone Rindler accelerated mode vacuum localized frequencies
m1075  site:arxiv.org Rindler wavepackets "divergent" energy at horizon "positive frequencies" Gaussian exponential cutoff
m1076  "diamond modes" "cutoff" ultraviolet regularization finite energy wavepackets energy consumption "spacetime diamonds" Su
m1077  "wavepacket" Rindler frequency "Minkowski energy" wavepacket origin divergence localization fulling 2026
m1078  "upper limit" detector efficiency energy suppression dark counts false "local quantum measurement" Rindler one-photon tradeoff
m1079  site:arxiv.org sharp weighted "Hadamard" three lines lemma Lp Lq L2 strip point evaluations logarithmic integral Hardy space Fourier transform optimal
m1080  site:arxiv.org strip best recovery "Hardy" analytic continuation evaluation point L2 "boundary" weights Osipenko optimal recovery
m1081  "Hardy space" Poisson extremal function prescribed norm subsets boundary point evaluation multiple L2 constraints optimal recovery weighted H2
m1082  "Poisson" "three lines" sharp Hardy spaces strip Fourier transform evaluation "outer" functions convergence frequency analytic boundary trace
m1083  site:arxiv.org quantum field Hardy strip optimal measurement modular operator analytic continuation relative entropy conformal tomography local QFT hypothesis testing
m1084  site:arxiv.org optimal tradeoff local one photon detection energy cost purity mixedness wave packet "vacuum" detection Reeh-Schlieder
m1085  site:arxiv.org temporal mode selective single photon detection optimal dark counts finite duration energy wavepacket absorption coherent gate bound
m1086  "wave packet" "infinite energy" localization Rindler horizon positive frequencies modular energy diamonds regularization
m1087  sharp pointwise interpolation Hardy spaces weighted L2 strip boundary norms extremals analytic continuation outer functions
m1088  Hardy space weighted analytic functions optimal recovery sharp inequality boundary norm point evaluation strip quantum field theory
m1089  site:arxiv.org "three lines" generalized hardy-like spaces "extremal functions" mixed norms sharp explicit formula Poisson boundary Corso
m1090  "sharp" generalized three lines Hardy strip weighted functions pointwise extremal estimates Akopyan Osipenko interpolation optimal recovery boundary prescribed modulus Poisson
m1091  "Extremal problems" "point" weighted Hardy spaces values on boundary domains analytic continuations relative harmonic measure Poisson Akopyan strip weighted norms sharp
m1092  "generalized three lines lemma" extremal functions L2 weighted analytic strip boundaries references power interpolation logarithmic convexity
m1093  "Three Lines" "weight" "Poisson" strip optimal point evaluation Hardy norms L2 two boundaries extremizer product energy constraint
m1094  "sharp estimates" "Hardy" "boundary" multiple constraints analytic continuation pointwise inequality harmonic measure weighted norm recovery point strip Hardy class function value
m1095  "finite energy" "diamond modes" "divergence" Entanglement harvesting Foo Gaussian wave packet Minkowski energy ultraviolet asymptotics
m1096  "finite-lifetime mirror" "energy" Foo divergent Gaussian diamond mode tails correction radiation high frequency asymptotic
m1097  "diamond mode" "infinite" "Minkowski" wavepacket divergent energy horizons entanglement local measurement mirrors
m1098  "Horizon" "Rindler frequency" wavepacket boost energy divergent positive frequency analytic continuation horizon divergences non exponential decay
m1099  "Rindler" "divergent energy" wavepacket creation operators analytic smearing thermal cutoff positivity Minkowski vacuum
m1100  "Rindler" "wavepacket" "infinite energy" observer smooth energy packet logarithmic coordinate local vacuum quantum fields
m1101  site:arxiv.org black hole "positive Rindler frequency" "infinite" energy "wavepackets" unruh thermal transplanckian
m1102  site:arxiv.org "strictly positive" "Rindler frequency" localization no localization compactly supported horizon tails energy
m1103  site:arxiv.org near horizon finite energy wavepacket positive Killing frequency infinite energy smoothness smearing theorem
m1104  "Rindler energy" "Minkowski energy" analytic half-line wavepacket unavoidable singular wave function horizon cut-off Fourier
m1105  energy constrained three lines lemma Hardy strip weighted boundary norms analytic continuation sharp Poisson point evaluation H2 extremal
m1106  quantum field wave packet positive diamond frequency particle infinite energy horizon localized modes cost photons Fourier uncertainty analytic Rindler
m1107  site:arxiv.org "Spacetime diamonds" detector energy regularization citations finite lifetime switching packet positive frequency horizon 2026
m1108  "optimal" local oscillator detector field click probability energy cost one particle Bekenstein bound interval vacuum false positive Rindler sharp asymptotic 2026
m1109  "A Generalized Three Lines Lemma in Hardy-like Spaces" "weights" Akopyan pointwise sharp weighted extremal strip boundary Poisson 2026 citations unbounded
m1110  "Analog of the Hadamard Theorem" Akopyan optimal weighted pointwise value analytic boundary means inequality theorem weighted norms Jordan boundary Hardy Smirnov
m1111  "optimal recovery" constrained multiple weighted boundary norms point evaluation analytic function analytic continuation Hardy Smirnov disk sharp extremal harmonic measure Leblond Akopyan 2026
m1112  "extremal problems" "harmonic measure" multiple weighted integral constraints Hardy space optimal recovery analytic function evaluation on strip sharp weighted norm
m1113  "Hardy" weighted "optimal recovery" point evaluations multiple constraints L2 norm boundary strip analytic function Hilbert spaces weighted measure variation sharp
m1114  "weighted three-lines inequality" extremal function point evaluation unbounded weights Hardy strip analytic functions sharp 2026
m1115  site:arxiv.org strip boundary concentration pointwise Hardy L2 functions Fourier transform weighted Hilbert analytic restriction norm Poisson expression sharp extremizers
m1116  "energy-constrained" "local modes" "dark counts" "quantum" efficiency minimum single-photon detection localized energy bound finite time waveguide false positives optimal detector
m1117  "energy cost" local operator single photon tests "dark counts" finite region relativistic local quantum measurements field vacuum bounds false positive probability Falcone 2026
m1118  "finite-time" photon detection local field positive frequency wave packet "vacuum" detector false alarm dark counts finite-time local efficiency Bekenstein
m1119  site:arxiv.org optimal detection "local operators" one particle wave packets positive energy Rindler vacuum infinite energy entropy constraints uncertainty relation
m1120  site:arxiv.org "energy cost" localized wavepacket purification entangled wavepackets vacuum Rindler near horizon bound finite bandwidth particle extraction diamond
m1121  site:arxiv.org localized projective measurement "finite energy" Minkowski Rindler particles positive frequency finite localization support "Dragan"
m1122  site:arxiv.org "infinite energy" "Rindler particles" smearing positive frequency states horizon localized excitations Fulling horizon Kay vacuum
m1123  site:arxiv.org localized field "single photon" detection detector wavepacket amplitude quadratures optimized modes constrained energy dark states Skaar
m1124  site:arxiv.org "horizon" "infinite energy" gaussian wavepacket Unruh modes stress energy analytic cutoff support Rindler wavepacket detector switch
m1125  finite positive Rindler frequency Minkowski energy finite regularity wavepacket horizon smearing boost eigenmodes analyticity quantum field theory localized detector
m1126  "finite-lifetime mirror" Minkowski energy "diamond modes" positive and negative frequency cutoff corrections Foo Su Ralph ultraviolet gaussian
m1127  "three-lines" "thermofield" Hardy analytic modular Hamiltonian interpolation quantum field detector one particle wavepacket energy estimate
~~~
