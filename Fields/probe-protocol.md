# 26K · Does a finite probe see every occupied level?

28 December 2026 UTC · Input [4efca14](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4efca14b6b25513dddcb055e2761cdc994ffc670) · [26J probabilities](approx.md)

**Smallest claim for review.** An initially unexcited two-state probe has detuning $n\chi$ conditional on oscillator number $n=0,1,\ldots$. Can one drive it to flip exactly for the vacuum and never for any occupied level in a finite time? Compare finite sequences of rotations and dispersive waits with a simultaneous bounded drive. Ask for minimum duration, a realizable pulse shape, its squared amplitude integral, and the fate of the relative phases between occupied levels. Distinguish this binary probability test from a full ideal projection instrument. Assume the number operator and Born rule throughout.

## What was already known

* [Oi, Potoček and Jeffers, Phys. Rev. Lett. 110, 210504 (2013)](https://doi.org/10.1103/PhysRevLett.110.210504), [preprint Eq. 3 and discussion](https://arxiv.org/pdf/1207.3011). Nondemolition vacuum versus its complement, including coherence recovery, already has a proposal by adiabatic passage, subtraction and restoration in a three-level atom. No claim to have invented this measurement.
* [Krisnanda et al., PRX Quantum 6, 010303 (2025), Eq. 2, Fig. 2 and App. B1](https://arxiv.org/pdf/2403.03080) implement number selection with a Gaussian qubit pulse. Their mapping is approximate. [Landgraf et al., Phys. Rev. Lett. 133, 260802 (2024)](https://doi.org/10.1103/PhysRevLett.133.260802), [Eqs. 2–3 and Fig. 1](https://arxiv.org/pdf/2310.10498), compensate coherent errors in targeted SNAP operations. Their optimization threshold is specific to the desired gate. [Blais et al., Rev. Mod. Phys. 93, 025005 (2021), Eq. 44](https://arxiv.org/pdf/2005.12667) give a crucial limitation. The dispersive approximation has a critical photon number. An unbounded exact linear shift in this study is an ideal Hamiltonian premise.
* [Zeytinoğlu, Phys. Rev. Research 8, 023208 (2026)](https://doi.org/10.1103/xsgf-txnq), [Fig. 1 and Eq. 6](https://arxiv.org/pdf/2409.05186) on approximate generalized parity and [Fong and Lau, Phys. Rev. A 114, 032608 (2026)](https://doi.org/10.1103/gdbf-cjz4), [Eqs. 23–25, 56 and 60](https://arxiv.org/pdf/2508.20261) on **exact** modular measurements using one ancillary qubit. This covers an exact vacuum test for a bounded occupation range by choosing a larger modulus. Higher multiples are indistinguishable from zero. The distinction between getting a modulus and getting the vacuum on the entire ladder is central here.
* [Magland, arXiv thesis 0903.4363, Thms. 1.5.1, 1.6.1, 1.7.3](https://arxiv.org/pdf/0903.4363) gives the continuous and discrete selective excitation framework and discrete energy formula. The parametrization by a regular reflection ratio fails at complete inversion. Use Shinnar–Le Roux polynomial factorization as prior methodology. Fejér–Riesz, spectral factor choice, Fourier uniqueness on a strict arc and log energy integrals are standard mathematics.
* [Vaibhav, J. Phys. A (2018)](https://doi.org/10.1088/1751-8121/aad9ab), [Thm. II.11](https://arxiv.org/pdf/1806.03877), and [Shepelsky et al., IEEE Trans. Commun. (2020)](https://doi.org/10.1109/TCOMM.2020.2973265), [Def. 2.4 and Thm. 2.6](https://arxiv.org/pdf/1907.01331), rigorously address compact support from the off-diagonal nonlinear Fourier spectrum. Both require $|b|<1$ on the real axis. Vaibhav also requires vanishing boundary values for the inverse Fourier data in that theorem. The present target needs equality at zero. [Chimmalgi and Wahls, Entropy 22, 639 (2020)](https://doi.org/10.3390/e22060639), [Eq. 14, Remarks 1–2, Thm. 2 and Eqs. 22–23](https://repository.tudelft.nl/file/File_c7dbbcd5-b666-4588-bf79-e335b0caa946?preview=1) explicitly include sinc carriers and bound power even with isolated singularities. They flag the existence and energy identity at saturation as assumptions in that comparison. The sinc spectrum itself is familiar. Check its exact realization and coherence in this particular readout without inferring existence from a strict inequality.

Followed older and newer work by cited title, overlap, apparatus and mathematical equivalence, including phase estimation, spin inversion, NMR and optical communications. One PMC text required a browser challenge, the Delft copy was accessible. The arXiv PDF 2409.13025 failed to open. No claim of priority, or of excluding subsequent or differently named results.

## Frozen comparisons

1. Use dimensionless duration $T=\chi t$ with $\chi>0$ angular. Work in a rotating frame. Assume perfect isolation and no relaxation. Set the ground energy of the probe to zero. Compare a finite set of probe rotations separated by conditional phase waits against a simultaneous control $H_n/\hbar\chi=\left(\begin{smallmatrix}0&-i\bar u\\iu&n\end{smallmatrix}\right)$, always acting through one probe. The real single-axis drive is the primary positive construction. Try complex phase modulation against lower bounds. Allow a nonzero endpoint drive switched off at the boundary. Reject any proof by finite truncation of oscillator number. Ask separately whether the postmeasurement state on the occupied sector is preserved up to a common phase or ordinary free rotation. Track action and probe energy.
2. At $T=2\pi$, test a constant resonant half-turn and a synthesized pulse. Check the polynomial response at all residues for small meshes. Compare spreading the rotations over finite cells to applying them as instantaneous rotations. Try to detect an error that escapes to increasing occupation number with mesh size. Test the continuous limiting response at noninteger detunings. Use independent integration, duration refinement and a missing or perturbed control. Target absolute $10^{-7}$ on the polynomial and integration checks, $10^{-5}$ on limiting populations at the finest mesh for fixed offsets. Hold out $n=7,31$, offsets $0.37,2.25$ and high multiples of the mesh. Test the occupied relative phase on $(|1\rangle+|2\rangle)/\sqrt2$. A nonzero phase error defeats an uncorrected ideal instrument even with perfect populations.
3. Carry the clipped single4 oscillator at cutoff 4 and 1% residual area from 26J. Hold out mix0 at cutoff 6. Keep unconditional vacuum and one-photon rates from conventional theory, compare number-resolved weights or generating functions, and bound the omitted tail. Target $10^{-7}$ absolute agreement in the primary rates for the finest ideal finite-width implementation. Retain the parity-only and shortest wrong-modulus controls. The wave with continuously adjustable classical action drives a continuously detuned probe. It lacks the calibrated integer grid and a rule for one binary outcome. No new action scale or spontaneous click is assumed.
4. For a prospective test prioritize a low-occupation Ramsey alias. Use calibrated $n=0,1,2$ inputs and the same probe and assignment, compare the three probabilities for a parity test and the synthesized drive. Plan simultaneous 95% coverage, absolute bias cap 0.01 per probability and 0.04 statistical half-width. Keep misses. Test an occupied relative phase separately if relevant. No fit to these data, hardware run or claim of new physics.

## Query log

28 December 2026 UTC. Scholarly m1313–14, 1333–34, 1352–54, 1372–74, 1392–93, 1412–14, 1430–31, 1446–47 and 1461–62. Web otherwise.

~~~text
m1296  site:arxiv.org vacuum state measurement breaking nondestructive photon number threshold QND nondemolition measuring vacuum versus nonvacuum cavity ancilla photon projection preserves coherence
m1297  site:arxiv.org vacuum projection photon non vacuum state single qubit selective pulse QND dispersive readout binary vacuum projector coherent measurement
m1298  site:arxiv.org circuit QED selective pi pulse vacuum photon selective transition qubit cavity higher photon number SNAP pulse crosstalk limit dispersive
m1299  site:arxiv.org dispersive readout number selective pulses "vacuum" threshold photon counting qubit photon number selective transition
m1300  site:arxiv.org "vacuum" versus "non-vacuum" Lüders photon number measurement projection cavity QED qubit nondemolition subtracting one photon measuring
m1301  site:arxiv.org "vacuum" "nonvacuum" photonic nondemolition measurement vacuum projective preserving coherence cavity QED adiabatic dark state
m1302  site:arxiv.org finite duration exact photon number selective qubit pulses dispersion speed limit photon selective fock state detection
m1303  site:arxiv.org optimal speed limit photon number selective transmon dispersive control pulse SNAP pulses cavity exact control simultaneous selective synthesis
m1304  site:arxiv.org "vacuum" projector oscillator dispersive QSP phase estimation bosonic quantum signal processing photon-number filtering mod
m1305  site:arxiv.org quantum signal processing bosonic "photon number" vacuum state filtering cavity dispersive resolution time
m1306  site:arxiv.org cavity microwave dispersive phase estimation number measurement Haroche photon number alias modulo photon number distribution QND
m1307  site:arxiv.org cavity QED measurement photon number phase estimation binary digits modulo Ramsey photon nondemolition measurements parity optimized
m1308  site:arxiv.org "photon-number-selective" pulses shaped drive designed avoid off-resonant leakage dispersive qubit pulse speed photon number
m1309  "photon number selective" "time" minimum pulse duration time dispersive photon qubit number selective SNAP pulse speed limit
m1310  "vacuum or not" measurement QND optical qubit projection coherence preservation pulse dispersive number cavity
m1311  site:arxiv.org distributed quantum non-demolition vacuum projection coherent amplification phase selective Fock pulse qubit vacuum number register
m1312  site:arxiv.org photon number discrimination phase coherent information time limit speed dispersive probe modulo spectrum number quantum interrogation threshold
m1313  exact vacuum selective measurement photon number coherent ancilla dispersive cavities binary measurement quantum nondemolition cutoff pulse energy
m1314  controlling photon number selective qubit pi pulse circuit QED speed limits selectivity integer spectral comb exact duration pulses
m1315  site:arxiv.org compact support inverse scattering pulse design min energy exact excitation profile sinc two level systems SU(2) nonlinear Fourier transform Bloch
m1316  site:arxiv.org inverse scattering finite duration b coefficient pulse compact support focusing Zakharov Shabat entire functions nonlinear Fourier characterization zeros scattering
m1317  site:arxiv.org exact selective pulses finite time control infinite set spins frequency comb equidistant resonance Bloch ensemble selective excitation
m1318  site:arxiv.org "Shinnar-Le Roux" compact support continuous pulse exact inverse scattering Bloch magnetization profile sinc nonlinear Fourier
m1319  site:arxiv.org "Sinc" inverse scattering nonlinear Fourier transform b modulation finite signal support time-limited waveforms Zakharov Shabat continuous SU2 compact support
m1320  site:arxiv.org quantum signal processing continuous time entire functions Bernstein class bandlimited controls Hamiltonian oracle access nonlinear Fourier transform
m1321  site:arxiv.org continuous quantum signal processing pulse design exact converse inverse scattering bandlimited functions entire quantum controls nonlinear Fourier transform compact support
m1322  site:arxiv.org "continuous-time quantum signal processing" pulse shaping filter spectral selectivity inverse scattering MRI query complexity
m1323  site:arxiv.org eigenstate filtering exact integer spectrum ground state preparation spectral gap sinc quantum amplitude inverse time filter ancilla energy distribution
m1324  site:arxiv.org phase estimation exact projection zero energy equally spaced integer spectrum ground states sinc uniform superposition finite time energy measurement
m1325  "selective excitation" "inverse scattering" time limited compact support pulses MRI Epstein theorem continuous finite duration b modulation
m1326  "Bloch" "inverse scattering" exact rect pulse sinc profile finite time minimum energy selective excitation MRI phase
m1327  "b-modulation" support transmission pulses sinc synthesis nonlinear Fourier transform Zakharov Shabat compactly supported potentials theorem
m1328  "nonlinear Fourier transform" "sinc" "pulse" inverse scattering compact support b coefficient selective excitation MRI root real zeros
m1329  "quantum signal processing" "continuous" nonlinear Fourier transform SU(2) exact band-limited functions compact pulses Hamiltonian control
m1330  site:arxiv.org exact pulse design "ensemble" integer frequencies frequency-selective excitation infinite ladder spin solution selective control speed limit
m1331  site:arxiv.org simultaneous control infinite collection spins integer frequencies resonance exact minimum time inversion quantum control Bloch
m1332  site:arxiv.org "selective" time optimal simultaneous control whole spin ensemble NMR specific offset bound dephasing
m1333  continuous pulse selective excitation of a single spin in infinite set equidistant frequencies ensemble control Bloch equations inverse scattering exact
m1334  minimum time compact pulse shape excitation probability discrete comb selective inversion frequency detuned two level systems spins sinc function exact nonlinear Fourier transform
m1335  "vacuum-or-not" "measurement" photon nondestructive coherent states design vacuum projection Oi adiabatic
m1336  "Measuring nothing" vacuum "projection" photon cavity state removing single photon Oi Potocek Jeffers
m1337  "vacuum or not" "measurement" implementing qubit coherent state decoding threshold photon optical QND cavity
m1338  "photon number" "vacuum" "selective" rotation dispersive Fock finite pulse qubit 2025 fast SNAP speed limit coherent errors
m1339  "single" "vacuum-selective" pulse transmon dispersive errors phase cavity QED vacuum selective pi gate
m1340  "coherent errors" SNAP gates limit dispersive photon number selective exactly finite gate duration
m1341  "selective" photon numbers "quantum signal processing" QSP photon number modulo threshold projection state measurement ancilla dispersive Hamiltonian
m1342  "photon number" quantum signal processing modulo "dispersive" phase qubit bosonic modular measurements finite resolution gate Aliasing
m1343  "vacuum projector" "dispersive" "photon" selective phase gate cavity "vacuum" pulse design optimal time
m1344  "photon number" "sinc" selective pulses photon cavity selective π pulse dispersive sinc spectrum Fourier exact pi
m1345  "selective" "SNAP" dispersive "sinc" zeros qubit control leakage gate time π pulses pulse shaping 2026
m1346  site:arxiv.org "selective" "SNAP gates" optimal gate time removal of coherent errors dispersive
m1347  site:arxiv.org "vacuum" "Oi" "nothing" measuring vacuum cavity field projection state
m1348  site:arxiv.org "vacuum or not" measurement non-demolition nonvacuum state projection coherent laser microwave
m1349  site:arxiv.org "QSP" modulated photon number "dispersive" bosonic qubit generalized parity measurement quantum signal processing
m1350  site:arxiv.org "minimum duration" SNAP gates dispersive fast control exact coherent errors finite minimum time pulse photon number
m1351  site:arxiv.org "maximum" "photon number selective" pulse cross-talk SNAP photon cavity bosonic "number-selective" selective limit Fourier
m1352  vacuum-or-not measurement projection photon Oi
m1353  photons SNAP optimal speed selectivity limit in the dispersive limit exact errors
m1354  Quantum Signal Processing mod photon number generalized parity dispersive readout bosonic error correction minimum time
m1355  site:arxiv.org "b-modulation" time limited support nonlinear Fourier inverse scattering signal duration finite duration compact support
m1356  site:arxiv.org "time-limited" Zakharov Shabat time-limited signal b coefficient Vaibhav necessary sufficient time interval Fourier support
m1357  site:arxiv.org "b-modulation" nonlinear Fourier synthesis b-support inverse scattering theorem short signals reflection arbitrary bandlimited b
m1358  "b-modulation" inverse theorem "exact" time limited b profile finite support nonlinear Fourier amplitude equals 1 zeros
m1359  "Zakharov-Shabat" "b-modulation" "real zeros" compact support solutions sinc b theorem support no spectral singularities
m1360  site:arxiv.org continuous nonlinear Fourier transform "SU(2)" "compact" real zero inverse scattering nonlinear Paley Wiener theorem focusing half line
m1361  site:arxiv.org continuous "SU(2)" nonlinear Fourier transform discrete inverse compactly supported pairs l2 characterization Paley Wiener Zakharov
m1362  site:arxiv.org "continuous quantum signal processing" frequency profile inverse theorem block encoding arbitrary bounded entire functions
m1363  site:arxiv.org "continuous-time" "quantum signal processing" Hamiltonian oracle exact function limit entire bandlimited converse continuous quantum signal processing nonlinear Fourier transform
m1364  "quantum signal processing" "continuous time" continuous limit Hamiltonian bandlimited arbitrary function inverse scattering problem Paley Wiener time optimal pulses unitary
m1365  "Bloch" "finite duration" Epstein Magland pulse synthesis exact compact support theorem zeros b profile inverse scattering selective excitation
m1366  "finite duration" selective excitation "sinc" "Bloch equation" rectangular magnetization profile sinc exact inverse scattering theory duration finite
m1367  "selective excitation" "compactly supported" potential pulse bound states theorem MRI reflection coefficient b Zakharov Shabat NMR
m1368  "SU(2)" inverse scattering "sinc" finite pulse nonlinear Fourier transform exact continuous design piecewise train spin inversion
m1369  site:arxiv.org selective pulse "sinc" bandlimited exact excitation profile NMR finite duration min time Shinnar Le Roux continuous inverse scattering
m1370  site:arxiv.org "selective excitation" Bloch equation compact support inverse scattering minimum energy trace formula RF spin pulse
m1371  site:arxiv.org "inverse scattering" "spectral singularities" nonlinear Fourier transform compact support b modulation SU2
m1372  Compact support b-modulation inverse scattering Zakharov-Shabat focusing nonlinear Fourier transform signals duration b smooth
m1373  continuous time query algorithms quantum signal processing bandlimited theorem sinc inverse control selective spin pulse
m1374  quantum ensemble of spins discrete frequency offsets time optimal exact individual selectivity number displacement via nonlinear Fourier transform NMR
m1375  exact vacuum projection "measurement" Lüders degenerate subspace "vacuum" non destructive nondemolition dephasing photon number preserving coherence false positive dispersive Berry phase
m1376  "vacuum or not" measurements preserve coherence phase entanglement vacuum nondemolition cross Kerr phase probe exact coherent QED
m1377  "vacuum-selective" phase dispersive nonlinear cavity AC Stark pulse phases corrections number SNAP gates infinite cavity control
m1378  site:arxiv.org selective pulse unwanted ac Stark shifts unaddressed photon states phase dispersive SNAP quantum control pulse exact cQED
m1379  site:arxiv.org NO-GO photon-number dispersive "infinite" "controllability" selectivity SNAP exact finite control photon number unbounded spectrum
m1380  site:arxiv.org "control" "infinite" dispersive oscillator exact control reachable unitaries qubit bosonic system SNAP photon number affine
m1381  site:arxiv.org Ramsey filtering detection zeroth Fock states phase estimation finite quantum query projection filter arbitrary large integers almost periodic
m1382  site:arxiv.org spin inversion detuning equally spaced offsets exact control infinite ensemble spins resonant selective inversion 2 pi pulse
m1383  site:arxiv.org "power" b-modulation finite-support Boffetta Osborne inverse nonlinear Fourier Zakharov pulse zeros bound states peak "real"
m1384  nonlinear Fourier theorem su2 compact support pulse minimum energy trace log continuous time convergence hard pulses Shinnar Le Roux theorem Magland Bernstein optimal control
m1385  "exact" Shinnar Le Roux "hard pulse" "convergence" soft pulse limit discrete inverse scattering Bloch finite duration
m1386  site:arxiv.org "Cayley-Klein" finite pulse SLR impulse limit pulse synthesis uniform hard pulse convergence minimum energy
m1387  time-bandwidth product inversion zeros discrete offsets minimum energy Bernstein entire function sample zeros Hardy complete semicircle spin NMR
m1388  site:arxiv.org "sinc" eigenvalue integer nonzero zero phase estimation real Hamiltonian simulation query lower bounds exact projection
m1389  "quantum" speed limit discrete detuning frequency selectivity pulse duration exact projection spacings sinc lower bound quantum sensing interrogation
m1390  site:arxiv.org "exact" Lüders vacuum projection measurement rotation conditional ancilla dispersive vacuum cavity Oi quantum optical nondemolition preserving photon number
m1391  site:arxiv.org quantum query noncommuting phase oracle timing bandwidth exact integer spectrum projector short time lower bound filter
m1392  quantum Zeno QND photon number phase coherences vacuum or not selective measurements dispersive cavity
m1393  exact compact time pulse inverse scattering SU2 nonlinear Fourier hard pulses theorem Shinnar Le Roux construction NMR
m1394  "Generalized Parity Measurements" "quantum signal processing" exact periodic filter photon number eigenvalues followup precise modular generalized parity QSP
m1395  "Generalized parity" "photon" "signal processing" exact generalized parity measurement quantum cavity 2026 exact function Dirichlet
m1396  site:arxiv.org "modular" "SNAP" phase generalized parity "QSP" uniform spectral filtering cavity qubit 2026
m1397  site:arxiv.org "generalized parity" deterministic exact measurement modulo r qubit oscillator generalized parity function polynomial exact trigonometric
m1398  site:arxiv.org "vacuum projector" quantum signal processing circuit class qubit ancilla Rabi selective number filtering harmonic quantum state strict minimum measurement time
m1399  site:arxiv.org "nonlinear Fourier" "SU(2)" quantum signal processing bandlimited function continuous symmetric pulse limit compact support theorem
m1400  site:arxiv.org "nonlinear Fourier" sinc barrier b-modulation "real" eigenvalues spectral singularities b inverse focusing compactly supported pulse saturated
m1401  "SNAP" "generalized parity" photon number qubit Fourier transform number arbitrary Fock selective "exact" realising control
m1402  "b-modulation" "spectral singularities" one real zero saturated bandlimited optical waveform sinc single pulse inverse scattering
m1403  site:arxiv.org "sinc" "b-modulation" finite support nonlinear Fourier inverse scattering direct scattering unit amplitude limit
m1404  "b-modulation" "equal to one" time domain signal singularities zeros b=1 maximum amplitude bound real zero nonlinear Fourier
m1405  site:arxiv.org nonlinear Fourier synthesis compact support "real zeros" focusing Paley-Wiener SU(2) spectral singularity
m1406  site:arxiv.org uniform phase estimation filter "projector" "quantum signal processing" Dirichlet kernel trigonometric polynomials finite ancilla energy interval
m1407  "Dirichlet kernel" phase estimation QSP "single ancilla" exact zero filter sin quantum signal processing ground state projection integer
m1408  site:arxiv.org "selective" "time-optimal" arbitrary frequency comb inhomogeneous ensemble spins NMR shaped pi pulse minimum time bound
m1409  "Shinnar" maximal longitudinal saturation discrete filter nonlinear Fourier positive pulse sinc equiripple exact spin pulses
m1410  "Quantum Signal Processing" "Dirichlet kernel" modular parity QSP filter near optimal phase projector
m1411  site:arxiv.org "Paley-Wiener" "nonlinear Fourier" focusing compact support bounded singular continuous Zakharov Shabat bandlimited scattering
m1412  quantum signal processing Dirichlet kernels quantum filtering generalized parity exact modular measurements number selective phase
m1413  finite support nonlinear Fourier transform sinc b-modulation maximal amplitude spectral singularity time limited energy saturated upper bound
m1414  controls resonant inversion all off-resonant integer detunings exact selective pulse sinc spin NMR
m1415  "b-modulation" nonlinear Fourier optimal trace energy sinc signal real axis singularity upper power Theorem 2021 saturated
m1416  "Nonlinear Fourier spectrum characterization of time-limited signals" DOI Shepelsky 2020
m1417  "Compactly supported" discrete approximations hard pulses "inverse scattering" Epstein singular real zero maximum amplitude magnetization pulses linear phase saturation SLR
m1418  "exact" "b-modulation" sinc spectrum scattered pulse maximum energy singularity "Zakharov" Sinc nonlinear frequency division multiplexing
m1419  simple proof "Carlson's theorem" entire exponential type pi uniqueness Fourier transform positive integers half lattice
m1420  "two-level" exact "sinc" spectrum population inversion detuning pulse shape inverse scattering Zakharov Shabat pulse design shaped pulse selective inversion spin response frequency grid
m1421  site:arxiv.org quantum signal processing minimum time theorem exact projectors generalized parity bandlimited quantum control excitation zero function integers entire function
m1422  site:arxiv.org discriminating Hamiltonians integer multiples "exact" algorithm qubit ambiguity optimal control continuous time sum integer frequency one sided spectrum
m1423  site:arxiv.org spin ensemble inhomogeneous Bloch control "equidistant" selective excitation integer detunings exact frequency selectivity all moments NMR alignment pulse
m1424  site:arxiv.org "vacuum" "uncompute" nondemolition dispersive measurement coherent outcome proof eigenvalue vacuum projector ancilla phase feedback
m1425  site:arxiv.org quantum nondemolition coarsening measurements coherence preservation QND modulo generalized parity dephasing echo ancilla uncomputation cavity qubit phase
m1426  site:arxiv.org control off-resonant Bloch Siegert Stark shift infinite spectral selectivity unwanted phase pulse detuning inverse detuning coefficient laser
m1427  site:arxiv.org "SLR" "sinc" exact phase linear phase pulse polynomial minimum-phase uniform RF positive support inverse scattering nonlinear coefficients
m1428  "site:arxiv.org" "Dirichlet" quantum signal processing nondemolition zero-measurement phase projector states quantum filters Zeytinoglu Fong oscillator finite cutoff
m1429  site:arxiv.org complete characterization "SU(2)" pulse energy nonlinear Plancherel continuous inverse oscillatory Zakharov-Shabat transmission saturation zeros
m1430  "Bloch" ensemble exact selection inversion of single frequency equally spaced spins infinite set Paley-Wiener selective excitation
m1431  control conditional photon-number selective pulse time optimal dispersive exact excitation infinite sequence frequency comb spectral gaps all Fock levels
m1432  "Bounds on the Transmit Power" "b-modulation" "singularities" pulse existence Chimmalgi Wahls spectral singularities compact support 2025
m1433  "Chimmalgi" "spectral singularities" b-modulated existence support Fourier singular signal b modulation sinc 2024 solutions
m1434  "b-modulation" "singularities" nonlinear Fourier compact support construction 2026 theorem extension of Shepelsky zero real axis
m1435  "b-modulation" Shepelsky "spectral singularities" real axis inverse scattering convergence signals complete range support theorem 2025
m1436  "Zakharov-Shabat" spectral singularities real zero trace identity focusing NLS compact support inverse theorem optical b-modulation inverse transform time limited
m1437  "nonlinear Fourier" "trace formula" SU2 spectral singularities focusing nonlinear Schrödinger Plancherel theorem real zeros scattering compact support
m1438  "continuous" nonlinear Fourier transform SU(2) L2 convergence quantum signal processing energy compact support pulse modulation 2026
m1439  site:arxiv.org real singularities focusing "nonlinear Fourier" compact support Zakharov Shabat inverse problem scattering coefficient spectral singularities Volterra 2025 theorem
m1440  "Fast quantum control of cavities" SNAP "selective" 2026 SNAP error threshold quantum signal processing duration 2025 analytical control photon numbers
m1441  "Engineering non-Gaussian bosonic gates" "modular" photon number measurement Fong QSP 2026 exact
m1442  site:arxiv.org qubit "vacuum-selective" pulse calibration transmon cavity vacuum number microwave photon detector Gaussian dispersive
m1443  site:arxiv.org "single-photon" "vacuum" nondestructive detection transmon pulse photon number Fock Ramsey parity dark counts
m1444  site:arxiv.org "dispersive approximation" breakdown photon-number qubit limit critical photon number Blais exact sqrt n high photon
m1445  site:arxiv.org "spectral singularities" trace formula energy focusing NLS compactly supported potential zeros inverse transform Zakharov Shabat real axis
m1446  generalized parity photon number single qubit filtering vacuum number photon signal processing Fock-selective pulse excitation
m1447  exact recovery spectral singularities nonlinear Fourier transmission bounds b modulation signals support
m1448  "Shinnar" "Le Roux" positive pulse no sign changes nonlinear Fourier Dirichlet kernel exact pulse minimum phase inverse scattering
m1449  "selective" "sinc" Bloch pulse profile minimum phase solution positive Shinnar Le Roux focus pulse shape positive phase characteristics
m1450  "nonlinear Fourier" compact pulse "positive" Zakharov Shabat bound b sinc direct inverse coefficients nonnegative pulse envelope sinc
m1451  positive amplitude minimum-phase optical filter design nonnegative pulses Fejer Riesz Schur algorithm trigonometric SLR continuous phase uniform radiofrequency pulse
m1452  "SLR" "hard pulse approximation" "convergence" pulse angles soft pulse Lipschitz continuous limit inverse scattering theorem Bloch
m1453  site:arxiv.org Shinnar Le Roux hard pulses to continuous pulses limit convergence compact support selective excitation Fourier uniform accuracy minimum energy
m1454  "hard pulse approximation" error bound Bloch dynamics detuning uniform frequency all approximation selective excitation pulse
m1455  "inverse scattering" "hard pulse" compactly supported NMR pulses sinc maximum amplitude spin Phillips Magland Ernst finite duration numerical convergence
m1456  bandlimited spin selective control exact "minimum energy" time-limited Bloch real pulse trace identity saturation Bloch NMR power trace formula analytic
m1457  site:arxiv.org "nonlinear Fourier transform" analytic monotonic discrete coefficients continuum limit compact support SU2 amplitudes continuous factorization bounded pulses
m1458  site:arxiv.org positive "Shinnar" "SLR" minimum phase selective excitation inverse scattering phase sinc pulse
m1459  site:arxiv.org "continuous pulse" "hard pulses" error frequency selective bound NMR ensemble control calibration robustness
m1460  time optimal control single selected resonant at equispaced Bloch frequency detuning zero nonzero harmonic pure vacuum inverse scattering duration fluence
m1461  exact selective pulses linear phase Shinnar Le Roux positivity SLR nonlinear Fourier discrete profile convergence bound sinc
m1462  MRI discrete inverse scattering theorem regularity inverse continuous pulses coherent sinc excitation singularity b profile
~~~
