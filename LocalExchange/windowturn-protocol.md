# 83F · What does one turn reveal about the amount in a time interval?

1 January 2027 UTC · [Source 7efeddfc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7efeddfc7c7b1fac29e67133152b0ecd80120a84) · [Plan](../RESEARCH_PLAN.md)

## Question before computing

Do relative phase comparisons force individual deposits to be whole in a proposed unit? Remove prescribed photon sectors. A launch carries a nonnegative finite measure $Q$ of deposited amount on a normalized time interval, in candidate units. The instrument on a random pair of equal cells reads the real characteristic function at one full relative turn. It can be a commuting meter or a calibrated phase probe on an additive classical record. All choices must refer to one consistent law over resolutions. There is no assumption of a Poisson process, independent arrivals or a known total. Test the prediction that the average dark probability distinguishes fractional atoms at order $1/N$ and nonuniform diffuse amounts at order $1/N^2$ in $N$ uniform cells, allowing a uniform continuous background. Compare random pairs with adjacent pairs. Try to remove background ambiguity using a second timing convention. Separate the logical status of assuming a joint measure from inferring the amount of a physical event.

## Nearest work

* [Lebedev, Lesovik and Blatter, Eq. (6)](https://arxiv.org/pdf/1603.03896#page=2), [published](https://doi.org/10.1103/PhysRevB.93.115140), give the qubit outcome in terms of a characteristic function in full counting statistics. [Riwar, pp. 3–5, including Eq. (6)](https://juser.fz-juelich.de/record/872614/files/PhysRevB.100.245416.pdf#page=3), [published](https://doi.org/10.1103/PhysRevB.100.245416), discusses periodicity, detector resolution and charge quantization. A time-dependent noncommuting current need not give a fixed positive measure across all counting protocols.
* [Wiener's lemma, Eq. (4.1) in these ergodic theory notes](https://fan.uni-wuppertal.de/fileadmin/mathe/reine_mathematik/funktionalanalysis/farkas/22ISEM-ErgTh.pdf#page=44), recovers squared masses of atoms from Fourier averages. Here the mass of each *cell* is inside a nonlinear periodic function, positions are not the Fourier variables and whole atoms are deliberately invisible. The fine-cell energy calculation also has the standard conditional-expectation interpretation on nested partitions. [Kallenberg, PDF p. 191, definition of a point process and dissecting systems](https://library.uoh.edu.iq/admin/ebooks/6552-foundations-of-modern-probability---olav-kallenberg.pdf#page=191), textbook, is relevant to the interpretation of an integer-valued measure.
* [52I](../OpticalStates/emptyarm.md) removes a common fractional phase shift using a calibrated empty arm and passive mixing. [35M](../OutcomeGeometry/local.md) uses a blank and variance bound. [82B](thirdturn.md) tests cumulative shifts with storage. Our question targets a relative-only scan of the *same time record*. The search covered increment conditions modulo one, wavelet and measure characterizations, counting field periodicity, citation follow-ups and finite resolution. Some sources were available only in snippets. These are elementary tools and we make no priority claim.

## Falsification and controls

Use independent uniform indices with replacement, retaining equal indices. Test all whole atoms, a fractional atom, a continuous density with and without a constant part, mixtures and a singular continuous law. Try using neighboring windows alone, simple dyadic siblings, and collapsing the probe to one detector tag. Distinguish almost-sure assertions from convergence of averages in the absence of moment bounds. Set the resolution-scaling coefficients before simulating. Compare enumeration, a direct phase interferometer and Bernoulli trials. Demand $10^{-10}$ absolute agreement between direct small-grid probabilities and the fast formula. Use at least one held-out distribution. Provide a single prospective finite-resolution rejection rule, report missed-event policy, systematic uncertainty and trial uncertainty separately. A fine-grid limit cannot by itself be verified by finitely many launches.

## Search log

~~~text
positive measure phase rigidity modulo integers adjacent intervals integer difference masses Dirac measure Lebesgue decomposition dyadic partitions integral currents
"integer-valued measures" "dyadic" drift charge uniform fractional part increments equal adjacent intervals modulo one Haar coefficients integer signed measure
"integer-valued" measure "intervals" differences integer multiples Lebesgue measure atoms Fourier integral charge quantization characteristic functional point processes
charge counting quantization "full counting statistics" periodicity 2pi fractional charges generator continuous spectrum time intervals relative phase detector partition
"full counting statistics" counting fields periodicity charge quantization time resolved characteristic function detector charge integrality measurements quantum transport Levitov counter
"integer-valued" measure on intervals non integer constant density "mod 1" circle valued Jensen Cauchy measurable equation
point process characterization total count increments differences intervals integer valued modulo random measures Haar integer coefficients charges split intervals density drift counting
integer degree quantization circulation measure boundary BV maps lattice constraint atomic singular part signed measures BV chain rule
integer valued Radon measure characterization all dyadic intervals adjacent equal mass differences integral subgroups total variation atomic plus Lebesgue
dyadic Haar coefficients integers measure integer valued differences of counts Haar decomposition random measure modulo 1 rigid charges
charge quantization "relative phase" "counting fields" pulse splitting zero-average charge counting time windows fractional charge quantum optical
"continuous" "Jensen equation" circle group multiplicative solutions measurable characters condition mapping intervals exponential function finite differences mod one
"Full counting statistics" charge quantization periodicity Levitov Lee Lesovik spin detector characteristic function arxiv equation phase measurement counting field
"fractional charges" "periodicity" full counting statistics detector charge quantization "2π" counting field Riwar detector resolution
full counting statistics "charge quantization" "detector" periodicity charge fractional measurement two detectors finite time detector geometry charge conservation
"integer valued" "random measure" characterization Kallenberg integral point measure counting measures Borel sets theorem integer-valued measures atomic lemma
"point measures" integer-valued lemma Borel measures every set integer valued point processes Last Penrose proposition proper
"Dyadic" "charge quantization" Haar wavelets bounded variation coefficients integer valued atomic characterizations
"Jensen" equation modulo one circle valued functional equations affine phase character measurable results stability additive maps torus
Ramsey interferometry measurable integer excitation number characteristic functions adjacent windows detectors quantum noncommuting charge measurement quasi probability
"Charge quantization" "counting statistics" superconductors measurement observer scale phase periodicity charge increments detector two-point field
"integer" "charge" quantum fluctuations interval differences shot noise fractional quantum hall measuring phase binomial local charge detectors 2 pi phase jumps full counting statistics
Wiener lemma Fourier average detects atoms mass partitions measure energy sums squares L2 density equal bins limit integer random measures
discrete difference energy histogram measure characterization absolute continuity L2 martingale dyadic partition differentiation bounded L2 energy recovery variance density
"full counting statistics" periodicity time dependent wavelet noise charge spectrum random measure two counting fields quantization characteristic functional
"quantization" measure square modulus characteristic functional Poisson process "integer-valued" point process random variables characterization Haar increments mod 1 Fourier moments
quantum point process local phase twists full counting statistics interval detector size counting fields boundary charge spectral law "charge quantization"
"Fractional charges in conventional sequential electron tunneling" charge quantization measurement statistics detector followup charge detector resolution Riwar distribution
"Optimal non-invasive measurement" counting statistics temporal charge pulse single qubit Ramsey limitations generalized counting statistics Keldysh
"integer-valued" "random measures" Kallenberg Lemma counting measures point processes representation Theorem Lemma 6.8
quantized measure fractional part charge phase Haar wavelet adjacent bins mean squared second difference point process charge characteristic function rigidity integer quantization
~~~
