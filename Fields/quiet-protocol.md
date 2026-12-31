# 26G · What does a quiet local oscillator require?

28 December 2026 UTC · Input [ccb9f92](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ccb9f9260b346e4b34b7a47ba66a209c2bf9cd79) · [Fixed input limit](fixed-proof.md)

**Claim to screen.** For the free chiral current in an interval of radius $R$, fix an upper budget $r$ on the probability of nonzero oscillator number in the vacuum after canonical normalization. Minimize the mean physical angular frequency of the normalized excitation created by the mode's raising operator. Does the known modular bound give the correct coefficient of $\log(1/r)$? Is there a universal next term caused by the finite gate? Allow asymmetric pairs and arbitrary squeezing before normalization. Do not infer electrical work from this excitation energy.

## Prior results and gaps

* [Braunstein and Wang, preprint, Prop. 1, Eq. 5](https://arxiv.org/pdf/2609.27830) give the **full** interval modular Hamiltonian bound $\widehat K\le\pi R P$ in our notation. Their length is $2R$. [Blanco and Casini, PRL 2013, Eqs. 5–6](https://arxiv.org/pdf/1309.1121) supply the positivity of the special conformal generator. For a local creator $A^\dagger$ the Tomita identity sends $A^\dagger\Omega$ to $A\Omega$. Its squared norm ratio is the expectation of the modular operator, so Jensen already gives $\log(1/r)\le\pi R\bar\omega$ for a normal mode on the relevant form domain. Treat that leading inequality as prior. The same preprint's one-sided stress tensor extrema (Thms. 4 and 6) answer a different question.
* [Hollands, Longo and Morsella, preprint, Eq. 4](https://arxiv.org/pdf/2602.03606) give a general standard-subspace modular bound with $2\pi R$. [Longo, CMP, preprint Lemma 2.3 and Cor. 2.5](https://arxiv.org/pdf/2409.14408) treats the form domain and inclusion. [Hollands and Longo, preprint, abstract and Eq. 29](https://arxiv.org/pdf/2501.03849) address approximately localized states and relative entropy. We do not assume that a single photon excitation is indistinguishable from vacuum outside the window.
* [Grimmer, Torres and Martín-Martínez, PRD 2021, Eqs. 22–26 and following paragraph](https://arxiv.org/pdf/2108.02794) treat the infimum of mixedness for a local canonical pair, with no fixed excitation energy. [Ragula et al., published article, Figs. 9–12](https://arxiv.org/pdf/2502.02643) investigate energy and purity as a potential traps a field. The present comparison restricts the input mode of a traveling field in a fixed vacuum. [Notes 26E](local-protocol.md) and [26F](fixed-protocol.md) document the underlying thermal representation and detector distinction.
* [Finster and Paganini, Ann. Henri Poincaré, Thm. 1.1, Eq. 1.2](https://arxiv.org/pdf/2005.10120) constrain low momentum amplitudes of compact initial data of the scalar wave equation given a small negative-frequency energy fraction. The ratio here weights Fourier power by one factor of frequency, and the cost is a positive-frequency first moment in that norm. An exactly one-sided compact waveform is already excluded by Fourier analyticity.
* [Kiukas et al., J. Phys. A 2012, Eq. 6 and proof on p. 3](https://arxiv.org/pdf/1109.5087) use the lowest Airy zero for an arrival-time uncertainty relation. Their half-line linear-potential variational principle is standard. Our candidate limit requires deriving a half-line constraint from exponentially suppressed vacuum noise and constructing feasible time-limited profiles. It does not measure arrival time.

Checked foundational and later references by citation and title, smearing purity, frequency leakage, truncated transforms, energy bounds and one-sided uncertainty. Public search coverage is incomplete. A Hexagon item on fixed Minkowski mean energy in m929/m980 had a number colliding with an unrelated arXiv paper. The snippets concern changes of state at fixed local marginals. No use of that item as a verified theorem. The exact optimization of the noise ratio and its next term remains for comparison. No priority assertion.

## Fixed test plan

1. Use $J$ from [26E](local-proof.md), $R=1$ in pulse times and complex smearing supported in the gate. For $A^\dagger=J(f)$ let $N_\pm=\int_0^\infty\omega|\widehat f(\pm\omega)|^2d\omega$, $E_\pm=\int_0^\infty\omega^2|\widehat f(\pm\omega)|^2d\omega$. Compare $N_-/N_+$ with the bound from $\bar\omega=E_+/N_+$ and also track $(E_++E_-)/N_+$. The displayed energies use $\hbar=1$. Distinguish arbitrary smears from modes with $[A,A^\dagger]=1$ and zero anomalous vacuum covariance. Compare ordinary one-sided Fourier analysis of the same filters. The quantum interpretation adds the vacuum and number measurement.
2. With $a=\log(1/r)/(2\pi)$, try to prove or refute a minimum $R\bar\omega=2a+\mu a^{1/3}+o(a^{1/3})$, $\mu=2^{1/3}|z_1|$, $z_1$ the first negative Airy zero. Seek a lower bound valid for every allowed smear and an upper construction for true normalized oscillators. Test one real input, asymmetric negative-frequency tails, a deliberately squeezed pair, a global one-sided mode, and a long observation. Check whether the less expensive ratio based on total norm changes the result.
3. Use an explicit Gaussian envelope with a carrier in the interval coordinate and a family of Gaussian-smoothed half-line Airy profiles. Primary analytic and computational check at unit interval radius. Hold out radius changes, pulse widths, and the polynomial pairs of 26F. Check interval integrals against physical time and positive/negative frequency calculations where both are resolved. Vary endpoints, frequency cutoff, step and profile resolution separately. Require $10^{-6}$ absolute agreement on resolved order-one quantities and $10^{-5}$ relative agreement on the primary nonzero noise ratio. Check the half-line eigenvalue by a separate numerical discretization to $10^{-4}$. For vanishingly small noise work in logarithms. No inference from a floating point zero. No Monte Carlo or device data.
4. A finite calibration proposal will use the rigorous inequality, never the asymptotic expansion as a finite cutoff. Primary test assumes independent certification of $R\bar\omega\le 2$ for the selected normal mode. Include independent calibration of spontaneous counts, recovery, mode extraction and loss. Calculate a one-sided 95% rejection rule with vacuum number detection efficiency at least 0.8, absolute residual error at most $10^{-4}$ in click probability, all gates counted. Identify how an unobserved high-frequency tail or gate leakage can defeat such a certification. Keep a frequency constraint separate from an independently derived detector Hamiltonian.

## Search log

28 December 2026 UTC. Scholarly search m940–942, m965–966, m987–988, m1006–1007 and m1027–1028. Web otherwise.

~~~text
m924  "local modes" "purity" smearing energy cost localization single mode gaussian fields entanglement energy bound Grimmer detector
m925  "mixedness" energy constraint purity of local modes quantum field theory vacuum compact support thermal local particles detector entropy bound
m926  "purity" "local field modes" energy bound canonical smearing entanglement vacuum Grimmer oscillator localization 2026
m927  "mode impurity" quantum field vacuum localized mode energy lower bound noise causal exponential
m928  "local modes" "arbitrarily pure" energy Grimmer Reeh-Schlieder detector energy constraint localization quantum vacuum ultraviolet
m929  "local modes" purity "energy" Milman Papageorgiou Agullo field quantum detector uncertainty products localization gravitational bound
m930  "mixedness" "field modes" "Grimmer" purity upper bound detectors smearing energy vacuum field 2026 citations
m931  "compact support" "purity" wavepacket vacuum localization field mode purity entropy constraints high frequencies area law
m932  site:arxiv.org "upper bound" "purity" "local modes" quantum field theory purity vacuum energy localization
m933  site:arxiv.org "local modes" "mixedness" quantum fields purity oscillator energy cost mode localization Grimmer Torres
m934  site:arxiv.org Bekenstein bound inequality Tomita operator local vacuum amplitude exponential energy radius normalized state relative entropy modular Hamiltonian
m935  site:arxiv.org Bekenstein upper bound localized operator ratio adjoint norms energy local excitations exponential modular Hamiltonian center conformal interval
m936  site:arxiv.org "Bekenstein" localized states operator excitation sharp radius modular Hamiltonian inequality local creation adjoint expectation energy bound probability
m937  site:arxiv.org localization energy probability quantitative Reeh Schlieder norm estimate e^ energy Tomita bound local operator adjoint state asymmetry
m938  site:arxiv.org Tomita "energy" "Bekenstein" modular generator chiral interval operator von Neumann algebras localized one particle states bound
m939  site:arxiv.org "modular Hamiltonian" inequality translation generator conformal Hamiltonian bounded interval radius massless boson free field operator bound Longo
m940  "purity" quantum field localized modes temporal support smearing energy constraint compact detector Gaussian fluctuation algebra Bekenstein
m941  quantum field local operator ratio vacuum probabilities adjoint Reeh Schlieder quantitative modular energy Bekenstein inequality localized interval sharp coefficient
m942  "energy bound" quantum field entanglement local modes Gaussian purity local oscillator ultraviolet cutoff vacuum smearing localization
m943  "single mode" "purity" "vacuum" entangled field modes local energy cost Bekenstein bound approximate pure Reeh-Schlieder detector 2026
m944  "Reeh–Schlieder" Bekenstein energy bound single mode measurement vacuum excitation sharp detector energy localized operation
m945  "Reeh-Schlieder" quantitative vacuum mixedness local mode lower bound energy entropy gap canonical mode purity local algebra
m946  site:arxiv.org one sided frequency localization compactly supported function Fourier negative frequency tail exponential energy bound Finster Paganini
m947  site:arxiv.org quantitative Hegerfeldt lower bound negative frequencies compactly localized waves Fourier energy mean massless uncertainty 2026
m948  site:arxiv.org positive frequency localization time compact support bound negative frequency Klein Gordon energy estimate sharp exponential
m949  compact support negative one-sided Fourier energy spectrum leakage Hardy function positive Bekenstein signal mean frequency sharp Hilbert transform bound
m950  "negative frequencies" "compact support" quantitative lower bound Fourier transform positive frequency support detector signal leakage localization exponential
m951  "quantitative" "Hegerfeldt" sharp improved one sided Finster estimates negative frequency 2026
m952  "quantitative" "Hegerfeldt" "Bekenstein" energy localization Fourier sharp optimal constant
m953  site:arxiv.org "finite Hilbert transform" "energy" positive negative frequency localization compact support lower bound one sided uncertainty chiral conformal modular
m954  site:arxiv.org quantum time backflow mean momentum negative frequencies positive time limited Paley Wiener extremal time signal Hilbert transform
m955  "localization" "Gilbert" "finite Hilbert transform" best analytic signal compactly time limited frequency optimization bandlimiting positive frequencies
m956  "negative frequency" compact support lower bound ratio mean energy upper bound Paley Wiener Fourier signal leakage optimal positive energy wavepackets
m957  "lower bound" "negative frequencies" compact support localization massless waves frequency splitting entropy energy interval positive frequency smearing
m958  "positive energy" sharp localized Petz entropy energy interval chiral compact support negative Fourier modes one-particle
m959  "Bekenstein bound" "Longo" modular conformal interval inequality energy Tomita optimal universal constant chiral QFT 2026
m960  "Bekenstein bound" "standard subspace" energy inequality entropy localized waves higher derivatives conformal models interval Tomita
m961  site:arxiv.org "Bekenstein bound" "Tomita" modular localized wave function energy log norm adjoint correction relative entropy
m962  site:arxiv.org "Bekenstein bound" "standard subspace" conformal spectral inequality modular Hamiltonian sharp energy
m963  site:arxiv.org sharp bound energy localization conformal CFT interval modular energy "pi R" "2 pi R" adjoint operators Tomita CFT positive energy Longo
m964  site:arxiv.org "Bekenstein" localization operator vacuum fluctuation bound e^(-2 pi R E) Longo local measurements false alarm relative entropy dark counts
m965  quantitative Hegerfeldt theorem compact support lower bound on negative frequencies normalized energy finite Hilbert transform spectral estimates
m966  Bekenstein bound conformal interval modular Tomita adjoint operator energy upper bound localized states quantitative Reeh-Schlieder
m967  "The modular energy range of an interval" chiral conformal field theory "Braunstein" vacuum local detector wave packet Bekenstein estimate citations
m968  "Bekenstein's bound for wave packets" "Hegerfeldt" spatial localization positive negative frequencies sharp inequality
m969  "local modes" "Bekenstein" modular generator chiral purity excitation adjoint norm inequality local quantum fields
m970  "Tomita" "Hegerfeldt" quantitative localization energy bound norm ratio adjoint operator chiral modular positive negative frequencies Fourier exponential
m971  "compactly supported" Fourier "negative frequencies" energy "modular" mathematical physics localization Hegerfeldt energy expectation sharp leakage
m972  "Incompatibility of Frequency Splitting" sharp improvement 2026 lower bounds compact supported waves negative frequencies energy
m973  "Incompatibility of frequency splitting" citing sharp quantitative Hegerfeldt 2025 2026 Finster negative frequencies
m974  site:arxiv.org "Incompatibility of Frequency Splitting" quantitative Hegerfeldt negative frequencies time localization improvement estimates
m975  site:arxiv.org "negative frequencies" "Hegerfeldt" Finster quantitative localization frequency split lower bound
m976  site:arxiv.org "Tomita" "norm" "adjoint" energy bound Reeh Schlieder modular log Jensen vacuum fluctuations state excitation energy
m977  site:arxiv.org bound "full modular Hamiltonian" expectation "local operators" Tomita relative entropy energy conformal interval norm vacuum matrix elements
m978  "thermal ratio" smearing cost energy "Bekenstein" localized quantum field mode mixedness dark count limit
m979  site:arxiv.org "local modes" energy "purity" "Grimmer" detectors Gaussian free field uncertainty optimal frequency sine oscillatory smearing
m980  "Exact null-stress indistinguishability" quantum entanglement Gaussian fields local compact modes energy smeared
m981  site:arxiv.org relative entropy Bekenstein "full modular" Blanco Casini conformal group generator difference inequality positivity
m982  site:arxiv.org "vacuum" local non self adjoint operator "Bekenstein" energy Jensen relative entropy Tomita local subalgebra postselection Reeh Schlieder
m983  site:arxiv.org "Reeh-Schlieder" quantitative "Bekenstein bound" energy cost local operations charged states inequality ratios vacuum
m984  site:arxiv.org "Bekenstein" "modular" optimizing positivity of special conformal generator chiral Möbius relative entropy operator inequality sharp
m985  "energy constraint" "local field modes" quantum field theory entanglement distinct local dimensions vacuum purity detectors frequency support
m986  "Bekenstein" single particle creation detector vacuum probability dark ratio energy bound "modular" one way field smearing quantum chirality frequencies
m987  modular theory Bekenstein bound full modular Hamiltonian chiral oscillator energy detector purity Tomita
m988  quantitative Hegerfeldt theorem Finster Paganini sharp bound leakage negative frequency Fourier energy compactly supported smearing entropy
m989  site:arxiv.org localization positive frequency lower leakage Hegerfeldt Finster time limited asymptotically sharp negative frequencies Airy interval energy
m990  time-limited signals minimization negative-frequency amplitude mean positive frequency Airy asymptotics compact support analytic projection Hilbert transform energy
m991  "Airy" "finite Hilbert transform" eigenvalue derivative constraint interval frequency concentration sharp asymptotic energy
m992  site:arxiv.org sharp estimates special conformal Hamiltonian expectation inverse energy uncertainty sl2r moebius lowest weight product generators Bekenstein entropy
m993  "special conformal" "energy" uncertainty relation product lower bound Möbius generators translation CFT conformal quantum mechanics lowest weight
m994  "modular Hamiltonian" "Airy" maximal modular energy spectral bound one particle entropy energy exponential cost Tomita local excitations
m995  "finite Hilbert transform" "frequency" compact support negative frequency concentration extremal derivative constraint time limited optimal signal analytic band energy
m996  "For functions supported" "frequency" lower leakage half line Fourier support negative frequencies positive moment uncertainty inequalities
m997  "one-sided" energy frequency concentration analytic signal restriction interval optimal uncertainty moment positive frequency leakage Hilbert transform prolate
m998  "finite Hilbert transform" stability lower bound Sobolev norm compact support truncated Hilbert transform interior inverse problem Alaifari Steinerberger Airy oscillating functions
m999  "sharp" positive frequencies signal concentration one-sided leakage prolate spheroidal "negative frequencies" time limited Daubechies uncertainty problem
m1000  "Fourier" negative frequencies growth "mean frequency" time limited optimal compact support analytic signal complex uncertainty wave packet
m1001  "modular energy" "purity" chiral conformal "smearing" localized field modes canonical logarithm ratio entropy photon dark counts
m1002  "adjoint" "Reeh" "energy expectation" "modular operator" e^- localized operator norm estimate vacuum microcausality vacuum fluctuations inequality positive energy smearing
m1003  "localization" "Fourier" "negative frequencies" Bekenstein bound quantum field modular Grimmer estimate photon counter low energy constraint
m1004  "optimal" leakage half line negative Fourier frequencies compactly supported signal energy logarithmic uncertainty inequality frequency centering
m1005  "Airy" compact support negative frequency optimization Paley-Wiener exponential suppression half axis truncated Fourier positive momentum
m1006  compact support lower bounds on negative frequencies of positive energy close wave packets finite Hilbert transform sharp exponential Airy
m1007  mean energy constrained entropy product uncertainty conformal Hamiltonian special conformal energy generators minimum expectation sl2r
m1008  site:arxiv.org Bekenstein bound on localized states log energy entropy pure local oscillator chiral energy inverse correction quantum detector mixedness bound
m1009  site:arxiv.org "Blanco" "Casini" "Bekenstein" modular positive energy bounded region conformal Hamiltonian positivity
m1010  site:arxiv.org norm lower bound energy relative entropy standard subspaces Reeh-Schlieder Tomita wavepacket approximation quantitative localization Bekenstein bound
m1011  site:arxiv.org relative modular Hamiltonian chiral interval local smearing Fourier transformation hyperbolic thermal quantum detector probability negative frequencies positive one particle lower spectral energy
m1012  site:arxiv.org "modular energy" "Airy" conformal field theory sharp asymptotics smearing frequency uncertainty one mode interval local detections
m1013  "minimum" "Airy" "mean frequency" localization positive-frequency signals one-sided uncertainty time variance wave packet Airy zeros
m1014  "quantum bouncer" "mean energy" "time uncertainty" Airy minimum variance positive frequencies momentum spectrum mean frequency particle half line signal
m1015  site:arxiv.org positive frequency Airy function mean energy time variance uncertainty relation minimum semi bounded spectrum quantum time of arrival Airy optimal
m1016  site:arxiv.org "Airy function" "mean photon number" optimal phase estimation Heisenberg limit one sided Fock states initial sharp correction
m1017  site:arxiv.org "Airy function" "modular Hamiltonian" thermal exponential potential spectral asymptotic uncertainty operators sharp free field
m1018  "Airy" "Hardy space" spectral concentration one sided Fourier energy leakage optimal analysis Paley Wiener smooth exponential weight finite interval uncertainty
m1019  "minimum negative frequency" time-domain signal concentrated "Airy" half-line time limited frequency mean spectral leakage sharp asymptotics
m1020  "photon" "mean frequency" "negative frequency" "Airy" optimal photon detector time localization quantum speed limits
m1021  "compactly supported" positive frequency concentration "finite Hilbert transform" numerical radius extremal eigenvalues restricted derivative norm negative fraction
m1022  site:arxiv.org "energy-time" uncertainty Airy upper bound positive frequency mean wave packet minimal time spread Kiukas Ruschhaupt Werner sharp
m1023  "local operator" "adjoint" Bekenstein full modular Hamiltonian chiral bound energy positivity action relative entropy vacuum detector
m1024  "mixedness" compactly supported local modes quantum scalar field energy minimized vacuum purity asymptotic bounds angular frequency "modular operator" citations "localizing quantum fields"
m1025  "Hegerfeldt" physical localization spatial upper estimate sharp lower bound frequency wave packets positive negative energy support 2026 site:springer.com
m1026  "approximate local modular quantum energy inequality" Hegerfeldt localization norm adjoint operator
m1027  negative frequencies mean energy leakage optimal state localization Fourier positive spectrum Airy time uncertainty physical frequency local excitation
m1028  modular Hamiltonian optimal localized wave packets positive frequency thermal weight energy inequality one particle interval Airy
m1029  site:hexagonmath.org "purity" vacuum energy "compact" field modes localization Bekenstein bound
m1030  site:hexagonmath.org "modular" Hegerfeldt smearing one particle quantitative Reeh-Schlieder bound energy temporal supports photon
m1031  site:hexagonmath.org quantum field localized wave packets "negative frequencies" sharp Airy one-sided leakage bound chiral
m1032  site:hexagonmath.org "vacuum" operator localization Hegerfeldt temporal quantum detectors click probability one photon false positive
m1033  "quantitative" "Hegerfeldt" leakage negative frequencies sharp "Airy" bound Finster Fourier localization energy Paley Wiener compact support 2026
m1034  "Exact Energy-Time Uncertainty Relation for Arrival Time by Absorption" Airy uncertainty positive energy CFT improvements references
m1035  "quantitative Reeh-Schlieder" "local operator" modular vacuum detector one particle chirality energy bound dark probability estimate 2026
m1036  site:arxiv.org finite Hilbert transform eigenfunctions log ratio interval bounded modular Hamiltonian smearing thermal continuity spectrum Fourier
m1037  site:arxiv.org "positive frequency" "compact support" "modular" compact time signals negative frequencies creation smearing optimum one-particle energy detector chirality Fourier
m1038  "Gaussian" "time-limited" signal "negative-frequency" energy bound negative spectral content minimal uncertainty exponential
m1039  "local modes" sharp bounds energy "mixedness" Grimmer energy lower upper bound vacuum quantum control quadrature variance high frequency smearing profiles Gao
~~~

## Additional feasibility check before choosing a physical example

28 December 2026 UTC. The rapid-decay examples do not meet the proposed cap of 2. Before treating the gate design as feasible, try a finite expansion in integrated Legendre polynomials. Use [DLMF 10.60.7](https://dlmf.nist.gov/10.60#E7) for the Fourier amplitudes and [10.22.57](https://dlmf.nist.gov/10.22#E57) for their Gram matrices. Vary the relative shapes of both quadratures. Look for any normalized orthogonal pair below the cap, or preserve a failed search and provide a separate reachable calibration example. This is a feasibility check, with no extremality claim from finite optimization. Additional web searches follow.

~~~text
m1040  "local modes" "mean energy" Gaussian mixedness smearing lowest possible energy fixed field support canonical pair optimal Legendre basis chiral current
m1041  positive energy time limited pair minimum mean photon frequency real antisymmetric Legendre spherical Bessel Weber Schafheitlin identity
m1042  site:dlmf.nist.gov product of Bessel functions integral t^-lambda Weber Schafheitlin 10.22.57
m1043  site:dlmf.nist.gov Legendre Fourier transform spherical bessel plane wave expansion Legendre polynomials
m1044  "compact support" "local modes" detector entanglement mixedness "polynomial" smearing vacuum canonical solution optimal ground energy harmonic oscillator RQP
m1045  site:arxiv.org minimum excitation energy of localized modes QFT smearing functions Legendre polynomials canonical oscillator mean frequency bound entanglement grades
m1046  site:arxiv.org "minimum energy" "local mode" localization cost quantum field theory Gaussian oscillator excitation local fields Knight states vacuum
m1047  "localized modes" "variance" ground state field oscillator Gaussian compact support minimum excitation energy mean frequency optimum smearing
~~~
