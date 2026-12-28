# 25C · When is a forbidden distance informative?

28 December 2026 UTC · Input 365fd87268a46623b41f550c59bea7558933cddc · [Plan](../RESEARCH_PLAN.md)

**Question.** At one incident energy, can the integral of local decay rate set an exact ceiling on transmission? Is there a quantitative penalty for departure from a matched rectangular profile? When a gap is inserted, can the same integral instead constrain how resonant phase delay changes under a shift of the gap, even at fixed external separation?

## Literature checkpoint before calculation

| Work inspected | Credit and remaining difference |
|---|---|
| [Visser, PRA 59 (1999), Eqs. 45–47](https://arxiv.org/pdf/quant-ph/9901030) | With identical asymptotes, the potential area gives a rigorous **lower** bound on transmission. Use it directly. |
| [Boonserm and Visser, J. Phys. A 42 (2009), Eqs. 46–48](https://arxiv.org/pdf/0808.2516) and [Ann. Phys. 325 (2010), Eqs. 2.60–64](https://arxiv.org/pdf/0901.0944) | A WKB-like lower estimate and a comparison to a known potential that can also bound transmission from above. Broader allowed regions and different inputs. The leading exponential alone is an approximation. |
| [Mierczyński, Proc. AMS, Prop. 1.1 Eq. 1.2](https://arxiv.org/pdf/1305.6198), [published article](https://doi.org/10.1090/S0002-9939-2014-12368-9) | Closest mathematical theorem. Positive components of a cooperative system have a product growth estimate from the geometric mean of the two couplings. With a positive initial vector this directly implies the basic ceiling for a single all-forbidden slab. Treat that step as prior. Look for a stronger correction involving integrated mismatch. |
| [Sánchez-Soto et al., Phys. Rep., geometric review](https://doi.org/10.1016/j.physrep.2011.10.002) and [Boonserm and Visser, J. Math. Phys. (2012), §4.4 Eqs. 75–77 and §6](https://arxiv.org/pdf/1101.4014) | The transfer distance, triangle inequalities and perfect transmission through separated scatterers are established. Any suggested geometric law must recover cancellations. |
| [Olkhovsky, Recami and Zaichenko, Europhys. Lett., Eqs. 4–6 and 31–33](https://arxiv.org/pdf/quant-ph/0410128) and [Dutt and Kar, Am. J. Phys., Eqs. 35–37](https://arxiv.org/pdf/1008.1640) | Resonant phase time for rectangles and WKB analysis of double barriers already include the gap enhancement. Treat the rectangular comparison as a control. Ask for a shape constraint for mirror-related opaque profiles at a common total length. |
| [Kelkar, PRL 99 (2007), Eq. 1 and discussion](https://arxiv.org/pdf/0711.4066) and [Spierings and Steinberg, PRL 127 (2021), Eq. 1 and Fig. 4](https://arxiv.org/pdf/2101.12309) | Distinguish phase and dwell times, reflection interference and the Larmor clock. Different observables. Later search found [a PRA accepted-paper abstract on resonant delays](https://doi.org/10.1103/j5q3-4qww). No assertion about unique passage time. |

Followed references from the compound-transfer paper to single-scatterer bounds and related geometry. Searched later by names, titles and equations, and in cooperative ODEs, Floquet theory, optical cavities and waveguides. Some abstracts and preprints only. Search results were incomplete. No priority claim.

## Frozen comparisons

Use the scalar stationary Schrödinger equation with real local potential, equal constant mass, $\kappa=m=1$, left incidence, free wave number $k=1$ and free leads. Angular frequency is $E=k^2/2$. The quantum current fraction and classical scalar wave flux fraction agree for the same linear equation and boundary conditions. A classical point particle of this energy cannot enter any positive-width forbidden slab. A law using only $A=\int b\,dx$ with $b=\sqrt{2(V-E)}$ on forbidden parts predicts identical transmission for the equal-$A$ tests. Compare also the crude $e^{-2A}$ and exact rectangle.

1. One uninterrupted region with $V\ge E$. Compare the simple ceiling and the proposed tightening $\sqrt{1/T-1}\ge\sinh A+\int(b-k)^2/(2k)\,dx$ against Visser's lower bound. Deliberately try high thin layers, flat profiles, zero decay, threshold intervals, reversal and order changes. Unit action examples include two equal thicknesses with rates 0.4 and 1.6. Hold out the smooth $b=1+0.8\cos(2\pi x)$ on $[0,1]$. Generate 256 stacks with one to seven layers, $A$ in $[0.05,3]$, rates in $[0.1,3]$, seed 250003. Keep a separate thin and high sequence at $A=1$.
2. Two mirrored slabs, each a unit-width rectangle with $b=1$, separated by a free gap $d$ from 0 to $2\pi$. Total empty length $2\pi$ including free space outside, total box width $2+2\pi$ fixed. At $d=0,\pi/2,3\pi/2$ compare transmission and the complex amplitude. The adjacent resonance pair should have identical carrier transmission but a phase-slope difference of $2\pi\sinh^2(1)$ in scaled time. Repeat for the asymmetric two-layer example and smooth profile with their exact carrier resonances located from independent single-barrier reflection. Keep a detuned gap and an unequal right mirror as controls.
3. Independent calculations by ordered layer propagation, direct integration of the wave equation with incoming and outgoing boundary conditions, and a finite-difference phase slope at fixed physical potential and reference positions within each scan. Compare to stored density divided by incident flux at perfect transmission. Refine integration tolerance, layer approximation and phase step separately. Require agreement to $10^{-8}$ absolute on final transmission and amplitude, $10^{-6}$ on final delay differences and no bound violation beyond $10^{-9}$. Use the smooth slab midpoint layers as a convergence diagnostic. If coarse approximations fail, preserve them.
4. Check finite bandwidth separately on the rectangle pair for Gaussian incident wave-number standard deviations 0.001, 0.01 and 0.05 at $k=1$. Integrate transmitted and reflected power, no postselection on time. Keep the phase-slope test monochromatic. Preselect the $d=0,\pi/2$ contrast as primary. Require total absolute bias below 0.02 on each unconditional transmitted fraction including incident bandwidth, loss and backgrounds. Compare to equality with simultaneous 95% bounded-sample intervals. Secondary checks have no independent significance claims.

## Search log

28 December 2026 UTC. Scholarly queries m119, m125, m138, m155 and m165, web search otherwise. Includes unsuccessful searches.

~~~text
m111  "tunneling" "upper bound" "sech" transmission probability integral classically forbidden WKB bound barrier arbitrary potential rigorous inequality
m111  "transmission" "sech" upper bound WKB tunnelling "classically forbidden" barrier arbitrary transmission coefficient inequality Boonserm Visser
m112  site:arxiv.org "upper bound" "transmission" "classically forbidden" tunneling barrier action integral sech bound WKB rectangular positive barrier profile transfer matrix
m113  quantum transmission coefficient through arbitrary potential barrier upper bounds WKB tunneling probability integral forbidden region sub-barrier sech inequality 1D comparison theorem
m113  transmission through barrier upper bound sech squared integrated decay constants kappa arbitrary potential transfer matrix tunneling monotone transfer matrix one dimension
m114  site:arxiv.org barrier tunnelling WKB upper bound rectangular barriers transfer subthreshold sharp bound transmission probability tunneling sech integral action lower bounds exact 2026
m115  site:arxiv.org bounds nonnegative barrier tunneling 1D "hyperbolic" transmission transfer matrix geometry reflection disk distance SU(1,1) rapidity rectangular barriers multiple phase
m116  "upper bound" "transmission coefficient" one dimensional tunneling "forbidden" barrier potential profile Hölder generic proof WKB semiclassical probability general profile
m117  Hill equation y double prime positive coefficient bound Floquet exponent average square root lower bound Cauchy Schwarz Lyapunov exponent Hill equation positive solutions periodic trace monodromy geometric mean
m118  "Floquet exponent" "lower bound" periodic coefficient positive Riccati equation y second derivative q(t)y Lyapunov exponent integral sqrt q nonnegative discriminant trace
m118  "Hill" equation nonnegative potential lower bound on characteristic exponent sqrt hyperbolic monodromy matrix transfer trace arithmetic geometric means
m119  rigorous quantum tunneling transmission probability upper bound sech squared action integral forbidden barrier arbitrary profile positive potential one dimensional transfer matrix Floquet
m120  site:arxiv.org geometric quantum tunneling transfer matrix hyperbolic disk distance SU(1,1) multiple scatterers bounds transmission probability Boonserm Visser minimum interference reflections
m121  site:arxiv.org distortion Agmon distance bounds tunneling transmission coefficients Bony exact WKB subbarrier upper bound constant reflection semiclassical barrier Agmon metric
m122  site:arxiv.org hyperbolic geometry transfer matrices unit disk reflection coefficient quantum tunnelling multilayer optics transmission rapidity distance classical wave optical Barriuso Yonte algebra
m123  site:arxiv.org comparative geometric interpretation barrier transmission time phase delay dwell time Wigner Smith quantum tunnel rectangular barrier Larmor clock Hartman effect 2026 cold atoms
m124  site:arxiv.org "double barrier" resonant tunneling linewidth transmission identical phase averaging phase random identical barriers resonant condition transmission distribution resistance series random phase log localized
m125  "upper bounds" "tunneling probability" one dimensional barrier height WKB action integral bound sech transfer matrix arbitrary positive barrier transmission 2026
m126  site:arxiv.org rigorous bounds transmission reflection scattering WKB forbidden region Visser lower bound transmission upper reflection sech multiple barriers double transfer sharpest results
m127  "tunnelling" "upper bound" "sech" WKB "bound" barrier transmission arbitrary probability Visser conjecture forbids tunnel barrier upper inequality hyperbolic cosine
m127  "sech" upper bound transmission coefficient forbidden region "WKB" hyperbolic barrier Boonserm upper tunnelling energy below minimum of barrier
m128  site:arxiv.org "tunnelling" "upper bound" barrier below potential transmission "lower bound" arbitrary finite barrier converging integral WKB Peter
m129  "transmission" "upper bound" "forbidden" quantum tunneling barrier arbitrary potential "rigorous bounds" divergent WKB Boonserm 2025 2026
m129  "upper bound" "tunneling transmission" arbitrary potential positive definite "barrier" bounds sech Miller Good transformation probability for tunnelling 2025
m130  "quantum tunneling" "transmission probability" "upper bound" "Boonserm"  one-dimensional rectangular barrier upper bound conjecture "WKB" transmission 2025 bremmer optical tunneling
m131  "transmission probability" "upper bound" "classically forbidden region" potential 1d rectangular barrier sech integral upper bound 2026 reflection process rigorous theorem tunnelling coefficient
m132  "transmission coefficient" below-barrier tunneling bound profile transfer matrix arbitrary potential positive matrix maximum at constant potential Cauchy AM GM tunneling optimal potential shape
m133  site:arxiv.org "tunnelling" WKB "upper bound" "transmission probability" lower bounds 2026 comparison "barrier" Boonserm Visser arbitrary barrier "upper"
m134  site:arxiv.org scattering theory one dimensional tunneling "upper bound" Visser transfer matrices "transmission probability" propagating evanescent forbidden region tanh rigorous WKB positive barrier 2025 2026 Mostafazadeh
m135  site:arxiv.org quantum tunneling rectangular barrier transmittance upper limit variational problem optimal barrier thickness height maximum transmission under fixed action integral shape optimizing 1D transfer matrix
m136  site:arxiv.org lower bound largest Lyapunov exponent cooperative matrix ordinary differential equation Mierczynski nonautonomous matrix geometric mean principal Lyapunov exponents Kolotilina
m137  site:arxiv.org 1d quantum tunneling "upper bound" transmission matrix Riccati equation forbidden kappa positive potential sech estimate flux weighted average Lyapunov exponent multiplicative growth positive matrix
m138  quantum scattering transfer matrix positivity exponentially evanescent geometric mean transmission coefficient rigorous sech upper bound positive diagonal Lyapunov index fixed WKB optimization
m139  site:arxiv.org rigorous inequality "tunneling" "sech" "upper" barrier scattering transmission rectangular barrier WKB tunneling impedance mismatch probability forbidden zones
m140  "upper bounds on the transmission" "barrier" scattering Schrödinger quantum mechanical probabilities positive potentials quantum barrier maximum WKB upper estimate
m140  "upper bounds on transmission probabilities" quantum tunnelling "Boonserm" general barriers WKB rigorous bounds
m141  site:arxiv.org waveguide evanescent stratified barrier subwavelength total transmission upper bounds exponential evanescent transmission through stratified arbitrary barrier TE waves evanescent regions
m142  site:arxiv.org sharp lower bound trace fundamental matrix two-dimensional cooperative systems variable coefficients "Hill" equation transfer matrix symmetrization exponential lower bound Floquet exponent geometric mean
m143  site:arxiv.org "Boonserm" "transmission coefficient" "lower bound" WKB positive matrix improved bounds 2025 2026 upper bound WKB "tunneling"
m144  "transmission probability" bound "forbidden region" rectangular "sech" Visser analytic bounds one dimension scattering upper bound 2026 barrier mismatch integrated "Boonserm"
m144  "reflection coefficient" "lower bound" positive barrier Schrödinger transmission inequality sub barrier action WKB hyperbolic sine forbidden region matrix elements
m145  "lower bound" "reflection probability" rectangular positive barrier area width WKB unknown potential "Boonserm" tunnelling 2026
m145  site:arxiv.org "analytic bounds on transmission probabilities" upper bound lower bound tunnelling forbidden Boonserm Visser "barrier" comparison rigorous 1d
m146  site:arxiv.org "lower estimates" "cooperative" "Mierczyński" Lyapunov estimates products positive matrix entries AM-GM Peano Baker single barrier hyperbolic sine transfer Lyapunov exponents 2026
m147  site:arxiv.org quantum transmission tunneling profile energy barrier "Peano-Baker" series transfer matrix lower bound positive potential hyperbolic sine ordered integral scattering inverse
m148  "WKB" "transmission coefficient" tunnel barrier "upper bound" transmission rectangle arbitrary profile sech square bound integral "reflection" forbidden no resonances
m148  site:arxiv.org "classically forbidden" "transmission coefficient" "upper bounds" 1D scattering transmission forbidden barrier estimates exp tunnelling improved upper bound Dirichlet Neumann
m149  site:arxiv.org positive time ordered exponential matrix "geometric mean" off diagonal symmetrization bound fundamental solution cooperative systems entrywise product cosh Peano baker
m150  site:arxiv.org quantum transmission rectangular barrier monotonicity optimal shape upper lower bound fixed area transmission coefficient potential barrier "optimal" transfer matrix layered structure Hankel barriers Lyapunov exponent
m151  time delay transmission double rectangular barrier resonant tunneling phase derivative gap at fixed barrier dwell time experiment Smith delay 1D 2025 2026 Larmor clock recent cold atoms
m152  "observation of the decrease of larmor" 2026 time delay subsequent work dwell tunnel broad-band wavepacket barrier derivative Wigner Smith transmission phase delay Hartman tunneling
m153  site:arxiv.org "Compound transfer matrices" "transmission" hyperbolic barrier scattering 2025 2026 lower transmission probability forbidden Boonserm bounds matrix
m154  "trace" "Hill" "Lyapunov exponent" "lower bounds" cooperative "Mierczyński" 2x2 time dependent positive differential equation Floquet Kolotilina periodic equation second order positive coefficient integral root
m155  upper bound transmission barrier forbidden wave number WKB length squared departure junction impedance hyperbolic transfer matrix cooperative systems
m156  site:arxiv.org resonant tunneling double rectangular barrier "phase time" separation gap free length fixed phase derivative resonances generalized Hartman effect delay at resonance lifetime dwell Feynman paths
m157  "double barrier" "resonant" "phase time" tunnelling phase time at resonances separation cosh barrier optical tunneling resonant phase delay Hartman spacing Fabry Perot generalized phase time analytic
m158  site:arxiv.org phase equivalent double barrier resonant cavity separation change half wavelength Wigner time delay "resonance" two barrier phase transmission identical gap half wavelength
m159  site:arxiv.org optical multilayer transmission group delay "resonance" Fabry Perot cavity phase derivative resonant peak group delay mirror spacing finesse length stored energy wavelength matched mirrors
m160  "phase time" "double barriers" tunneling time analytical expression Hartman Nimtz Olkhovsky Recami resonance time thickness spacing cosh tunnelling phase time barriers resonance
m161  site:arxiv.org quantum delay dwell time double rectangles "resonances" "generalized Hartman" wave packets transit time group delay resonance phases multiple barriers
m162  site:arxiv.org transmission phase delay single barrier double barrier gap width half-wavelength iso-transmission group delay cavity reference planes derivative dwell time fixed total length resonant separation optical transfer
m163  site:arxiv.org Wigner delay dwell time scattering potential derivative identity self interference term perfect transmission dwell 1D potential positive two barrier derivative phase dephasing pulse
m164  site:arxiv.org "transfer matrices" bound "forbidden" ordered exponential positive barrier lower bound transmission electromagnetic evanescent WKB "Peano-Baker"
m165  quantum scattering identical transmission resonant double barriers half wavelength change gap fixed total length group delay differences transmission amplitude spatially delayed wave packet exact expression
m166  "Fabry-Perot" "group delay" "cavity length" group delay linear (1+R)/(1-R) derivative half wavelength mirror phase resonant group delay measurements spacer thickness free spectral range resonant transmission
m167  site:arxiv.org transfer matrix lower bound "phase delay" transmission arbitrary mirrored barriers gap dwell time phase derivative cavity length derivative resonances delay bound one-dimensional tunnelling
m168  site:arxiv.org resonant delay lower bound double barrier at transmission resonance arbitrary potential "tunneling time" phase delay dwell time action WKB forbidden barrier amplification lower bound thickness transmission resonance
m169  "Peano" "transmission" "barrier" hyperbolic sine attenuation positive medium lower bound quantum integrals ordered AM GM transmittance fundamental matrix "cooperative"
m170  site:arxiv.org 2025 2026 tunneling time double barrier "Olkhovsky" "Zaichenko" resonance transmission phase time delay separation opaque limit wavepackets feedback
~~~
