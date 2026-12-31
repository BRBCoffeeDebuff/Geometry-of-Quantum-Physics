# 35J · Can two energy meters check one amount per mark?

29 December 2026 UTC · [Source 1f83918](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f8391832f557cc1cda162c97cf2e502f35c224c)

[35I](divide-proof.md) placed a count behind a quiet fraction. Even exact grouping of flags leaves the energy amount free. Consider one passive division of a narrow-band pulse with nonnegative, additive calibrated energy meters. Hypothesize a finite random list of positive energies before the division. Conditional on the entire list, allocate each term independently with the same known probability. This **extends** 35I to energy-bearing marks. There is no assumption of independent energies, a known number law or a count-resolving meter. Test a previously calibrated energy $e_0$ per term using only the two totals and reliable zeros on every launch. Treat an accessible detector output and the energy of the incoming pulse separately.

## Nearest results

* Saldanha et al., [NIM A (2017)](https://www.sciencedirect.com/science/article/abs/pii/S016890021730311X), [Eqs. 4–9](https://arxiv.org/pdf/1602.03150#page=4). A compound law with identical independent single-photoelectron response, linearity, a background calibration and count mean and variance gives the response mean and variance. Poisson occupancy simplifies the inversion. Here the energies can be arbitrarily correlated with each other and their number, including a fixed sum. No assumption of known count moments.
* [Flux and bunching from shot noise, §2.1 Eqs. 1–2](https://arxiv.org/pdf/1602.02335#page=3) treats balanced difference noise with chaotic light. [Blanter and Büttiker, review](https://arxiv.org/abs/cond-mat/9910158) covers the use of partition noise to infer charges. We take the partition variance as established. [Thinning and occupancy references](divide-protocol.md) give the generating function. The present comparison uses complementary probabilities, a square involving the **measured total on that trial**, and imbalance variance to check each amount.
* Searched detector gain, effective charge, splitting noise, marked random measures, void functionals, mixed weights and the specific complementary powers. Also checked prior [33W](../ActionScale/ports.md) and [30A](../Absorption/deposit.md). Access included arXiv texts, indexed snippets, cited predecessors and related detector papers. No claim of priority.

## Locked design

* Use $p=(\sqrt5-1)/2$ so the two complementary through fractions are $p,p^2$. Compare the squared difference between $p^N$ for the hidden count and $p^m$ for the measured total $m$ in units of $e_0$. Estimate its mean from the two zeros and the total. Then compare squared imbalance divided by $p(1-p)$ with the total, damping both by $\max(1,m)^2$ in the denominator. Try to prove exact necessity and sufficiency and a finite-error interpretation or obstruction. Compare with simply reading an energy histogram.
* Alternatives fixed at one mark of size 2 and two of sizes .5 and 1.5. Use two unit marks as reference. Treat this as a test of the universal unit model with arbitrary count against each control. Select positive half-gap thresholds, .002 total adverse bias on each mean, family risk .01 by a union bound, miss risk .01 per alternative. No selection of nonempty trials. These are feasibility calculations for an ideal experiment. No sample data.
* Include empty pulses, equal energies, correlated sizes, alternate partitions, many marks, lost terms, deposits supplied by another reservoir, and departures from independent routing. Test held-out inputs (.4,.6,2) and (.75,1.25,1,1). Compare direct subset allocations, ordinary quantum number amplitudes where applicable, and analytic predictions to $10^{-9}$. Check separately how the conclusion depends on energy scale, frequency and counting assumptions.

## Search ledger

~~~text
n8176  partition noise individual energy quantum fixed charge per carrier binomial splitting beam splitter arbitrary random marks symmetry charge fluctuations effective charge higher moments
n8177  photon calorimetry threshold no click statistics reconstruct individual photon energy beam splitter energy partition noise difference variance single photon quantized energy unknown photon distribution
n8178  equality energy count deterministic shot noise effective charge random charges Hanbury Brown Twiss partition noise bounds Fano multiple types charge comparison
n8179  marked random measures exchangeable symmetric Kallenberg random atom masses iid locations diffuse component paintbox weights energy distributions independent splitting
n8180  variance equality random marks deterministic sizes thinning compound Poisson pulse energy photon transfer curve variance gain excess noise single photon unknown intensity
n8181  Laplace transform equality conditional events void probabilities random weights count proportional total energy random marks count distribution identification
n8182  site:arxiv.org photon shot noise power spectra determine Planck constant balanced beam splitter thermal light variance difference energy photon Poisson calibration measure energy quanta
n8183  site:arxiv.org photon detector single-photon response avalanche excess noise random gain distribution photon transfer moment estimator calibration occupancy zero-event technique
n8184  site:arxiv.org proof exchangeable random measure iid uniform locations weights Kallenberg theorem canonical representation uniform marks diffuse measure
n8185  detection photon energy vacuum probabilities occupancy PMT response variance single photoelectron model independent calibration moments mean no detector output
n8186  second order power shot noise quantization photons vacuum threshold with calorimeter photon energy distribution photon number correlation witnesses splitter partition noise
n8187  hypothesis testing equal jumps random masses marks void functional Laplace transform number atoms total weights partition binomial thinning compound distribution branch
n8188  site:arxiv.org "Model Independent Approach" Single Photoelectron calibration variance occupancy Saldanha method following citations extensions
n8189  site:arxiv.org "exchangeable random measures" "uniform" Kallenberg representation random bridge pure jump Theorem exchangeable increments masses
n8190  site:arxiv.org "shot noise" balanced photodetector number difference beamsplitter arbitrary quantum state variance average intensity energy photon noise Fano
n8191  site:arxiv.org single photon calibration random photon response moments variable pulse intensity occupancy Poisson single photoelectron statistics variance higher moments estimators
n8192  Laplace transform marked point process thinning Campbell identify number weights variance empty detection random atom sizes joint void phase charge splitting independent marks
n8193  site:arxiv.org determine photon energy quantization test calorimetric beam splitter absence coincidences quantization classical random pulses photocount spectrum histogram calorimeter
n8194  golden ratio beam splitter photon number statistics vacuum no click generating function two powers square unbalanced splitter on off detectors 0.618 0.382
n8195  "golden ratio" splitter shot noise light energy partition detection probabilities detector calibration complementary powers
n8196  site:arxiv.org beam splitter transmittance golden ratio click statistics two detectors photon number generating function Fock discriminator thermal light
n8197  site:arxiv.org "Model Independent Approach" Saldanha PMT calibration beyond Poisson charge response calibration occupancy method 2025
n8198  site:arxiv.org number proportional total weight marks transform empty subset thinning conditional zero probabilities single photoelectron gain variance variable illumination random weights Laplace
n8199  site:arxiv.org calorimetric photon measurement determine Planck constant shot noise absolute optical detector calibration beam splitter variance balanced counting response
~~~
