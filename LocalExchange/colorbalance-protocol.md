# 74F · Can one detector distinguish a common action from changing sensitivity with color?

1 January 2027 UTC · [Source 15856695](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/158566957434f0c21dbc74f06f305f4987a6bdc1) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Use [74E](doubleturn.md) on two narrow colors with a fixed clock, one apparatus and an unknown phase gain per energy that can vary with color. Take the amount to refer to **energy arriving at the chosen two meters**, divided by angular frequency. At first assume exactly one common nonzero deposit per active trial within each color, with blanks and unknown port fractions. Seek the smallest extra comparison needed to test equality of the two amounts. Then remove that assumption, distinguish unknown losses before both meters from an electronic gain and ask whether the readings themselves certify the preparation. The ordinary single-photon model uses energy proportional to frequency. A classical mixture delivering the same energies gives the same calibrated outputs.

* [Swordy et al., Fig. 5 caption, p. 5, and the phonon discussion on pp. 5–6](https://arxiv.org/pdf/2611.17350#page=5), preprint. Four optical wavelengths, energy gain separately calibrated for each data set from multiphoton peaks. A resolution study, with no independent inference of a common action law assumed here.
* [NIST high-accuracy cryogenic radiometer, “Nonequivalence Errors” and Table 1](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=103797#page=9), Applied Optics 35 (1996). Electrical and optical heat must have equivalent effects or a calibrated correction. This established aggregate measurement is a possible external control. Its published uncertainties at macroscopic power cannot be carried over to the proposed launches.
* [Williams et al., Appendix B, Eqs. (B1)–(B6)](https://arxiv.org/pdf/1908.06139#page=16), [Metrologia](https://doi.org/10.1088/1681-7575/ab4641). Power from photon counts already uses an energy-frequency relation. Ratios of power by independent transfer or substitution need no conversion from a photon count. Absolute SI traceability still needs a standard.
* [Gribonval et al., §2.2](https://arxiv.org/pdf/1111.7248#page=4), preprint version, discusses scaling ambiguity in blind calibration. Here each spectral response can scale separately. [64M](oneslope.md) already uses a calibrated energy transfer with controlled memory. [72X](manycolors.md) asks a different question about Gibbs weights and the dynamics of a coherent push.
* Screened radiometry, calorimetry, reference substitutions, photon momentum, blind gain and earlier/later optical sensor work. Selected papers, preprint versions and index records only. Neither the scaling ambiguity nor external calibration is new. Check the precise remaining claim about real reference rates, blanks and relative calibration. No priority claim.

## Registered comparisons

Use frequencies 1 and 1.6 in common units. Source A has action 1 at both colors, active fractions .75 and .60. Use conditional route 70/30, first phase per active pulse 1.8 and 2.2 radians. Source B has second action 1.2 with compensating meter response. Compare the full phase curves and indicated energies, then add one separately calibrated mean energy ratio. Try to defeat that control by varying transfer efficiency before both readings or splitting. Keep blanks. Check a changed color 1.31, a homogeneous scale change, an extra turn and loss as held-out diagnostics. Compare the simple direct count estimator with the two real reference settings. Include an independent numerical feasibility check and mesh refinement. Tolerance $10^{-9}$ for identities. Seed 74006.

One confirmatory contrast across the main two colors. Reject a common action in the stated blank-or-single-amount model only if 1 is outside the ratio interval. Use 262,144 independent launches per color and setting. Absolute rate biases at most .001 each. Independently measured ratio of true mean delivered energies with hard relative error at most .005. Exact frequency ratio and exact phase doubling. Use simultaneous Hoeffding coverage .999 over eight tails, check worst covered power for a 20% change and simulate 20,000 repetitions to five standard errors plus .0001. Include a descriptive 1024 per cell. If measured biases or calibration uncertainty exceed the allowances, recompute the interval. A non-rejection does not certify constant amounts.

## Search log

~~~text
electrical substitution radiometry photon energy resolved optical calorimeter transition edge sensor absolute calibration optical photon energy wavelength dependence pulse-height nonlinearity electrical pulses
optical transition edge sensor energy calibration electrical heater pulses photon frequency absolute energy nonproportional response single photon nonlinear energy loss wavelength dependence
"electrical substitution" "single photon" calorimeter reference heat pulses microcalorimetry calibration photon pulse heater thermalization losses optical energy equivalence
site:arxiv.org transition edge sensor calorimeter optical pulses absolute energy calibration photon wavelength single photon heater nonlinearity pulse energy energy loss
"Planck constant" determine directly "calorimeter" optical photons electrical substitution radiometer count frequency measurement photon energy test
detector spectral response energy calibration without known energy photon gain identifiability common scale self calibration heat electrical substitution radiometry quantum flux
site:arxiv.org photon calorimeter calibration optical wavelengths absolute energy frequency test energy proportional quantum Planck constant two photon
"quantum efficiency" transition edge sensors correction signal collection efficiency differences light pulse energy collection efficiency electrical optical phonon escape
site:nist.gov electrical substitution radiometer non-equivalence sources uncertainty optical electrical heating thermal non-equivalence 2025
site:nist.gov cryogenic radiometer spectral responsivity uncertainty optical equivalence heater electrical substitution high accuracy
site:nist.gov radiation pressure optical power meter laser high reflectivity Planck constant measurement force normal photon pressure momentum monochromatic reflected
site:arxiv.org nonlinearity optical photon TES energy escaping hot phonons superconducting detector energy response optical calorimeter 2025 2026
"calorimeter" "optical photons" energy loss substrate tungsten single photon energy collection efficiency transition edge detector energy budget nonthermal 2026
"photon energy" "electrical substitution radiometry" optical quantum single photon flux calibration transition edge calorimetric quantum radiometry comparison optical photon counting standards 2025
electrical substitution radiometry photon flux comparison "photon momentum" "photon count" Planck constant three different optical power traceability NIST 2020
absolute energy calibrations equation optical transition edge sensors optical photon calibrate laser different wavelength pulse height nonlinearity two and three optical photon energy
"radiometry" "photon counting" absolute power photon flux cryogenic electrical substitution Planck constant optical power 2024 NIST calibration primary standards quantum radiometry uncertainty
site:arxiv.org "photon counting" "cryogenic radiometer" quantum radiometry photon flux power meter optical power calibration Planck constant 2026
"inverse participation ratio" "photon" nonzero detection probability cosine photon energy moments calibration two measurements Cauchy inequality
site:arxiv.org blind gain calibration unknown input scale ambiguity graph identifiability sensing gains scaling reference calibration
"planck constant" "energy per photon" optical measurement different wavelengths calorimeter combination two photon camera nonlinearity responsivity ratio
site:arxiv.org "photon energy" "Planck constant" frequency proportionality verification energy calibration superconducting calorimeter wavelength harmonic energy law observation
"photon energy" "electrical substitution" absolute irradiance photon counting experiments calibration optical power NIST 2026 photon flux comparison
~~~
