# 31N · Which polarization leaves the nominally dark direction?

28 December 2026 UTC · [Starting commit 406d5b3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/406d5b37e3027d1661f73e092b5e39ab0a8bda33) · [Kinematics](recoil.md)

## Narrow question and priority screen

At one fixed recoil scale and near a right angle, can the **joint** distribution of incident settings and outgoing linear polarizations exclude every response that transfers each scattering-plane polarization only into itself? Allow those responses to fit the entire angular intensity. Assess a small finite cone without assuming a uniform detector response. Separate the classical dipole limit, minimally coupled scalar, free unpolarized electron and general polarization mixing.

* [Klein and Nishina, Nature (1929)](https://doi.org/10.1038/123349a0), historical notice. [Fano, JOSA 39 (1949), 859](https://doi.org/10.1364/JOSA.39.000859), transfer of partial polarization. [Modern matrix form](https://arxiv.org/pdf/2210.14669), §3.1 Eq. (3.2) and Fig. 2, fixes the scattering plane convention for an initially unpolarized electron. [Del Monte, Fabiani and Pearce](https://arxiv.org/pdf/2301.09934), Eqs. (2)–(6), standard angular law, recoil relation and modulation. These are established calculations.
* [Holstein, Am. J. Phys. (2006)](https://doi.org/10.1119/1.2338547), [§2 Eq. (9)](https://arxiv.org/pdf/gr-qc/0607045), gauge-invariant sum for a spinless point charge. [Robson and Sutanto, Int. J. Theor. Phys. (2001)](https://doi.org/10.1023/A:1017509612336), [Eqs. (II.20)–(II.25)](https://arxiv.org/pdf/hep-th/0605246), spin sum and polarization-resolved trace. Different formulations can yield the same cross section. [Quantum channels study](https://arxiv.org/pdf/2504.04077), §IV, Kraus operators and unobserved spins for a two-photon context.
* Closest direct comparison is [Sommerfeldt et al., 2026 manuscript](https://arxiv.org/pdf/2604.14748), Eqs. (5)–(9) and Fig. 6 discussion on p. 12. Both suppression at 90° and sensitivity to partial input polarization are explicit. Their calculations include bound electrons, 40 keV on hydrogen-like neon and 700 keV on hydrogen-like lead. Treat these effects as prior. A real target can change outgoing polarization even when an intensity approximation looks good.
* [Mitani et al., IEEE TNS (2004)](https://doi.org/10.1109/TNS.2004.835653), [Eqs. (2)–(4), Figs. 7–8](https://arxiv.org/pdf/astro-ph/0410126), 170 keV beam, modulation 43±3% versus 41±2% simulated, normalized with a detector model. This measures an azimuthal modulation, not our joint statistic. [Slant inverse Compton experiment, Natl. Sci. Rev. (2026)](https://doi.org/10.1093/nsr/nwag073), abstract, measures the two-dimensional outgoing polarization profile with relativistic electrons. It uses a different frame, aperture and source.

Search covered cited polarization matrices and more recent work on polarization transfer, detector response, spin and scalar amplitudes, polarimetric minima, angular acceptance and alternate transfer models. Historical items and some detector papers were accessible only by abstracts, references or indexing. No novelty claimed for the amplitudes, their limits or the value of a polarization analyzer. The remaining exercise is a response-independent inequality under explicitly bounded imperfections. A search miss establishes no priority.

## Decisions before deriving or computing

* Incident along z. Send equal randomized horizontal D and vertical B linear settings. Observe a cone centered on +x with half angle 3°. Resolve each outgoing ray into polarization in its scattering plane and perpendicular to it. In the null allow arbitrary nonnegative gains in each of the two plane channels but no transfer between them. Include one fitted model reproducing the free-electron intensity. Under both mechanisms use the same stationary target, energy and exposure and a common nonnegative angular weight. Standard comparator is tree-level Dirac scattering. Classical dipole scattering alone does not reproduce the specified energy loss.
* Check the analytic electron formula against the two tree diagrams with explicit spinors. Check transversality, an intentionally missing diagram, parallel and perpendicular inputs, the low-energy limit and a noncollinear tilted plane. Check angular integration independently by changing both coordinates or quadrature rules and refining. Simulate dimensionless energies .2 and .35, hold out .61. Check widths 1°, 3°, 10° and hold out 7°. Compare nominal and asymmetric weights. Tolerances $10^{-9}$ for identities and $10^{-6}$ for refined fractions. No fitting to simulated outcomes.
* For inference require $x$ in [.349,.351], angular support inside 3° including alignment, an incoherent fraction at most .001 of the opposite input at each setting, analyzer label errors at most .10 in each direction after acceptance, and other defects at most .001 of the population of recorded events. Include all absences in the yield. Use one rejection region at $6\times10^{10}$ independent scheduled launches. Require at least 50,000 complete records, a D fraction at most .058 of records and a joint D and reported perpendicular fraction at least .014 of records. For a bound split the diagonal null at a population D fraction .065. Require size below .01 and miss below .05 under the stated electron alternative with complete-record probability at least $10^{-6}$. Withdraw the design if the bounds fail. All calibration and yield tolerances are hypothetical.
* Illustrate with the 3° uniform cone at .35, input contamination .001, symmetric .08 label error and an electron yield of $1.2\times10^{-6}$ on the same flux scale as the models. Simulate one tenth and full exposure with seeds 3114001–2, retaining the four record cells and misses. Report exact marginal count checks with at least 99% simultaneous coverage. Check a response with mixing, a bad analyzer and wider acceptance as failure modes. No joint claim about other studies or additional discovery test.

## Search ledger

~~~text
n6187  linearly polarized Compton scattering perpendicular minimum 90 degrees spin zero black direction residual scattering spin 1/2 Klein Nishina angular distribution dipole geometry polarization
n6188  Compton polarimeter Klein Nishina cross section polarized finite acceptance modulation minimum 90 degree experimental synchrotron beam azimuth 100 200 keV
n6189  Compton scattering charged scalar polarized Klein Nishina spinless formula vector boson scalar QED laboratory frame low energy cross section
n6190  Compton scattering spin dependence Klein Nishina cross section scalar electron contribution radiation zero polarization amplitude minimum recoil
n6191  polarization geometric interpretation Compton angular distribution Thomson scattering circular polarization spin quantum correction polarized matrix Jones Mueller
n6192  polarization Klein Nishina cross section for charged spinless particles scalar QED Compton "polarized" spin zero formula Feynman Holstein
n6193  Compton cross section "spinless" Klein Nishina formula polarized scattering scalar QED classical vs spin 1/2 azimuth spin contribution
n6194  "Klein-Nishina" "spinless" recoil polarization elementary charged scalar mass formula cross section angular spin Compton scattering factor scalar target rest frame
n6195  measurement polarized Klein Nishina differential cross sections absolute photons 90 scattering high purity polarization 100 keV synchrotron azimuth minima recoil correction spin
n6196  Compton minimum polarization 90 Klein Nishina polarization modulation finite acceptance angle spin target polarized Compton camera measurements 177 keV
n6197  Klein Nishina decomposition incoherent isotropic term recoil polarized scattering spin interpretation finite recoil frequency cross section Compton angular
n6198  Barry Holstein gravitational Compton scattering factorization photon scalar spin zero laboratory Compton amplitude Thomson cross section helicity equations
n6199  Feynman diagrams scalar QED Compton scattering spin zero amplitude transverse polarization laboratory seagull term charged scalar Klein Nishina
n6200  compton scattering low energy polarized residual cross section target spin classical spin contribution nonrelativistic free charged spin one half scalar charged particle Thomson polarizability
n6201  spin zero particle Compton polarization cross section Proca elementary targets arbitrary spin scalar helicity factorization rest frame
n6202  Compton polarimeter linearly polarized photons modulation synchrotron calibration at 177 keV 90 degree scattering finite aperture experimental systematic
n6203  "Graviton Physics" Holstein DOI arxiv gr-qc/0607045 photon scattering 2006
n6204  "Compton Polarimetry" 2301.09934 doi Handbook chapter authors 2024
n6205  "A Prototype Si/CdTe Compton Camera and the Polarization Measurement" journal DOI 170 keV
n6206  polarized Klein Nishina 1929 original differential cross section polarisation Compton formula Klein Nishina DOI
n6207  2025 2026 experimental measurement degree polarization Compton absolute cross section high purity x ray Klein Nishina spin quantum differential polarimetry synchrotron linear polarization asymmetry
n6208  partial polarization mimics Klein Nishina recoil contribution to Thomson scattering polarimetry finite apertures modulation relative efficiency ratio method 90 deg 180 degrees
n6209  Compton polarimeter double ratio spin asymmetry azimuth acceptance modulation 90° systematic suppression beam detector systematic cancellation
n6210  quantum geometry Compton electron recoil cross section zero probability 90 degrees width polarized Stokes mutual scattering plane polarization angle Klein Nishina modulation
n6211  bound on polarimeter modulation amplitude arbitrary angular response polarization analyzer acceptance Compton polarimetry Klein Nishina Thomson contamination
n6212  Compton polarimeter high precision X-ray astrophysics polarimetry detector acceptance linearly polarized beam cross section localization angular modulation 2025 2026
n6213  Compton cross sections polarized incident light representation Klein Nishina two channels Mueller depolarizing factor spin scalar Compton scattering pure states spin contributions
n6214  Compton scattering Mueller matrix polarized photon circular unpolarized electron Fano transfer Jones depolarization polarization degree factor transfer Stokes forward scattering spin
n6215  photon quantum channel Compton scattering Kraus matrices target spin degrees of freedom Stokes formalism Klein Nishina outgoing degree polarization incident linearly polarization scattered 90
n6216  polarized Compton scattering Klein Nishina Fano Fresnel coefficient polarization Jones scattering amplitudes alternative model spin polarization vs intensity
n6217  polarizability scalar Compton scattering spin zero general invariant amplitudes electric magnetic structure extra term effect Fmunu squared pion polarizabilities angular distributions
n6218  determination intrinsic polarization versus angular response efficiency Compton polarimetry 90 degrees target depolarization synchrotron angular acceptance bound Klein-Nishina
n6219  Klein Nishina scalar electron polarization measurement scattering plane polarization output minimum along polarization direction depolarization linearly polarized scattered photon spin angular contribution 90 degrees unpolarized Fano
n6220  Compton polarization scattering 90 degree 100% polarized photons scattered along electric vector entirely unpolarized in scattering plane Fano scattering matrix analyzer photon polarizations
n6221  low-energy electron Compton polarimetry successive double scattering polarized photon depolarization 90 degrees differential cross section nonzero 2026 Stokes experiment 100 keV
n6222  nondepolarizing Jones Mueller axisymmetric plane of scattering reflection symmetry single Jones matrix mirror symmetric target parallel perpendicular polarization matrix diagonal optical scattering theorem
n6223  Relativistic Wave Equations and Compton Scattering hep-th/0605246 DOI publication cross section
n6224  Fano 1949 polarization Compton scattering Stokes matrix Phys Rev 1949 DOI 2210.14669 publication Monte Carlo polarized photons JINST
n6225  Klein-Nishina orthogonal channel scattering polarization degrees of freedom bound state Compton linearly polarized photons 2026 free electron photon depolarization zero dark direction
n6226  Compton photon polarization matrix differential cross section diagonal nondepolarizing Mueller azimuth tomography alternative to Jones Klein Nishina spinless scalar efficiency arbitrary finite acceptance bound
n6227  polarization photon transfer "Compton scattering" analyzer finite aperture crossed linear polarizers 90 degree scattering null bound polarimeter measured photon depolarization target spin
~~~
